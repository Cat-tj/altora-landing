"""Periksa halaman Altora ERP (/aplikasi/erp) dan titik masuknya (hub /aplikasi, kartu beranda, sitemap), serta integrasinya
ke seluruh situs (halaman SEO /aplikasi-erp, footer, /about, llms.txt).
Mencetak setiap pelanggaran dan keluar dengan kode 1 bila ada yang gagal; "OK" dan kode 0 bila semua lulus.
Jalankan: python3 scripts/check_erp_page.py"""
import html, pathlib, re, sys
from html.parser import HTMLParser
from urllib.parse import unquote

root = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root / 'scripts'))

H1 = 'Altora ERP: penjualan, pembelian, gudang, keuangan, dan pajak dalam satu sistem.'
TABS = ['Workspace multi-tab', 'Isian tidak pernah hilang', 'Raphael, asisten AI berbahasa Indonesia',
        'Cari apa saja dengan Ctrl/Cmd+K', 'ERP yang menuntun']
PACKAGES = ['Starter', 'Business', 'Enterprise']
NOTE = 'Rekaman dari ERP demo; semua datanya data contoh.'
FLOW = ['Penawaran', 'Invoice', 'Jurnal', 'Laporan']   # quotation hanya bisa jadi invoice/DO, bukan sales order
SELF_USE = r'\w*(?:pakai|makai)\w*\s+sendiri'          # pakai/dipakai/memakai(nya) sendiri: tidak berlaku untuk semua aplikasi
MAX_MP4 = 1_048_576
FORBIDDEN = ['satu-satunya', 'tidak seperti ERP lain', 'katering', 'catering', 'mandays', 'porsi', 'Abixell', 'Adrina',
             'peran sendiri', 'kuota', 'top-up', 'Ringkasan Pagi', 'Analytics', 'input massal', 'riwayat permanen']
PRICE = [r'Rp\.?\s?\d', r'mulai dari', r'/\s?bulan', r'\b\d[\d.,]*\s?(?:juta|jt|ribu|rb)\b']
PPH21 = r'PPh\s*21[^.]{0,80}(?:terbaru|\bTER\b|PP 58|PMK 168)'
# urutan bagian halaman ERP: (nama, pola tag pembuka)
ORDER = [('fitur-andalan', r'<section\b[^>]*\bid="fitur-andalan"'),
         ('erp-tidy', r'<section\b[^>]*\bclass="[^"]*\berp-tidy\b'),
         ('fitur', r'<section\b[^>]*\bid="fitur"'),
         ('erp-flow', r'<section\b[^>]*\bclass="[^"]*\berp-flow\b'),
         ('paket', r'<section\b[^>]*\bid="paket"'),
         ('FAQ', r'\bclass="[^"]*\bsvd-faq\b'),
         ('pd-cta', r'<section\b[^>]*\bclass="[^"]*\bpd-cta\b')]
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'}

errors = []


def fail(msg):
    if msg not in errors:   # teks yang di-unescape dan di-URL-decode bisa memberi temuan yang sama
        errors.append(msg)


class Node:
    def __init__(self, tag, attrs, parent=None):
        self.tag, self.attrs, self.parent, self.children, self.text = tag, attrs, parent, [], []

    @property
    def classes(self):
        return (self.attrs.get('class') or '').split()

    def has(self, cls):
        return cls in self.classes

    def walk(self):
        for c in self.children:
            yield c
            yield from c.walk()

    def find_all(self, tag=None, cls=None, **attrs):
        return [n for n in self.walk() if (tag is None or n.tag == tag) and (cls is None or n.has(cls))
                and all(n.attrs.get(k.replace('_', '-')) == v for k, v in attrs.items())]

    def find(self, *a, **k):
        r = self.find_all(*a, **k)
        return r[0] if r else None

    def get_text(self):
        return ' '.join(' '.join(self.text).split() + [c.get_text() for c in self.children if c.get_text()]).strip()


class Tree(HTMLParser):
    """DOM kecil dari html.parser; atribut tanpa nilai disimpan sebagai string kosong."""
    def __init__(self, s):
        super().__init__(convert_charrefs=True)
        self.root = self.cur = Node('#root', {})
        self.feed(s); self.close()

    def handle_starttag(self, tag, attrs):
        n = Node(tag, {k: (v if v is not None else '') for k, v in attrs}, self.cur)
        self.cur.children.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        self.cur.children.append(Node(tag, {k: (v if v is not None else '') for k, v in attrs}, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is not None and n.parent is not None:
            self.cur = n.parent

    def handle_data(self, d):
        self.cur.text.append(d)


def read(rel):
    p = root / rel
    return p.read_text(encoding='utf-8') if p.exists() else None


def local(url):
    return root / url.split('?')[0].split('#')[0].lstrip('/')


def title_desc(s):
    t = re.search(r'<title>([^<]*)</title>', s)
    d = re.search(r'<meta\b[^>]*\bname="description"[^>]*>', s)
    d = re.search(r'\bcontent="([^"]*)"', d.group(0)) if d else None
    return html.unescape(t.group(1)) if t else '', html.unescape(d.group(1)) if d else ''


def check_seo(rel, s):
    t, d = title_desc(s)
    if not t or len(t) > 60:
        fail(f'{rel}: <title> {len(t)} karakter (maks 60): "{t}"')
    if not 120 <= len(d) <= 160:
        fail(f'{rel}: meta description {len(d)} karakter (harus 120-160): "{d}"')


def check_words(rel, s):
    """Pola harga, kata terlarang, dan klaim PPh 21, pada teks yang sudah di-unescape dan di-URL-decode."""
    for txt in {html.unescape(s), unquote(html.unescape(s))}:
        for p in PRICE:
            m = re.search(p, txt, re.I)
            if m:
                fail(f'{rel}: pola harga "{m.group(0)}"')
        for w in FORBIDDEN:
            m = re.search(r'(?<![a-z])' + re.escape(w), txt, re.I)
            if m:
                fail(f'{rel}: kata terlarang "{m.group(0)}"')
        m = re.search(PPH21, txt, re.I)
        if m:
            fail(f'{rel}: klaim PPh 21 "{m.group(0)}"')


def first_card_href(rel, s, scope=None):
    """href pertama di kartu ap2-card pertama (di dalam blok `scope` bila diberikan)."""
    if s is None:
        fail(f'{rel} tidak ada'); return
    if scope:
        m = re.search(scope, s, re.S)
        if not m:
            fail(f'{rel}: blok kartu aplikasi tidak ditemukan'); return
        s = m.group(0)
    card = Tree(s).root.find('article', cls='ap2-card')
    a = card.find('a') if card else None
    href = a.attrs.get('href') if a else None
    if href != '/aplikasi/erp':
        fail(f'{rel}: kartu aplikasi pertama menaut {href!r}, harus /aplikasi/erp')


def check_erp():
    rel = 'aplikasi/erp.html'
    s = read(rel)
    if s is None:
        fail(f'{rel} tidak ada'); return
    doc = Tree(s).root
    main = doc.find('main')
    if main is None:
        fail(f'{rel}: tidak ada <main>'); return

    h1 = main.find('h1')
    if not h1 or h1.get_text() != H1:
        fail(f'{rel}: h1 {h1.get_text() if h1 else None!r}, harus {H1!r}')

    pos = []
    for name, pat in ORDER:
        m = re.search(pat, s)
        if not m:
            fail(f'{rel}: bagian {name} tidak ada')
        pos.append((m.start() if m else -1, name))
    found = [p for p in pos if p[0] >= 0]
    if [n for _, n in sorted(found)] != [n for _, n in found]:
        fail(f'{rel}: urutan bagian {[n for _, n in sorted(found)]}, harus {[n for n, _ in ORDER]}')

    # fitur andalan: tablist, tab, panel, video
    sec = main.find('section', id='fitur-andalan')
    if sec is not None:
        if not (sec.has('svd-sec') and sec.has('erp-hl') and 'data-erp-hl' in sec.attrs):
            fail(f'{rel}: section#fitur-andalan harus ber-class "svd-sec erp-hl" dan atribut data-erp-hl')
        tl = sec.find('div', cls='erp-hl-tabs')
        if not tl or tl.attrs.get('role') != 'tablist':
            fail(f'{rel}: div.erp-hl-tabs[role=tablist] tidak ada')
        tabs = tl.find_all('button', cls='erp-hl-tab') if tl else []
        titles = [(t.find('span', cls='erp-hl-name').get_text() if t.find('span', cls='erp-hl-name') else None) for t in tabs]
        if titles != TABS:
            fail(f'{rel}: judul tab {titles}, harus {TABS}')
        stage = sec.find('div', cls='erp-hl-stage')
        panels = stage.find_all('div', cls='erp-hl-panel') if stage else []
        if len(panels) != len(TABS):
            fail(f'{rel}: {len(panels)} panel di div.erp-hl-stage, harus {len(TABS)}')
        ids = {p.attrs.get('id') for p in panels}
        for i, t in enumerate(tabs):
            a = t.attrs
            if a.get('role') != 'tab' or a.get('id') != f'erp-hl-tab-{i}' or a.get('data-i') != str(i):
                fail(f'{rel}: tab ke-{i}: role/id/data-i salah ({a.get("role")}, {a.get("id")}, {a.get("data-i")})')
            if a.get('aria-controls') != f'erp-hl-panel-{i}' or a['aria-controls'] not in ids:
                fail(f'{rel}: tab ke-{i}: aria-controls {a.get("aria-controls")!r} tidak cocok dengan panel erp-hl-panel-{i}')
            if a.get('aria-selected') != ('true' if i == 0 else 'false'):
                fail(f'{rel}: tab ke-{i}: aria-selected {a.get("aria-selected")!r}')
            name, desc, bar = (t.find('span', cls=c) for c in ('erp-hl-name', 'erp-hl-desc', 'erp-hl-bar'))
            if not name or not desc or not bar or not bar.find('i'):
                fail(f'{rel}: tab ke-{i} harus berisi span.erp-hl-name, span.erp-hl-desc, dan span.erp-hl-bar > i')
            # button hanya boleh berisi elemen frasa (tanpa h1-h6, p, div, ul, ...)
            blocks = sorted({n.tag for n in t.walk() if n.tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p', 'div', 'ul', 'ol', 'figure', 'section')})
            if blocks:
                fail(f'{rel}: tab ke-{i} berisi elemen non-frasa {blocks}')
            # nama tab = judul saja; deskripsi lewat aria-describedby
            if not name or not name.attrs.get('id') or a.get('aria-labelledby') != name.attrs['id']:
                fail(f'{rel}: tab ke-{i}: aria-labelledby harus menunjuk id span.erp-hl-name')
            if not desc or not desc.attrs.get('id') or a.get('aria-describedby') != desc.attrs['id']:
                fail(f'{rel}: tab ke-{i}: aria-describedby harus menunjuk id span.erp-hl-desc')
        for i, p in enumerate(panels):
            a = p.attrs
            if a.get('role') != 'tabpanel' or a.get('id') != f'erp-hl-panel-{i}':
                fail(f'{rel}: panel ke-{i}: role/id salah ({a.get("role")}, {a.get("id")})')
            if ('hidden' in a) != (i > 0):
                fail(f'{rel}: panel ke-{i}: atribut hidden {"tidak boleh ada" if i == 0 else "wajib ada"}')
            fig = p.find('figure', cls='erp-hl-frame')
            if not fig or not fig.has('ap2-shot'):
                fail(f'{rel}: panel ke-{i} tanpa figure.ap2-shot.erp-hl-frame')
        videos = stage.find_all('video') if stage else []
        if len(videos) != len(TABS):
            fail(f'{rel}: {len(videos)} video, harus {len(TABS)}')
        for v in videos:
            a, name = v.attrs, v.attrs.get('data-src', '?')
            if v.parent is None or v.parent.tag != 'figure' or not v.parent.has('erp-hl-frame'):
                fail(f'{rel}: video {name} bukan anak langsung figure.erp-hl-frame')
            for k in ('muted', 'playsinline', 'loop'):
                if k not in a:
                    fail(f'{rel}: video {name} tanpa atribut {k}')
            if a.get('preload') != 'none':
                fail(f'{rel}: video {name}: preload {a.get("preload")!r}, harus "none"')
            if a.get('width') != '1280' or a.get('height') != '800':
                fail(f'{rel}: video {name}: width/height harus 1280x800')
            if 'src' in a:
                fail(f'{rel}: video {name} punya src (harus data-src saja)')
            for k in ('poster', 'data-src'):
                if not a.get(k) or not local(a[k]).is_file():
                    fail(f'{rel}: video {name}: berkas {k} {a.get(k)!r} tidak ada')
            if a.get('data-src') and local(a['data-src']).is_file() and local(a['data-src']).stat().st_size > MAX_MP4:
                fail(f'{rel}: {a["data-src"]} {local(a["data-src"]).stat().st_size} byte (maks {MAX_MP4})')
        if NOTE not in sec.get_text():
            fail(f'{rel}: catatan "{NOTE}" tidak ada di bagian fitur andalan')

    # paket: tepat Starter, Business, Enterprise, masing-masing dengan link penawaran WhatsApp
    pk = main.find('section', id='paket')
    if pk is not None:
        if not pk.has('erp-pk'):
            fail(f'{rel}: section#paket harus ber-class erp-pk')
        cards = pk.find_all('article')
        names = [(c.find('h3').get_text() if c.find('h3') else None) for c in cards]
        if names != PACKAGES:
            fail(f'{rel}: paket {names}, harus {PACKAGES}')
        try:
            from build_aplikasi import quote_link
        except ImportError:
            quote_link = None
            fail('scripts/build_aplikasi.py: fungsi quote_link tidak ada')
        for c, n in zip(cards, names):
            hrefs = [a.attrs.get('href', '') for a in c.find_all('a')]
            want = quote_link('Altora ERP', n) if quote_link else None
            if not any(h.startswith('https://wa.me/') and (want is None or h == want) for h in hrefs):
                fail(f'{rel}: kartu paket {n} tanpa link quote_link ke wa.me')

    flow = main.find('ol', cls='erp-flow-steps')
    steps = [li.get_text() for li in flow.find_all('li')] if flow else None
    if steps != FLOW:
        fail(f'{rel}: alur {steps}, harus {FLOW}')

    if not main.find_all('a', href='/aplikasi/teams'):
        fail(f'{rel}: tidak ada tautan ke /aplikasi/teams di <main>')
    if '<script defer src="/assets/js/erp-features.js"></script>' not in s.split('</head>')[0]:
        fail(f'{rel}: <script defer src="/assets/js/erp-features.js"> tidak ada di <head>')
    check_words(rel, s)
    check_seo(rel, s)


check_erp()

hub = read('aplikasi.html')
first_card_href('aplikasi.html', hub)
if hub is not None:
    check_seo('aplikasi.html', hub)
    if 'Altora ERP' not in ''.join(title_desc(hub)):
        fail('aplikasi.html: title/description belum menyebut Altora ERP')
    # hub tidak boleh menyiratkan semua aplikasi dipakai sendiri oleh Altora (Altora ERP di kartu pertama)
    m = re.search(SELF_USE, html.unescape(hub), re.I)
    if m:
        fail(f'aplikasi.html: klaim "{m.group(0)}"')
for rel in ('index.html', 'beranda.html', 'preview-gedung.html'):
    first_card_href(rel, read(rel), r'<div class="ap2-cards">.*?<!-- apps:end -->')
    sec = re.search(r'<!-- apps:start -->.*?<!-- apps:end -->', read(rel) or '', re.S)
    m = re.search(SELF_USE, html.unescape(sec.group(0)), re.I) if sec else None
    if m:
        fail(f'{rel}: bagian aplikasi beranda memuat klaim "{m.group(0)}"')

sm = read('sitemap.xml') or ''
if '<loc>https://altora.id/aplikasi/erp</loc>' not in sm:
    fail('sitemap.xml tidak memuat https://altora.id/aplikasi/erp')

teams = read('aplikasi/teams.html')
if teams is None:
    fail('aplikasi/teams.html tidak ada')
else:
    if title_desc(teams)[0] != 'Altora Teams | Aplikasi Buatan Altora':
        fail(f'aplikasi/teams.html: judul berubah menjadi {title_desc(teams)[0]!r}')
    if 'erp-features.js' in teams:
        fail('aplikasi/teams.html memuat erp-features.js')


# ── Integrasi ke seluruh situs: halaman SEO /aplikasi-erp, footer, /about, llms.txt, sitemap ──
SHELL_SKIP = ('id/', 'admin/', 'leads/', 'outreach/', 'design/', 'partials/', 'ops/', 'dist/', 'node_modules/', 'scripts/', '.')


def footer_hrefs(s):
    m = re.search(r'<footer\b.*?</footer>', s or '', re.S)
    return re.findall(r'href="([^"]*)"', m.group(0)) if m else None


def check_footer(rel, s):
    """Kolom Aplikasi di footer: Altora ERP tepat setelah "Semua aplikasi" (sebelum FieldOps), Teams tetap ada."""
    hrefs = footer_hrefs(s)
    if hrefs is None:
        fail(f'{rel}: footer tidak ditemukan'); return
    for u in ('/aplikasi', '/aplikasi/erp', '/aplikasi/fieldops', '/aplikasi/teams'):
        if u not in hrefs:
            fail(f'{rel}: footer tanpa tautan {u}')
    if all(u in hrefs for u in ('/aplikasi', '/aplikasi/erp', '/aplikasi/fieldops')):
        i = hrefs.index('/aplikasi/erp')
        if not hrefs.index('/aplikasi') + 1 == i < hrefs.index('/aplikasi/fieldops'):
            fail(f'{rel}: footer: /aplikasi/erp harus tepat setelah /aplikasi dan sebelum /aplikasi/fieldops')


for rel in ('index.html', 'aplikasi/teams.html'):
    s = read(rel)
    if s is None:
        fail(f'{rel} tidak ada')
    else:
        check_footer(rel, s)
# footer yang sama dipasang apply_shell.py di semua halaman publik: tidak boleh ada yang tertinggal
stale = sorted(p.relative_to(root).as_posix() for p in root.rglob('*.html')
               if not p.relative_to(root).as_posix().startswith(SHELL_SKIP) and not p.name.startswith('google')
               and (h := footer_hrefs(p.read_text(encoding='utf-8'))) is not None and '/aplikasi/erp' not in h)
if stale:
    fail(f'{len(stale)} halaman dengan footer tanpa /aplikasi/erp, mis. {", ".join(stale[:3])}')

rel = 'aplikasi-erp.html'
s = read(rel)
if s is None:
    fail(f'{rel} tidak ada')
else:
    doc = Tree(s).root
    main = doc.find('main')
    if main is None or not main.find_all('a', href='/aplikasi/erp'):
        fail(f'{rel}: tidak ada tautan ke /aplikasi/erp di <main>')
    if '<link href="https://altora.id/aplikasi-erp" rel="canonical"/>' not in s:
        fail(f'{rel}: canonical bukan https://altora.id/aplikasi-erp')
    if 'ERP' not in title_desc(s)[0]:
        fail(f'{rel}: <title> tidak menyebut ERP')
    steps = main.find('ol', cls='st-flow') if main is not None else None
    names = [li.find('b').get_text() for li in steps.find_all('li') if li.find('b')] if steps else None
    if names != FLOW:
        fail(f'{rel}: alur {names}, harus {FLOW}')
    m = re.search(SELF_USE, html.unescape(s), re.I)
    if m:
        fail(f'{rel}: klaim "{m.group(0)}"')
    check_words(rel, s)
    check_seo(rel, s)

ab = read('about.html') or ''
sec = re.search(r'<section\b[^>]*\bclass="[^"]*\bab-soft\b.*?</section>', ab, re.S)
if not sec:
    fail('about.html: bagian aplikasi (section.ab-soft) tidak ditemukan')
else:
    m = re.search(SELF_USE, html.unescape(sec.group(0)), re.I)
    if m:
        fail(f'about.html: bagian aplikasi memuat klaim "{m.group(0)}"')
    app = Tree(sec.group(0)).root.find('a', cls='ab-app')
    if not app or app.attrs.get('href') != '/aplikasi/erp':
        fail(f'about.html: aplikasi pertama menaut {app.attrs.get("href") if app else None!r}, harus /aplikasi/erp')

llms = read('llms.txt') or ''
for want in ('Altora ERP', 'https://altora.id/aplikasi/erp'):
    if want not in llms:
        fail(f'llms.txt tidak memuat {want!r}')
if '<loc>https://altora.id/aplikasi-erp</loc>' not in sm:
    fail('sitemap.xml tidak memuat https://altora.id/aplikasi-erp')

for e in errors:
    print('GAGAL:', e)
print('OK' if not errors else f'\n{len(errors)} pelanggaran')
sys.exit(1 if errors else 0)
