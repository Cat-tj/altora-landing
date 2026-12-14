# Altora ERP di altora.id: Rencana Implementasi

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Halaman produk `/aplikasi/erp` (Altora ERP) dengan fitur andalan berbentuk tab berjalan dan klip layar, ditambah kartu di beranda/hub, link di footer, dan halaman SEO `/aplikasi-erp`.

**Architecture:** Altora ERP menjadi entri pertama di `APPS` (`scripts/build_aplikasi.py`). `detail()` mendapat bagian opsional (`highlights`, `tidy`, `flow`, `packages`, `related`) yang hanya dirender bila kuncinya ada. Interaksi tab ada di satu file JS kecil yang hanya dimuat di halaman ERP. Klip dan gambar direkam dari ERP lokal (proyek sinergi-supply) yang memakai database demo terpisah berisi data contoh.

**Tech Stack:** Python 3 (generator HTML statis), CSS (`assets/css/apps.css`), JS vanilla, Playwright (milik `/Volumes/SSD ICat/Projects/sinergi-supply/node_modules`), ffmpeg, Cloudflare Pages (deploy terpisah, butuh izin).

**Spec:** `design/specs/2026-12-15-altora-erp-design.md`

## Global Constraints

- Repo kerja `/Users/icat/altora-landing`, branch `feat/cabang-bekasi`. Commit per path; jangan ikutkan file tak terlacak milik pekerjaan lain (`assets/css/beranda-konsep.css`, `scripts/build_beranda_konsep.py`). Tanpa push, tanpa deploy.
- Jangan jalankan `scripts/build_all.sh`. Jalankan hanya generator yang disebut per task.
- Tampilan: muat skill `altora-design` dan `altora-uiux`. Satu aksen ungu, tanpa gaya merah ala referensi.
- Paket tampil **tanpa harga**: tidak boleh ada `Rp`, "mulai dari", "/bulan", atau angka harga.
- Kata yang dilarang di halaman ERP: "satu-satunya", "tidak seperti ERP lain", "katering", "catering", "mandays", "porsi", "Abixell", "Adrina", "peran sendiri", "kuota", "top-up", "Ringkasan Pagi", "Analytics", "input massal", "riwayat permanen".
- PPh 21 boleh disebut sebagai modul, tapi tidak boleh ada klaim "aturan terbaru", "TER", "PP 58", atau "PMK 168".
- Altora Teams tetap aplikasi terpisah; halaman ERP hanya menautnya.
- Data di klip/gambar hanya data contoh fiktif berakhiran "(Demo)". Tidak ada data klien nyata.
- Klip: MP4 H.264 tanpa audio, 1280×800, 5–8 detik, maksimal 1 048 576 byte per file, `faststart`.
- Proyek sinergi-supply: tidak ada file yang diubah dan database `sinergisupply` tidak disentuh. Hanya database baru `sinergisupply_demo` yang boleh dibuat dan diisi.
- Bahasa Indonesia untuk semua teks.

## Review Focus

1. **Layar HP (375 px):** deretan 5 tab tidak boleh membuat halaman bergeser ke samping. Tab boleh di-scroll horizontal di dalam barisnya, dan bingkai klip tetap pas lebar layar.
2. **Klip gagal atau koneksi lambat:** poster tetap terlihat dan tidak ada bingkai kosong atau ikon rusak. Pergantian tab otomatis tetap jalan memakai durasi cadangan.
3. **`prefers-reduced-motion: reduce`:** tidak ada autoplay, tidak ada pergantian tab otomatis, garis progres tidak bergerak, dan yang tampil hanya poster.
4. **Keyboard dan pembaca layar:** panah kiri/kanan berpindah tab, fokus terlihat, dan `aria-selected` ikut berubah. Pergantian otomatis berhenti saat tab di-hover, difokus, atau diklik (WCAG 2.2.2).
5. **Performa:** klip tidak diunduh sebelum bagiannya mendekati layar, hanya klip aktif yang diunduh, ukuran bingkai dicadangkan dengan `aspect-ratio` sehingga tidak ada pergeseran layout, dan halaman lain tidak memuat JS ini.

---

### Task 1: Database demo dan aset klip/gambar

Butuh izin user (database baru + seed), dan izin ini diminta bersama persetujuan rencana.

**Files:**
- Create: `design/source/erp/record.mjs` (skrip Playwright perekam), `design/source/erp/README.md` (cara mengulang rekaman)
- Create: `assets/video/erp-hl-{tabs,draft,raphael,search,guide}.mp4`
- Create: `assets/img/apps/erp-hl-{tabs,draft,raphael,search,guide}.webp` (poster, 1280×800)
- Create: `assets/img/apps/erp-overview.webp` (hero; samakan dimensi dan kualitas dengan `assets/img/apps/teams-overview.webp`)
- Create: `assets/img/apps/erp-tidy-{table,filter,import,print,approval,coretax}.webp` (potongan layar untuk kartu bento)

**Interfaces:**
- Produces: nama file aset di atas. Task 2 merujuknya lewat id (`tabs`, `draft`, `raphael`, `search`, `guide`; `table`, `filter`, `import`, `print`, `approval`, `coretax`).

- [ ] **Step 1: Siapkan database demo.** Buat `sinergisupply_demo` di Postgres lokal yang sama. Bentuk `DATABASE_URL`-nya di dalam proses dari `backend/.env` dengan nama database diganti; jangan pernah mencetak kredensial. Jalankan `npx prisma migrate deploy`, lalu seed standar proyek (lihat `backend/package.json`), lalu `npx tsx scripts/seed-dummy-2y.ts`. Semua langkah memakai URL demo.
- [ ] **Step 2: Verifikasi data.** Hitung customer berkode `DMY-` (harus ≥ 10) dan invoice (harus > 100). Pastikan `sinergisupply` tidak berubah: jumlah customer tetap 7 dan invoice tetap 11. Di database demo, ubah nama perusahaan menjadi "PT Contoh Usaha Nusantara (Demo)" lewat layar Pengaturan.
- [ ] **Step 3: Jalankan ERP lokal ke database demo.** Backend di port 3500 dengan `DATABASE_URL` demo, frontend di port 5500. Cek dulu kedua port kosong. Bila terpakai, berhenti dan laporkan; jangan mematikan proses user. Login memakai akun dari `backend/prisma/seed-default-admin.ts`, dan kredensialnya tidak ditulis di laporan.
- [ ] **Step 4: Rekam 5 klip** dengan `record.mjs` (Chromium, viewport 1280×800, `recordVideo`):
  - `tabs`: buka Sales Order, Invoice, dan Customer sebagai tab, berpindah antar tab, reload, lalu tab kembali.
  - `draft`: isi form setengah jalan, pindah tab, reload, lalu banner "Draft dipulihkan" muncul.
  - `raphael`: Alt+R, ketik permintaan membuat produk, kartu pratinjau muncul, lalu Apply. Backend lokal tidak punya kunci model AI, jadi respons chat dan apply disadap dengan `page.route`. Bentuk responsnya harus persis tipe yang dipakai `frontend/src/components/layout/RaphaelChat.tsx` dan backend `raphael-plans.ts`, dan isinya mencerminkan perilaku nyata. Catat ini di README.
  - `search`: Ctrl/Cmd+K, ketik kode produk demo tanpa tanda baca, lalu hasil dengan tanda baca ditemukan.
  - `guide`: di combobox, ketik nama yang belum ada, muncul "tidak ditemukan", klik "Tambah di Master", lalu master terbuka dengan nama terisi.
- [ ] **Step 5: Konversi.** ffmpeg: potong 5–8 detik, H.264, tanpa audio, `-movflags +faststart`, CRF dinaikkan sampai ≤ 1 048 576 byte. Poster = frame paling representatif, disimpan sebagai webp kualitas 80. Ambil juga hero dan 6 potongan bento.
- [ ] **Step 6: Verifikasi.** `ls -l assets/video/erp-hl-*.mp4` menunjukkan 5 file ≤ 1 048 576 byte. `ffprobe` menunjukkan durasi 5–8 detik, 1280×800, tanpa stream audio. Cek semua gambar secara visual: tidak ada nama non-"(Demo)".
- [ ] **Step 7: Matikan server ERP lokal.** Database demo dibiarkan untuk rekaman ulang. Commit:

```bash
git add -- assets/video/erp-hl-*.mp4 assets/img/apps/erp-*.webp design/source/erp/
git commit -m "Aset klip dan gambar Altora ERP dari data demo" -- assets/video assets/img/apps design/source/erp
```

---

### Task 2: Entri Altora ERP dan bagian halaman di generator

**Files:**
- Create: `scripts/check_erp_page.py`
- Modify: `scripts/build_aplikasi.py`
- Generated: `aplikasi/erp.html`, `aplikasi.html`, `index.html` (blok kartu), `sitemap.xml`

**Interfaces:**
- Consumes: id aset dari Task 1.
- Produces (dipakai Task 3 dan 4):
  - Markup `<section class="svd-sec erp-hl" id="fitur-andalan" data-erp-hl>` berisi:
    - `div.erp-hl-tabs[role=tablist]` dengan 5 `button.erp-hl-tab[role=tab]`. Id-nya `erp-hl-tab-{i}`, punya `aria-controls="erp-hl-panel-{i}"` dan `data-i`, berisi `h3`, `p`, dan `span.erp-hl-bar > i`.
    - `div.erp-hl-stage` dengan 5 `div.erp-hl-panel[role=tabpanel]`. Id-nya `erp-hl-panel-{i}` dan panel selain yang pertama memakai atribut `hidden`. Tiap panel berisi `figure.ap2-shot.erp-hl-frame > video` dengan atribut `muted playsinline loop preload="none" width="1280" height="800" poster=… data-src=…` (tidak pakai `src`).
  - Bagian lain: `section.erp-tidy`, `section.erp-flow`, `section.erp-pk#paket`.
  - Fungsi Python: `quote_link(name: str, paket: str) -> str`, `highlights_sec(a: dict) -> str`, `tidy_sec(a: dict) -> str`, `flow_sec(a: dict) -> str`, `packages_sec(a: dict) -> str`.
  - Halaman ERP memuat `<script defer src="/assets/js/erp-features.js"></script>` lewat `extra_head` dari `shell()`.

- [ ] **Step 1: Tulis checker yang gagal.** Buat `scripts/check_erp_page.py`. Checker mem-parse HTML dengan `html.parser`/regex, mencetak setiap pelanggaran, dan keluar dengan kode 1 bila ada yang gagal. Asersi:
  - `aplikasi/erp.html` ada dan `h1` persis "Altora ERP: penjualan, pembelian, gudang, keuangan, dan pajak dalam satu sistem.".
  - Urutan id/kelas bagian: `fitur-andalan` → `erp-tidy` → `fitur` → `erp-flow` → `paket` → FAQ → `pd-cta`.
  - Ada 5 tab dengan judul persis, berurutan: "Workspace multi-tab", "Isian tidak pernah hilang", "Raphael, asisten AI berbahasa Indonesia", "Cari apa saja dengan Ctrl/Cmd+K", "ERP yang menuntun". `aria-controls` setiap tab cocok dengan id panelnya.
  - Setiap `video` punya `preload="none"`, `muted`, `playsinline`, `width`/`height`, tidak punya `src`, dan file `poster` serta `data-src`-nya ada di disk. Setiap mp4 ≤ 1 048 576 byte.
  - Paket berisi tepat "Starter", "Business", "Enterprise", dan setiap kartu punya link `quote_link` ke `wa.me`.
  - Ada tautan ke `/aplikasi/teams`.
  - Tidak ada pola harga (`Rp\s?\d`, "mulai dari", "/bulan") dan tidak ada kata terlarang dari Global Constraints (tidak peka huruf besar/kecil). Pola PPh 21: `PPh\s*21[^.]{0,80}(terbaru|\bTER\b|PP 58|PMK 168)` tidak boleh ada.
  - Kartu pertama di `aplikasi.html` dan di blok `ap2-cards` `index.html` mengarah ke `/aplikasi/erp`.
  - `sitemap.xml` memuat `https://altora.id/aplikasi/erp`.
  - `aplikasi/teams.html` masih ada dan judulnya masih "Altora Teams | Aplikasi Buatan Altora".
- [ ] **Step 2: Jalankan dan pastikan gagal.** `python3 scripts/check_erp_page.py` → gagal "aplikasi/erp.html tidak ada", exit 1.
- [ ] **Step 3: Tambahkan entri `'erp'` sebagai kunci pertama `APPS`.**
  - Kunci standar: `name='Altora ERP'`, `tag='ERP operasional lintas industri'`, `h1` sesuai checker, `lead`, `short`, `shots=[('erp-overview', …, 'Dasbor')]`, `modules` (8 modul spec), `faq` (4 pertanyaan spec).
  - Kunci baru: `highlights` (`list[tuple[id, judul, deskripsi]]`), `tidy` (`list[tuple[id, judul, deskripsi]]`), `flow=['Penawaran','Sales order','Invoice','Jurnal','Laporan']`, `packages` (`list[tuple[nama, untuk_siapa, list[str] isi]]` dari spec bagian Paket, ditambah catatan Raphael add-on), `related=('Butuh KPI, cuti, dan kinerja tim? Lihat Altora Teams', '/aplikasi/teams')`.
  - Isi `SEO['erp'] = ('/aplikasi-erp', 'Aplikasi ERP Indonesia')`.
  - Teks ditulis builder sesuai spec dan aturan klaim.
- [ ] **Step 4: Implementasikan fungsi-fungsi di Interfaces dan sisipkan ke `detail()`.**
  - Urutan bagian sesuai checker. Bagian baru hanya muncul bila kuncinya ada, sehingga halaman aplikasi lain byte-identik dengan sebelumnya.
  - Catatan "Rekaman dari ERP demo; semua datanya data contoh." diletakkan di bawah panggung klip.
  - `quote_link` mengikuti pola `demo_link` dengan teks "Halo Altora, saya ingin minta penawaran {name} paket {paket}.".
  - Perbarui judul dan deskripsi `hub()` agar menyebut Altora ERP.
- [ ] **Step 5: Bangun.** `python3 scripts/build_aplikasi.py`, lalu `git diff --stat -- aplikasi/` hanya menunjukkan `aplikasi/erp.html` baru dan `aplikasi.html` berubah. Halaman aplikasi lain tidak berubah.
- [ ] **Step 6: Jalankan checker sampai lulus.** `python3 scripts/check_erp_page.py` → "OK", exit 0. Jalankan juga `python3 scripts/check_links.py` → exit 0.
- [ ] **Step 7: Commit.** `git commit -- scripts/check_erp_page.py scripts/build_aplikasi.py aplikasi/erp.html aplikasi.html index.html sitemap.xml`

---

### Task 3: Gaya dan interaksi fitur andalan

**Files:**
- Modify: `assets/css/apps.css` (tambah blok `/* Altora ERP */` di akhir; pastikan apps.css memang dimuat di `aplikasi/erp.html`, dan bila tidak, muat lewat `extra_head` di Task 2)
- Create: `assets/js/erp-features.js`

**Interfaces:**
- Consumes: markup dari Task 2.
- Produces: kelas status `is-active` pada tab dan panel, `is-paused` pada `[data-erp-hl]`, dan `js-on` pada `[data-erp-hl]` setelah JS aktif. Variabel CSS `--erp-dur` (ms) dipakai animasi `.erp-hl-bar > i`.

- [ ] **Step 1: CSS.**
  - Tanpa `js-on`: semua panel terlihat bertumpuk dan tab tampil sebagai daftar statis.
  - Dengan `js-on`: hanya panel aktif yang terlihat. Garis progres `.erp-hl-tab.is-active .erp-hl-bar > i` beranimasi `width 0→100%` selama `var(--erp-dur)` dengan `linear`, dan berhenti (`animation-play-state: paused`) saat `.is-paused`.
  - `.erp-hl-frame` memakai `aspect-ratio: 1280/800`.
  - Di bawah 720 px, `.erp-hl-tabs` jadi baris yang bisa di-scroll horizontal (`overflow-x:auto`, `scroll-snap`).
  - `@media (prefers-reduced-motion: reduce)`: tanpa animasi progres.
  - Bento `erp-tidy` 3 kolom di desktop, 1 kolom di HP. Kartu paket `erp-pk` 3 kolom, 1 kolom di HP. Alur `erp-flow` berupa langkah berpanah yang membungkus di HP.
  - Transisi 150–200 ms ease-out, tanpa `transition: all`.
- [ ] **Step 2: JS (`erp-features.js`, IIFE, tanpa dependensi).**
  - Cari `[data-erp-hl]` dan keluar bila tidak ada. Tambahkan `js-on`.
  - `select(i, {user})`: tukar `is-active`, `aria-selected`, `tabindex` (roving), dan `hidden` pada panel. Isi `video.src` dari `data-src` hanya untuk klip aktif, lalu `play()` dengan menangkap promise-nya. Pause klip lain. Pemilihan oleh user menghentikan rotasi otomatis.
  - Rotasi otomatis: durasi = `video.duration` × 1000 bila sudah diketahui, dengan cadangan `DUR_MS = 7000` bila belum atau bila klip error. Tetapkan `--erp-dur` dan restart animasi garis (hapus lalu tambah kelas).
  - Jeda: `IntersectionObserver` (threshold 0.25) memutar hanya saat terlihat. Hover atau fokus di dalam bagian menambah `is-paused` dan mem-pause klip, lalu dilanjutkan saat keluar kecuali user sudah memilih.
  - `prefers-reduced-motion: reduce`: tidak ada rotasi, tidak mengisi `src`, poster saja.
  - Keyboard pada tablist: ArrowLeft/ArrowRight/Home/End memindah fokus dan memilih.
  - Error video: poster tetap tampil dan rotasi memakai `DUR_MS`.
- [ ] **Step 3: Verifikasi di browser.** Sajikan repo dengan `python3 -m http.server 4399 --directory /Users/icat/altora-landing` (preview_start atau sesuai alat yang tersedia), lalu buka `/aplikasi/erp.html` dengan pane browser terlihat dan cek:
  - (a) Tab berganti otomatis dan garis progres berjalan.
  - (b) Klik tab memilih dan rotasi berhenti.
  - (c) Panah kanan berpindah tab.
  - (d) Di daftar jaringan, hanya klip aktif yang diunduh dan tidak ada klip yang diunduh sebelum di-scroll ke bagiannya.
  - (e) Di lebar 375, `document.documentElement.scrollWidth === innerWidth`.
  - (f) Dengan emulasi reduced motion, tidak ada request mp4.
  - (g) Tidak ada error di konsol.
  - (h) `/aplikasi/teams.html` tidak memuat `erp-features.js`.
- [ ] **Step 4: Commit.** `git commit -- assets/css/apps.css assets/js/erp-features.js`

---

### Task 4: Integrasi ke seluruh situs

**Files:**
- Modify: `partials/footer.html` (tambah `<a href="/aplikasi/erp">Altora ERP</a>` tepat setelah "Semua aplikasi", sebelum FieldOps; Teams tetap)
- Modify: `scripts/build_app_seo.py` (entri `PAGES['erp']`: `url='/aplikasi-erp'`, `apps=['erp']`, pola mengikuti `PAGES['teams']`, kata kunci "aplikasi ERP", "software ERP Indonesia", "ERP pajak Coretax")
- Modify: `scripts/build_about.py` (tambah ERP di depan `APPS`), `scripts/build_llms.py` (baris aplikasi menyebut Altora ERP dan menaut `/aplikasi/erp`)
- Modify: `scripts/check_erp_page.py` (tambah asersi Task 4)
- Generated: semua halaman publik (footer via `apply_shell.py`), `aplikasi-erp.html`, `about.html`, `llms.txt`, `sitemap.xml`

**Interfaces:**
- Consumes: entri `APPS['erp']` dan `SEO['erp']` dari Task 2.

- [ ] **Step 1: Tambah asersi ke checker.**
  - `aplikasi-erp.html` ada, menaut `/aplikasi/erp`, dan lulus aturan kata terlarang yang sama.
  - Footer `index.html` dan `aplikasi/teams.html` memuat `/aplikasi/erp` sebelum `/aplikasi/fieldops`, dan `/aplikasi/teams` tetap ada.
  - `llms.txt` memuat "Altora ERP".
  - `sitemap.xml` memuat `/aplikasi-erp`.
- [ ] **Step 2: Jalankan checker** → gagal pada asersi baru.
- [ ] **Step 3: Ubah partial dan generator di atas, lalu jalankan:** `python3 scripts/build_app_seo.py`, `python3 scripts/build_about.py`, `python3 scripts/build_llms.py`, `python3 scripts/apply_shell.py`.
  - Periksa `git diff --stat`. Perubahan footer wajar menyentuh banyak halaman.
  - Bila ada perubahan lain di luar footer, blok yang dimaksud, dan file baru, kembalikan (pola yang sama terjadi pada `build_gedung.py` 13 Des).
- [ ] **Step 4: Jalankan** `python3 scripts/check_erp_page.py` → OK dan `python3 scripts/check_links.py` → exit 0.
- [ ] **Step 5: Commit** per path, hanya file yang berubah karena task ini.

---

### Task 5: Review akhir (reviewer terpisah, Opus)

- [ ] **Step 1: Review menyeluruh** atas diff Task 1–4 terhadap spec, Global Constraints, Review Focus 1–5, serta skill `altora-design` dan `altora-uiux` (hierarki, kontras, fokus, jarak, copy).
- [ ] **Step 2: Cek di browser**, desktop 1440×900 dan HP 375×812: halaman ERP, beranda (kartu pertama), `/aplikasi`, `/aplikasi-erp`, `/aplikasi/teams`. Pane browser harus terlihat saat mengukur.
- [ ] **Step 3: Perbaiki temuan** lewat subagent implementer, lalu jalankan ulang checker dan check_links.
- [ ] **Step 4: Laporkan** ke user berikut screenshot. Minta izin deploy terpisah (`./deploy.sh --go`).
