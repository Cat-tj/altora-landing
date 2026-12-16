"""KONSEP pembuka beranda (pratinjau untuk pemilik, belum menggantikan beranda): /beranda-konsep.

Isi = salinan beranda.html (header, semua section di bawah hero, footer) dengan hero lama diganti hero flat-lay statis:
satu gambar WebP hasil render offline (perangkat tertata rapi + token "A" Altora di tengah), judul, lead, satu tombol ungu
dan tombol WhatsApp. Tanpa animasi/WebGL saat runtime.
Gambar dibuat ulang lewat scripts/render-beranda/ (lihat serve.py di sana).

Halaman ini noindex,nofollow, tanpa canonical/JSON-LD, dan tidak pernah ditulis ke sitemap.xml (clean_sitemap juga
membuang entri noindex). beranda.html/index.html hanya DIBACA, tidak diubah.
Dijalankan PALING AKHIR di build_all.sh supaya menyalin beranda.html yang sudah final (shell, SEO, perf).
Jalankan dari root repo:  python3 scripts/build_beranda_konsep.py"""
import pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
src = (root / 'beranda.html').read_text(encoding='utf-8')

CSS_V = "5"
IMG = '/assets/img/beranda'
WA = 'https://wa.me/6285190911170?text=Halo%20Altora%2C%20saya%20ingin%20konsultasi%20kebutuhan%20aplikasi%20dan%20perangkat%20IT.'
ALT = ('Laptop, monitor kasir, keyboard, mini PC, tablet, HP, router, switch jaringan, kamera CCTV, dan perekam CCTV '
       'tertata rapi di sekitar logo Altora berbentuk huruf A')

HERO = f'''<section aria-labelledby="bkTitle" class="bk-hero">
<picture class="bk-hero-img">
<source height="1000" media="(max-width: 1023px)" srcset="{IMG}/hero-flatlay-m.webp" width="1170"/>
<img alt="{ALT}" fetchpriority="high" height="1800" sizes="100vw" src="{IMG}/hero-flatlay-d.webp" srcset="{IMG}/hero-flatlay-d-1440.webp 1440w, {IMG}/hero-flatlay-d.webp 2880w" width="2880"/>
</picture>
<div class="bk-hero-copy">
<h1 id="bkTitle">Software dan perangkat IT, dari satu tim.</h1>
<p class="bk-lead">Kami membuat aplikasi custom dan website sesuai proses kerja Anda, lalu menyiapkan jaringan, CCTV, dan perangkat yang menjalankannya di Kalimantan Timur.</p>
<div class="bk-actions">
<a class="btn btn-purple btn-lg" href="/services">Lihat layanan kami <svg aria-hidden="true" class="ico"><use href="#i-arrow"></use></svg></a>
<a class="btn btn-white btn-lg bk-wa" href="{WA}" rel="noopener" target="_blank"><svg aria-hidden="true" class="ico"><use href="#i-wa"></use></svg> Konsultasi lewat WhatsApp</a>
</div>
</div>
</section>'''

s = src
# hero lama -> hero flat-lay
m = re.search(r'<section class="hero">.*?</section>', s, flags=re.S)
assert m, 'hero beranda tidak ditemukan'
s = s[:m.start()] + HERO + s[m.end():]

# head: judul, robots noindex,nofollow, tanpa canonical / og:url / JSON-LD (bukan halaman yang boleh diindeks)
s = re.sub(r'<title>.*?</title>', '<title>Konsep beranda (pratinjau) | Altora Indonesia</title>', s, count=1, flags=re.S)
s = re.sub(r'<meta[^>]*name="robots"[^>]*/?>\s*', '', s)
s = s.replace('<head>', '<head>\n<meta content="noindex,nofollow" name="robots"/>', 1)
s = re.sub(r'<link[^>]*rel="canonical"[^>]*/?>\s*', '', s)
s = re.sub(r'<link[^>]*rel="alternate"[^>]*hreflang[^>]*/?>\s*', '', s)
s = re.sub(r'<meta[^>]*property="og:url"[^>]*/?>\s*', '', s)
s = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>\s*', '', s, flags=re.S)
# CSS konsep dipasang paling akhir di <head>
s = s.replace('</head>', f'<link href="/assets/css/beranda-konsep.css?v={CSS_V}" rel="stylesheet"/>\n</head>', 1)
# skrip yang hanya relevan untuk hero lama / tombol kembali ke tower 3D
s = re.sub(r'<script[^>]*src="/assets/js/(?:hero-personalize|gedung-back)\.js[^"]*"[^>]*></script>\s*', '', s)

assert s.count('<h1') == 1
(root / 'beranda-konsep.html').write_text(s, encoding='utf-8')

# jaga-jaga: konsep tidak boleh masuk sitemap
sm = root / 'sitemap.xml'
t = sm.read_text(encoding='utf-8')
t2 = re.sub(r'\s*<url>\s*<loc>https://altora\.id/beranda-konsep</loc>.*?</url>', '', t, flags=re.S)
if t2 != t:
    sm.write_text(t2, encoding='utf-8')
print('beranda-konsep.html ditulis (noindex, di luar sitemap)')
