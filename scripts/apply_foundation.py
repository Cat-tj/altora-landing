"""Fondasi halaman dalam (semua halaman publik kecuali beranda 3D): dijalankan terakhir oleh build_all.sh. Idempoten.

1. Memasang assets/css/foundation.css paling akhir di <head> (token + penyeragaman: lihat berkas itu).
2. <main> diberi id="main" bila belum ada (target tautan "Lompat ke konten" di partials/header.html).
3. Gambar isi: width/height dari berkas asli (Pillow bila ada, SVG dari viewBox) supaya tidak ada lompatan layout;
   gambar pertama di <main> = fetchpriority="high"; gambar lain di section pertama dimuat langsung; sisanya loading="lazy" decoding="async".
4. Urutan judul: loncatan level (mis. h1 langsung h3) dibetulkan lewat aria-level tanpa mengubah tag/tampilan.
Beranda 3D (index/beranda/preview-gedung) tidak disentuh."""
import pathlib, re, struct

root = pathlib.Path(__file__).resolve().parent.parent
SKIP_DIRS = {'dist', 'leads', 'outreach', 'ops', 'design', 'partials', 'node_modules', '.claude', '.git', '.wrangler', 'admin', 'functions', 'scripts'}
SKIP_FILES = {'index.html', 'beranda.html', 'preview-gedung.html', 'login.html'}
CSS_V = '20261209a'
LINK = f'<link href="/assets/css/foundation.css?v={CSS_V}" rel="stylesheet"/>'
LINK_RE = re.compile(r'<link href="/assets/css/foundation\.css[^"]*" rel="stylesheet"/>')

try:
    from PIL import Image
except Exception:  # Pillow tidak ada: lewati dimensi gambar raster
    Image = None

_dim = {}


def dims(src):
    """(w, h) berkas lokal atau None."""
    path = src.split('?')[0].split('#')[0]
    if not path.startswith('/') or path.startswith('//'):
        return None
    if path in _dim:
        return _dim[path]
    f = root / path.lstrip('/')
    r = None
    try:
        if f.suffix.lower() == '.svg':
            t = f.read_text(encoding='utf-8', errors='ignore')[:2000]
            m = re.search(r'viewBox="[\d.\-]+[ ,]+[\d.\-]+[ ,]+([\d.]+)[ ,]+([\d.]+)"', t)
            if m:
                r = (round(float(m.group(1))), round(float(m.group(2))))
            else:
                w = re.search(r'<svg[^>]*\swidth="([\d.]+)', t); h = re.search(r'<svg[^>]*\sheight="([\d.]+)', t)
                if w and h:
                    r = (round(float(w.group(1))), round(float(h.group(1))))
        elif f.is_file() and Image is not None:
            with Image.open(f) as im:
                r = im.size
    except Exception:
        r = None
    _dim[path] = r
    return r


IMG = re.compile(r'<img\b[^>]*>')
ATTR = re.compile(r'\s([a-zA-Z_:][\w:.-]*)(?:=("[^"]*"|\'[^\']*\'))?')


def fix_img(tag, mode):
    """mode: 'hero' (gambar pertama), 'eager' (section pertama), 'lazy'."""
    attrs = {m.group(1).lower() for m in ATTR.finditer(tag[4:-1].rstrip('/'))}
    add = ''
    m = re.search(r'\ssrc="([^"]*)"', tag)
    if m and 'width' not in attrs and 'height' not in attrs:
        d = dims(m.group(1))
        if d and d[0] and d[1]:
            add += f' height="{d[1]}" width="{d[0]}"'
    if mode == 'hero':
        tag = re.sub(r'\sloading="lazy"', '', tag)
        if 'fetchpriority' not in attrs:
            add += ' fetchpriority="high"'
    elif mode == 'lazy':
        if 'loading' not in attrs:
            add += ' loading="lazy"'
    if 'decoding' not in attrs and mode != 'hero':
        add += ' decoding="async"'
    if not add:
        return tag
    end = '/>' if tag.endswith('/>') else '>'
    return tag[:-len(end)].rstrip() + add + end


def fix_images(s):
    i = s.find('<main')
    if i < 0:
        return s
    j = s.find('</main>', i)
    j = len(s) if j < 0 else j
    head, main, tail = s[:i], s[i:j], s[j:]
    # section pertama di <main> = lipatan pertama
    first_end = main.find('</section>')
    first_end = len(main) if first_end < 0 else first_end
    state = {'n': 0}

    def rep(m):
        pos = m.start()
        state['n'] += 1
        mode = 'hero' if state['n'] == 1 else ('eager' if pos < first_end else 'lazy')
        return fix_img(m.group(0), mode)
    main = IMG.sub(rep, main)
    tail = IMG.sub(lambda m: fix_img(m.group(0), 'lazy'), tail)   # footer
    return head + main + tail


H = re.compile(r'<(/?)h([1-6])\b([^>]*)>')


def fix_headings(s):
    """Loncatan level judul -> aria-level (tag dan gaya tetap)."""
    b = s.find('<body')
    if b < 0:
        return s
    state = {'prev': 0, 'close_fix': None}

    def rep(m):
        if m.group(1):
            return m.group(0)
        lvl = int(m.group(2)); attrs = m.group(3)
        am = re.search(r'\saria-level="(\d)"', attrs)
        eff = int(am.group(1)) if am else lvl
        prev = state['prev']
        if prev and eff > prev + 1:
            eff = prev + 1
            if am:
                attrs = attrs.replace(am.group(0), f' aria-level="{eff}"')
            else:
                attrs += f' aria-level="{eff}"'
        state['prev'] = eff
        return f'<h{lvl}{attrs}>'
    head, body = s[:b], s[b:]
    # header situs (logo/menu) tidak berisi judul; footer ikut dihitung
    return head + H.sub(rep, body)


def fix(s):
    if 'http-equiv="refresh"' in s or '<main' not in s:
        return s
    s = LINK_RE.sub('', s)
    s = s.replace('</head>', LINK + '</head>', 1)
    m = re.search(r'<main\b([^>]*)>', s)
    mid = 'main'
    if m:
        im = re.search(r'\sid="([^"]+)"', m.group(1))
        if im:
            mid = im.group(1)
        else:
            s = s.replace(m.group(0), '<main id="main"' + m.group(1) + '>', 1)
    if mid != 'main':
        s = s.replace('class="skip-link" href="#main"', f'class="skip-link" href="#{mid}"', 1)
    s = fix_images(s)
    s = fix_headings(s)
    return s


if __name__ == '__main__':
    n = 0
    for p in sorted(root.rglob('*.html')):
        rel = p.relative_to(root)
        if SKIP_DIRS.intersection(rel.parts) or rel.as_posix() in SKIP_FILES or p.name.startswith('google'):
            continue
        s = p.read_text(encoding='utf-8')
        t = fix(s)
        if t != s:
            p.write_text(t, encoding='utf-8'); n += 1
    print('apply_foundation:', n, 'halaman', '(Pillow ada)' if Image else '(tanpa Pillow: dimensi raster dilewati)')
