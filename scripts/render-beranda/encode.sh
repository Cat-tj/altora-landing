#!/bin/sh
# PNG hasil render (scripts/render-beranda/out/) -> WebP untuk situs (assets/img/beranda/). Butuh cwebp (brew install webp).
# Lapisan desktop (lihat ?layer= di index.html):
#   hero-flatlay-d-bg.webp (+ -1440)  latar tanpa token A (elemen LCP)
#   hero-flatlay-a0.webp / -a1.webp   token A diam (rebah sejajar grid) / pose akhir hover (terangkat 25 cm, berdiri menghadap kamera), resolusi penuh
#   hero-flatlay-s0.webp / -s1.webp   bayangan A diam / pose akhir
#   hero-flatlay-qa.webp / -qs.webp   sprite mendatar bingkai tengah hover (A / bayangan; diperkecil, lihat ?layer=qa|qs)
#   Semua lapisan A dipotong ke kotak gabungan semua bingkai (fa), semua lapisan bayangan ke kotak fs.
# HP: hero-flatlay-m.webp (render penuh, A ikut di dalam gambar, statis).
# Posisi potongan ditulis ke scripts/render-beranda/layers.json; scripts/build_beranda_hero.py membacanya untuk posisi % di HTML.
# Target: awal desktop <= ~300 KB; tambahan hover (a1+s1+qa+qs, dimuat sesudah halaman siap) <= ~160 KB.
# URL gambar di HTML diberi ?v=<hash isi> oleh build_beranda_hero.py (gambar boleh di-cache lama; isi baru = URL baru). Ubah Q_D / Q_M bila ukuran meleset.
set -e
cd "$(dirname "$0")/../.."
Q_D="${Q_D:-88}"; Q_M="${Q_M:-88}"; Q_L="${Q_L:-90}"
O=scripts/render-beranda/out; D=assets/img/beranda
mkdir -p "$D"
W="cwebp -quiet -m 6 -sharp_yuv -metadata none"
$W -q "$Q_D" "$O/hero-flatlay-d-bg.png" -o "$D/hero-flatlay-d-bg.webp"
$W -q "$Q_D" -resize 1440 900 "$O/hero-flatlay-d-bg.png" -o "$D/hero-flatlay-d-bg-1440.webp"
$W -q "$Q_M" "$O/hero-flatlay-m.png" -o "$D/hero-flatlay-m.webp"

# layers.json: a = kotak A diam + 8 px (area tautan/hover), up = kotak A pose akhir, fa / fs = kotak gabungan semua bingkai A / bayangan (dari ?layer=qa|qs)
python3 - "$O" > scripts/render-beranda/layers.json <<'PY'
import json, sys
o = sys.argv[1]
A = json.load(open(f'{o}/hero-flatlay-d-a0.json')); pad = 8
a = {'x': A['x'] - pad, 'y': A['y'] - pad, 'w': A['w'] + 2 * pad, 'h': A['h'] + 2 * pad}
q = lambda k: json.load(open(f'{o}/hero-flatlay-d-q{k}-sprite.json'))
QA, QS = q('a'), q('s')
box = lambda m: {k: m[k] for k in ('x', 'y', 'w', 'h')}
up = box(json.load(open(f'{o}/hero-flatlay-d-a1.json')))    # A di pose akhir: area hover diperluas ke sini saat aktif
print(json.dumps({'W': 2880, 'H': 1800, 'a': a, 'up': up, 'fa': box(QA), 'fs': box(QS), 'n': QA['n'],
                  'qa': {k: QA[k] for k in ('sc', 'fw', 'fh', 'frames')}, 'qs': {k: QS[k] for k in ('sc', 'fw', 'fh', 'frames')}}))
PY
cat scripts/render-beranda/layers.json
crop() { python3 -c "import json;b=json.load(open('scripts/render-beranda/layers.json'))['$1'];print(b['x'],b['y'],b['w'],b['h'])"; }
CA=$(crop fa); CS=$(crop fs)
for L in a0 a1; do $W -q "$Q_L" -alpha_q 90 -crop $CA "$O/hero-flatlay-d-$L.png" -o "$D/hero-flatlay-$L.webp"; done
for L in s0 s1; do $W -q 80 -alpha_q 70 -crop $CS "$O/hero-flatlay-d-$L.png" -o "$D/hero-flatlay-$L.webp"; done
$W -q "${Q_QA:-80}" -alpha_q 80 "$O/hero-flatlay-d-qa-sprite.png" -o "$D/hero-flatlay-qa.webp"
$W -q "${Q_QS:-75}" -alpha_q 60 "$O/hero-flatlay-d-qs-sprite.png" -o "$D/hero-flatlay-qs.webp"
ls -l $D/hero-flatlay-*.webp | awk '{printf "%s %d KB\n", $9, $5/1024}'
