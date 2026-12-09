"""Server lokal untuk render ulang gambar hero konsep beranda (flat-lay perangkat + token "A").

Halaman render: scripts/render-beranda/index.html (Three.js r160, dirender OFFLINE di browser; situs hanya memakai WebP hasilnya).
Folder scripts/ tidak ikut dist/ (lihat scripts/build_pages.sh), jadi halaman ini tidak pernah terbit.

Cara render ulang:
  1. Pastikan three@0.160.0 terpasang di folder temp: sh scripts/build_gedung_bundle.sh (sekali; memasang ke $TMPDIR/altora-gedung-bundle)
     atau set THREE_DIR=/path/ke/node_modules/three.
  2. python3 scripts/render-beranda/serve.py           -> http://127.0.0.1:4330/scripts/render-beranda/
  3. Buka  http://127.0.0.1:4330/scripts/render-beranda/?shot=d&layer=<L>  untuk L = bg, lalu qa&sc=0.55 dan qs&sc=0.25
     (urutan hover token A: 15 bingkai, n=15 default; bg hanya perlu dirender ulang bila perangkat/lampu/kamera berubah; sekaligus menulis a0/a1 atau s0/s1 + sprite bingkai tengah; desktop 2880x1800;
     tab browser harus di depan supaya requestAnimationFrame tidak diperlambat), lalu ?shot=m (mobile 1170x1000, layer=full: A ikut di gambar). Halaman merender 96 sampel (bayangan lembut + antialias)
     lalu otomatis mengirim PNG (+ JSON kotak pembatas untuk a*/s*) ke server (POST /__save/), tersimpan di
     scripts/render-beranda/out/hero-flatlay-{shot}[-{layer}].{png,json}. Tambah &nosave=1 untuk sekadar melihat, &spp=16 untuk cepat.
  4. sh scripts/render-beranda/encode.sh   -> assets/img/beranda/hero-flatlay-*.webp + scripts/render-beranda/layers.json
  5. PATH=/usr/bin:$PATH sh scripts/build_all.sh   (scripts/build_beranda_hero.py memasang hero + posisi lapisan di index/beranda)
"""
import functools, http.server, os, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
OUT = HERE / 'out'
PORT = int(os.environ.get('PORT', '4330'))


def three_dir():
    cands = [os.environ.get('THREE_DIR'),
             os.path.join(os.environ.get('TMPDIR', '/tmp'), 'altora-gedung-bundle/node_modules/three'),
             '/tmp/altora-gedung-bundle/node_modules/three']
    for c in cands:
        if c and os.path.isfile(os.path.join(c, 'package.json')):
            return c
    sys.exit('three@0.160.0 tidak ditemukan: jalankan sh scripts/build_gedung_bundle.sh atau set THREE_DIR')


THREE = three_dir()


class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        p = path.split('?', 1)[0].split('#', 1)[0]
        if p.startswith('/__three/'):
            return os.path.join(THREE, os.path.normpath(p[len('/__three/'):]).lstrip('./'))
        return super().translate_path(path)

    def do_POST(self):
        p = self.path.split('?', 1)[0]
        name = os.path.basename(p)
        if not p.startswith('/__save/') or not name.endswith(('.png', '.json')):
            self.send_error(400); return
        n = int(self.headers.get('Content-Length', 0))
        OUT.mkdir(exist_ok=True)
        (OUT / name).write_bytes(self.rfile.read(n))
        print('disimpan', OUT / name, n // 1024, 'KB')
        self.send_response(200); self.send_header('Content-Length', '2'); self.end_headers(); self.wfile.write(b'ok')

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store'); super().end_headers()

    def log_message(self, *a):
        pass


print(f'three: {THREE}\nhttp://127.0.0.1:{PORT}/scripts/render-beranda/?shot=d')
http.server.ThreadingHTTPServer(('127.0.0.1', PORT), functools.partial(H, directory=str(ROOT))).serve_forever()
