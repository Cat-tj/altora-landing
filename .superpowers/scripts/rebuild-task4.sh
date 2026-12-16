#!/bin/sh
# Task 4: build_app_seo.py + build_about.py + build_llms.py beserta pasca-proses build_all.sh, di salinan $1.
# Urutan sama dengan build_all.sh; langkah lain (build_gedung, purge_removed services/404) hanya bagian yang
# menyentuh halaman hasil task ini. Hanya halaman hasil generator yang boleh disalin balik: rantai apply_* tidak
# idempoten pada halaman yang sudah pernah dipasca-proses (urutan tag <head>, isi <noscript>).
set -e
cd "$1"
PY=/usr/bin/python3
$PY scripts/build_app_seo.py
$PY scripts/build_about.py
# langkah build_gedung.py untuk about.html saja (BACK_V=9): gedung-back.js sebelum </body>
$PY - <<'PYEOF'
import re, pathlib
f = pathlib.Path('about.html')
BACK = '<script defer src="/assets/js/gedung-back.js?v=9"></script>'
t = re.sub(r'<script defer(?:="")? src="/assets/js/gedung-back\.js[^"]*"></script>', '', f.read_text(encoding='utf-8'))
f.write_text(t.replace('</body>', BACK + '</body>', 1), encoding='utf-8')
PYEOF
for s in apply_shell apply_stage apply_motion apply_seo apply_schema; do $PY scripts/$s.py >/dev/null; done
$PY scripts/purge_removed.py --images >/dev/null
$PY scripts/clean_sitemap.py >/dev/null
$PY scripts/build_llms.py >/dev/null
for s in apply_perf apply_foundation; do $PY scripts/$s.py >/dev/null; done
echo "pipeline task 4 selesai: $1"
