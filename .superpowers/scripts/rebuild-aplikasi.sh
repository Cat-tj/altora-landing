#!/bin/sh
# Jalankan build_aplikasi.py + pasca-proses yang dijalankan build_all.sh untuk halaman aplikasi, di salinan $1.
set -e
cd "$1"
PY=/usr/bin/python3
$PY scripts/build_aplikasi.py
# langkah build_gedung.py untuk aplikasi.html saja (BACK_V=9): gedung-back.js sebelum </body>
$PY - <<'PYEOF'
import re, pathlib
f = pathlib.Path('aplikasi.html')
BACK = '<script defer src="/assets/js/gedung-back.js?v=9"></script>'
t = re.sub(r'<script defer(?:="")? src="/assets/js/gedung-back\.js[^"]*"></script>', '', f.read_text(encoding='utf-8'))
f.write_text(t.replace('</body>', BACK + '</body>', 1), encoding='utf-8')
PYEOF
for s in apply_shell apply_stage apply_motion apply_seo apply_schema apply_perf apply_foundation; do $PY scripts/$s.py >/dev/null; done
echo "pipeline selesai: $1"
