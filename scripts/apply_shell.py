"""Tulis partials/header.html dan partials/footer.html ke semua halaman publik.
Menu aktif (aria-current) ditentukan dari path halaman.
Jalankan dari root repo:  python3 scripts/apply_shell.py"""
import pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
header_tpl = (root / 'partials/header.html').read_text(encoding='utf-8').strip()
footer = (root / 'partials/footer.html').read_text(encoding='utf-8').strip()
skip = ('id/', 'admin/', 'leads/', 'outreach/', 'design/', 'partials/', 'ops/', 'dist/', 'node_modules/', 'scripts/')
# versi site-shell.css (gaya menu atas & footer) disamakan di semua halaman; naikkan saat site-shell.css berubah
SHELL_JS = '/assets/js/site-shell.js?v=20261209d'
SHELL_CSS = '/assets/css/site-shell.css?v=20261209-bar3'

def section_of(rel):
    route = '/' + rel[:-5]  # buang .html
    if route == '/blog':
        return '/blog'
    if route in ("/index", "/beranda"):
        return "/beranda"
    if route == '/aplikasi' or route.startswith('/aplikasi/') or route.startswith('/aplikasi-'):
        return '/aplikasi'
    for sec in ('/services', '/pengadaan', '/industri', '/portofolio', '/blog', '/about', '/support', '/careers', '/liputan'):
        if route == sec or route.startswith(sec + '/'):
            return sec
    # halaman layanan per kota / produk (software-house-*, jasa-*, jual-*, dst.) = tab Layanan
    if re.match(r'/(software-house-|jasa-|jual-|it-support|cctv-|infrastruktur-|area-layanan)', route):
        return '/services'
    return None

# Satu tab aktif saja (garis ungu): sub-halaman tanpa tab sendiri menandai induknya.
# /more = "Lainnya" (tampil hanya di lebar menengah; isinya Aplikasi, Portofolio, Pengadaan, Artikel)
GROUP = {'/careers': '/about', '/liputan': '/about', '/industri': '/services',
         '/aplikasi': '/more', '/portofolio': '/more', '/pengadaan': '/more', '/blog': '/more'}

# Beranda 3D (index/beranda/preview) tidak memakai tautan lompat: tidak ada <main id="main"> di sana dan tower di luar lingkup
NO_SKIP = ('index.html', 'beranda.html', 'preview-gedung.html')
SKIP_LINK = re.compile(r'<a class="skip-link"[^>]*>.*?</a>\n?', re.S)

def header_for(rel):
    sec = section_of(rel)
    h = header_tpl
    if rel in NO_SKIP:
        h = SKIP_LINK.sub('', h)
    if sec:
        h = h.replace(f'data-section="{sec}" href', f'aria-current="page" data-section="{sec}" href')
        g = GROUP.get(sec)
        if g and g != sec:
            if g == '/more':
                h = h.replace('data-group="/more"', 'aria-current="page" data-group="/more"')
            else:
                h = h.replace(f'data-group="{g}" data-section', f'aria-current="page" data-group="{g}" data-section')
    return h

changed = 0
for f in sorted(root.rglob('*.html')):
    rel = f.relative_to(root).as_posix()
    if rel.startswith(skip) or rel.startswith('google'):
        continue
    s = f.read_text(encoding='utf-8')
    new, n = re.subn(r'<header\b.*?</header>', lambda _: header_for(rel), s, count=1, flags=re.S)
    if n == 0:
        new = re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + header_for(rel), new, count=1)
    new = re.sub(r'/assets/css/site-shell\.css\?v=[^"]*', SHELL_CSS, new)
    new = re.sub(r'/assets/js/site-shell\.js\?v=[^"]*', SHELL_JS, new)
    new, n = re.subn(r'<footer\b.*?</footer>', lambda _: footer, new, count=1, flags=re.S)
    if n == 0:
        new = new.replace('</main>', '</main>' + footer, 1)
    if new != s:
        f.write_text(new, encoding='utf-8'); changed += 1
print(f'header & footer diterapkan ke {changed} halaman')
