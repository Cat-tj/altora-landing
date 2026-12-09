#!/bin/sh
# Bangun ulang seluruh halaman yang digenerate, dengan urutan yang benar.
# build_area menulis ulang area-layanan.html; build_trust menyisipkan blok ke beranda.
set -e
cd "$(dirname "$0")/.."
python3 scripts/build_portofolio_mockups.py   # sampul mockup portofolio, dipakai build_local/area/trust/portofolio
python3 scripts/build_services.py
python3 scripts/build_services_hub.py
python3 scripts/build_careers.py
python3 scripts/build_blog.py
python3 scripts/build_local.py
python3 scripts/build_area.py
python3 scripts/build_produk_kota.py
python3 scripts/hw_redirects.py
python3 scripts/build_kaltim_hw.py
python3 scripts/build_industri.py
python3 scripts/build_aplikasi.py
python3 scripts/build_app_seo.py
python3 scripts/build_about.py
python3 scripts/build_support.py
python3 scripts/build_trust.py
python3 scripts/build_portofolio.py
python3 scripts/build_infra.py
python3 scripts/build_pengadaan.py
python3 scripts/build_meeting.py
python3 scripts/build_liputan.py
python3 scripts/build_beranda_hero.py   # hero flat-lay di index.html (sesudah build_trust, sebelum build_gedung yang menyalinnya ke beranda.html)
python3 scripts/build_makna.py          # section Makna Altora di index.html (sesudah hero, sebelum build_gedung menyalin ke beranda.html)
python3 scripts/build_gedung.py
python3 scripts/purge_removed.py services.html algora.html 404.html
python3 scripts/apply_shell.py
python3 scripts/apply_stage.py
python3 scripts/apply_motion.py
python3 scripts/apply_seo.py
python3 scripts/apply_schema.py
python3 scripts/purge_removed.py --images
python3 scripts/clean_sitemap.py
python3 scripts/build_llms.py
python3 scripts/apply_perf.py
python3 scripts/apply_foundation.py
