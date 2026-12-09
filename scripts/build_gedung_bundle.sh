#!/bin/sh
# Bundel gedung 3D: assets/js/gedung3d.js (sumber, mengimpor 'three') -> assets/js/gedung3d.min.js (satu modul ES termampatkan
# berisi bagian Three.js r160 yang dipakai saja + CSS3DRenderer, RoomEnvironment, SVGLoader, BufferGeometryUtils).
# Tidak ada pipeline build di repo: three@0.160.0 dan esbuild dipasang sementara di folder temp (butuh npm + internet sekali),
# hasil bundel di-commit. Jalankan setelah mengubah gedung3d.js, lalu naikkan JS_V di scripts/build_gedung.py dan jalankan build_all.sh.
#   sh scripts/build_gedung_bundle.sh
#
# Poster (assets/img/gedung/poster-{m,d}[-n].webp) dibuat dari adegan asli: buka /index.html?3d=1&gddebug=1 di browser
# (m = 390x844 layar sentuh, d = 1440x900), lalu di konsol: __gd.hour(12) atau __gd.hour(22), sembunyikan kartu
# (document.querySelector('.gd-scene-in').style.visibility='hidden'), __gd.gl.setPixelRatio(2) untuk m / 1.25 untuk d,
# __gd.renderScene(), lalu __gd.gl.domElement.toDataURL('image/webp', 0.62) dan simpan (target 60-120 KB per berkas).
set -e
cd "$(dirname "$0")/.."
T="${TMPDIR:-/tmp}/altora-gedung-bundle"
mkdir -p "$T"
if [ ! -x "$T/node_modules/.bin/esbuild" ] || [ ! -f "$T/node_modules/three/package.json" ]; then
  (cd "$T" && [ -f package.json ] || npm init -y >/dev/null) && (cd "$T" && npm i --no-audit --no-fund three@0.160.0 esbuild@0.28 >/dev/null)
fi
NODE_PATH="$T/node_modules" "$T/node_modules/.bin/esbuild" assets/js/gedung3d.js \
  --bundle --format=esm --minify --target=es2020 --legal-comments=none \
  --outfile=assets/js/gedung3d.min.js
printf '/* gedung3d.min.js: dibangun dari assets/js/gedung3d.js + three@0.160.0 (MIT, three.js authors) lewat scripts/build_gedung_bundle.sh */\n' | cat - assets/js/gedung3d.min.js > "$T/out.js" && mv "$T/out.js" assets/js/gedung3d.min.js
ls -l assets/js/gedung3d.min.js
