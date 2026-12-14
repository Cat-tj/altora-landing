"""Hero beranda flat-lay: perangkat tertata rapi + token "A" Altora (gambar render offline, tanpa WebGL saat runtime).

Menulis isi <section class="hero"> di index.html (sumber beranda). build_gedung.py lalu menyalinnya ke beranda.html
(tanpa tower) dan memakai section yang sama sebagai layar proyektor di akhir tower 3D, jadi skrip ini harus jalan
SEBELUM build_gedung.py (dan sesudah build_trust.py yang mengisi blok hero-picks). Tag pembuka section TIDAK diubah
(build_gedung.py mencari '<section class="hero">' persis), hanya isinya. Idempoten.

Gambar dibuat ulang lewat scripts/render-beranda/ (serve.py -> index.html?shot=..&layer=.. -> encode.sh):
  desktop (>= 1024px): latar tanpa A (LCP) + lapisan transparan A diam + bayangannya, ditumpuk dengan <img> berposisi %
          dari koordinat piksel render (scripts/render-beranda/layers.json), di dalam bingkai yang meniru object-fit:cover
          sehingga tetap sejajar di semua lebar. Hover/fokus token A (pointer halus): A yang rebah di lantai naik sambil berdiri menghadap kamera
          (urutan bingkai pra-render: sprite qa/qs + pose akhir a1/s1), diputar maju/mundur oleh assets/js/beranda-hero.js;
          gambar hover baru dimuat sesudah halaman siap (requestIdleCallback). Sebelum sprite siap / gerak dikurangi: crossfade
          diam -> pose akhir. CSS: beranda-hero.css.
  HP/tablet (< 1024px): satu gambar penuh (A ikut di dalamnya), statis.
Token A = tautan ke /about (Tentang Altora).
Jalankan dari root repo:  python3 scripts/build_beranda_hero.py"""
import hashlib, json, pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
CSS_V = '3'
JS_V = '2'
IMG = '/assets/img/beranda'


def img(name):   # URL gambar + ?v=<hash isi>: gambar baru (render ulang) = URL baru, jadi cache CDN/browser tidak memakai bingkai lama
    f = root / 'assets/img/beranda' / f'hero-flatlay-{name}.webp'
    return f'{IMG}/hero-flatlay-{name}.webp?v={hashlib.sha1(f.read_bytes()).hexdigest()[:8]}'

WA = 'https://wa.me/6285190911170?text=Halo%20Altora%2C%20saya%20ingin%20konsultasi%20kebutuhan%20aplikasi%20dan%20perangkat%20IT.'
ALT = ('Laptop, monitor kasir, keyboard, mouse, mini PC, tablet, HP, router, switch jaringan, access point, NAS, printer struk, '
       'kamera CCTV, dan perekam CCTV tertata rapi di sekitar logo Altora berbentuk huruf A')
NOIMG = 'data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=='   # HP: lapisan desktop tidak diunduh

L = json.loads((root / 'scripts/render-beranda/layers.json').read_text(encoding='utf-8'))
W, H, A, FA, FS, N = L['W'], L['H'], L['a'], L['fa'], L['fs'], L['n']
pc = lambda v: f'{v:.4f}'.rstrip('0').rstrip('.') + '%'
# kotak token A diam (= area hover/tautan) dalam % bingkai render; lapisan A / bayangan (kotak gabungan semua bingkai) dalam % kotak A
A_BOX = f'left:{pc(A["x"] / W * 100)};top:{pc(A["y"] / H * 100)};width:{pc(A["w"] / W * 100)};height:{pc(A["h"] / H * 100)}'
rel = lambda B: (f'left:{pc((B["x"] - A["x"]) / A["w"] * 100)};top:{pc((B["y"] - A["y"]) / A["h"] * 100)};'
                 f'width:{pc(B["w"] / A["w"] * 100)};height:{pc(B["h"] / A["h"] * 100)}')
FA_BOX, FS_BOX = rel(FA), rel(FS)
# selama hover, area tautan diperluas ke A yang berdiri (::before di CSS) supaya kursor di atas A tegak tidak memicu turun
UP = L['up']
UP_VARS = (f'--ux:{pc((UP["x"] - A["x"]) / A["w"] * 100)};--uy:{pc((UP["y"] - A["y"]) / A["h"] * 100)};'
           f'--uw:{pc(UP["w"] / A["w"] * 100)};--uh:{pc(UP["h"] / A["h"] * 100)}')


def still(cls, name, B):     # bingkai diam (dimuat bersama halaman; HP: gambar kosong, tidak diunduh)
    return (f'<picture class="{cls}"><source media="(max-width: 1023px)" srcset="{NOIMG}"/>'
            f'<img alt="" decoding="async" height="{B["h"]}" src="{img(name)}" width="{B["w"]}"/></picture>')


def final(cls, name, B):     # pose akhir: src diisi beranda-hero.js sesudah halaman siap (hanya desktop + pointer halus)
    return f'<img alt="" class="{cls}" data-src="{img(name)}" decoding="async" height="{B["h"]}" src="{NOIMG}" width="{B["w"]}"/>'


def seq(cls, name, q):       # sprite bingkai tengah (latar CSS, diisi beranda-hero.js)
    return f'<span class="bk-q {cls}" data-sprite="{img(name)}" style="background-size:{q["frames"] * 100}% 100%"></span>'


HERO_INNER = f'''
<div class="bk-hero">
<div class="bk-stage">
<div class="bk-frame">
<picture class="bk-bg">
<source height="1000" media="(max-width: 1023px)" srcset="{img('m')}" width="1170"/>
<img alt="{ALT}" fetchpriority="high" height="{H}" sizes="100vw" src="{img('d-bg')}" srcset="{img('d-bg-1440')} 1440w, {img('d-bg')} 2880w" width="{W}"/>
</picture>
<a aria-label="Tentang Altora" class="bk-a" data-n="{N}" href="/about" style="{A_BOX};{UP_VARS}">
<span class="bk-l bk-ls" style="{FS_BOX}">{still('bk-s0', 's0', FS)}{final('bk-s1', 's1', FS)}{seq('bk-qs', 'qs', L['qs'])}</span>
<span class="bk-l bk-la" style="{FA_BOX}">{still('bk-t0', 'a0', FA)}{final('bk-t1', 'a1', FA)}{seq('bk-qa', 'qa', L['qa'])}</span>
</a>
</div>
</div>
<div class="bk-copy">
<p class="eyebrow">Software house Samarinda &amp; Balikpapan</p>
<h1 id="heroTitle">Software house dan perangkat IT di Kaltim, dari satu tim.</h1>
<p class="bk-lead" id="heroLead">Kami membuat aplikasi custom dan website sesuai proses kerja Anda, lalu menyiapkan jaringan, CCTV, dan perangkat yang menjalankannya di Kalimantan Timur.</p>
<div class="bk-actions">
<a class="btn btn-purple btn-lg" href="/services" id="heroCta">Lihat layanan kami <svg aria-hidden="true" class="ico"><use href="#i-arrow"></use></svg></a>
<a class="btn btn-white btn-lg bk-wa" href="{WA}" rel="noopener" target="_blank"><svg aria-hidden="true" class="ico"><use href="#i-wa"></use></svg> Konsultasi lewat WhatsApp</a>
</div>
</div>
</div>
'''

p = root / 'index.html'
s = p.read_text(encoding='utf-8')
m = re.search(r'(<section class="hero"(?: data-gd-cover="")?>)(.*?)(</section>)', s, flags=re.S)
assert m, 'hero beranda tidak ditemukan'
inner = m.group(2)
# blok "Saya mencari" (build_trust.py, tautan ke halaman kota) keluar dari hero, jadi pita tepat di bawahnya
picks = re.search(r'<!-- hero-picks:start -->.*?<!-- hero-picks:end -->', s, flags=re.S)
picks = picks.group(0) if picks else ''
s = s[:m.start()] + m.group(1) + HERO_INNER + m.group(3) + s[m.end():]
s = re.sub(r'<div class="bk-picks">.*?</div><!-- bk-picks:end -->\n?', '', s, flags=re.S)
s = s.replace(picks, '', 1) if picks else s
if picks:
    i = s.index('</section>', s.index('<section class="hero"')) + len('</section>')
    s = s[:i] + f'\n<div class="bk-picks">{picks}</div><!-- bk-picks:end -->' + s[i:]
# CSS hero (sebelum </head>, sesudah CSS halaman lain)
s = re.sub(r'<link href="/assets/css/beranda-hero\.css[^"]*" rel="stylesheet"/>', '', s)
s = re.sub(r'<script defer="" src="/assets/js/beranda-hero\.js[^"]*"></script>|<script defer src="/assets/js/beranda-hero\.js[^"]*"></script>', '', s)
s = s.replace('</head>', f'<link href="/assets/css/beranda-hero.css?v={CSS_V}" rel="stylesheet"/>'
              f'<script defer src="/assets/js/beranda-hero.js?v={JS_V}"></script></head>', 1)
# tanpa <link rel=preload>: <img fetchpriority=high> sudah ditemukan pemindai pramuat, dan di index.html (tower 3D) preload
# akan berebut dengan poster tower
s = re.sub(r'<link[^>]*data-bk-preload[^>]*/>', '', s)
assert s.count('<h1') == 1
p.write_text(s, encoding='utf-8')
print('index.html: hero flat-lay terpasang (beranda.html menyusul lewat build_gedung.py)')
