# View tracker altora.id: Rencana Implementasi

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Statistik kunjungan altora.id (kunjungan, pengunjung unik, halaman, sumber, lokasi, perangkat) dibaca di `/admin/statistik`, tanpa cookie dan tanpa menyimpan IP.

**Architecture:**
- Pengumpulan: skrip kecil `assets/js/vt.js` di setiap halaman publik mengirim beacon ke Pages Function `/api/vt`.
- Penyimpanan: function itu menyimpan satu baris per kunjungan ke D1 (`STATS_DB`).
- Logika: semua aturan (bot, sumber, path, hash harian, ringkasan) ada di satu modul `lib/stats.js`. Modul ini diuji dengan `node:test` dan SQLite asli (`node:sqlite`) lewat adaptor mirip D1.
- Admin: halaman statis `admin/statistik.html` membaca `/api/admin/stats`, yang dicek ulang dengan `accessUser`.

**Tech Stack:**
- Cloudflare Pages Functions dan D1.
- JS vanilla.
- Node 26 (`node:test`, `node:sqlite`), tanpa dependensi baru.
- `npx wrangler pages dev`, hanya untuk uji lokal.

**Spec:** `design/specs/2026-12-15-view-tracker-design.md`

**Urutan:** Rencana ini dijalankan setelah rencana Altora ERP (`design/plans/2026-12-15-altora-erp.md`) selesai di-review akhir. Keduanya menyentuh `partials/footer.html` dan semua halaman lewat `apply_shell.py`.

**Ruling atas spec:**
- Spec menulis "hash dibuang setelah 2 hari". Rencana ini menafsirkannya mengikuti cara Plausible yang dirujuk spec: yang dihapus adalah **garam harian**, dan hanya garam hari ini dan kemarin yang disimpan.
- `vhash` tetap ada di baris sebagai ID harian yang tidak bisa dikaitkan lagi ke IP, karena hanya dipakai untuk menghitung pengunjung unik.

## Global Constraints

**Repo dan proses kerja**
- Repo kerja `/Users/icat/altora-landing`, branch `feat/cabang-bekasi`.
- Commit per path. Jangan ikutkan file tak terlacak milik pekerjaan lain (`assets/css/beranda-konsep.css`, `scripts/build_beranda_konsep.py`).
- Tanpa push, tanpa deploy. Jangan membuat D1 produksi, binding, atau menjalankan perintah yang mengubah akun Cloudflare: itu butuh izin user.
- Jangan jalankan `scripts/build_all.sh`.
- Tanpa dependensi npm baru. Tes memakai `node --test` dengan `node:sqlite`.
- `npx wrangler pages dev` hanya untuk uji lokal. `deploy.sh` memang sudah memakai wrangler untuk Pages.

**Privasi**
- Tanpa cookie, `localStorage`, atau `sessionStorage`.
- IP tidak pernah disimpan.
- Yang tersimpan dari perujuk hanya host-nya. Query string dan hash URL tidak disimpan.
- Path `/admin` dan `/admin/*` tidak dicatat.

**Aturan pencatatan**
- Origin yang diterima `/api/vt`: `https://altora.id`, `https://www.altora.id`, `http://localhost:<port>`, `http://127.0.0.1:<port>`. Origin lain mendapat 403.
- Hari dihitung sebagai tanggal **WITA (UTC+8)**, format `YYYY-MM-DD`.
- Dedupe: `vhash` dan path yang sama dalam **1800 detik** hanya dicatat sekali.
- Retensi `hits` **400 hari**. Garam harian yang lebih tua dari kemarin dihapus.

**D1**
- Binding `STATS_DB`, nama database produksi `altora-stats`.
- Skema dibuat otomatis dengan `CREATE TABLE IF NOT EXISTS` sekali per isolate.
- `/api/vt` tidak boleh merusak halaman: bila binding tidak ada atau D1 error, balasannya tetap `204`.

**Admin**
- `/api/admin/stats` mewajibkan `accessUser` dan hanya mengembalikan angka agregat, tanpa `vhash` dan tanpa baris mentah.

**Tampilan**
- Bahasa Indonesia.
- Halaman admin memakai skill `altora-design` dan `altora-uiux`. Grafik memakai skill `dataviz`.
- Halaman admin diberi `noindex,nofollow`.

## Review Focus

1. **Kiriman palsu atau berulang.** POST dari origin lain atau tanpa Origin, misalnya dari curl, ditolak 403 tanpa baris baru. Pengunjung yang me-refresh halaman yang sama berkali-kali dalam 30 menit dihitung sekali.
2. **Bot yang menjalankan JS dan pratinjau tautan.** Googlebot rendering, HeadlessChrome, facebookexternalhit, dan WhatsApp tidak menambah baris.
3. **Pergantian hari WITA.** Kunjungan pukul 23.59 WITA tercatat di hari itu. Pukul 00.00 WITA tercatat di hari berikutnya dengan garam baru, sehingga orang yang sama dihitung unik lagi.
4. **Database kosong atau baru dibuat.** Halaman admin menampilkan angka 0 dan pesan kosong, bukan error. Deploy pertama sebelum tabel ada tetap berjalan karena skema dibuat otomatis.
5. **Binding atau login hilang.** Tanpa `STATS_DB`, `/api/vt` membalas 204 dan `/api/admin/stats` membalas 503 dengan pesan Indonesia. Tanpa login, API admin membalas 401, lalu halaman admin menampilkan "Sesi admin habis, muat ulang halaman."

---

### Task 1: Modul `lib/stats.js` dan skema

**Files:**
- Create: `lib/stats.js`, `tests/d1-sqlite.mjs`, `tests/stats.test.mjs`

**Interfaces:**
- Consumes: `ymd`, `nowWita`, `sha256` dari `lib/meeting.js`, dipakai ulang dan tidak disalin.
- Produces:
  - `SCHEMA: string[]` berisi:
    - tabel `hits(id INTEGER PK AUTOINCREMENT, ts TEXT, day TEXT, path TEXT, ref_host TEXT, source TEXT, utm TEXT, country TEXT, city TEXT, device TEXT, vhash TEXT)` dengan index `(day)` dan `(vhash, path, ts)`;
    - tabel `salts(day TEXT PK, salt TEXT)`.
  - `ensureSchema(db) -> Promise<void>`, memoized per objek db (WeakSet).
  - `isBot(ua: string) -> boolean`.
  - `deviceOf(ua: string) -> 'mobile'|'tablet'|'desktop'`.
  - `sourceOf(refHost: string|null, utm: string|null) -> 'google'|'search'|'whatsapp'|'sosmed'|'internal'|'langsung'|'lain'`.
  - `cleanPath(p: unknown) -> string|null`, `cleanHost(h: unknown) -> string|null`, `allowedOrigin(origin: string|null) -> boolean`.
  - `witaDay(ms: number) -> string`.
  - `recordHit(db, {path, refHost, utm, country, city, device, ip, ua, now}) -> Promise<'saved'|'duplicate'>`, dengan `now` dalam epoch ms.
  - `summary(db, {from, to, today}) -> Promise<Summary>`. `Summary` berisi:
    - `totals{views, visitors}` dan `today{views, visitors}`;
    - `daily[{day, views, visitors}]`, kontinu dari `from` sampai `to` dan hari tanpa data bernilai 0;
    - `pages[{path, views, visitors}]`, maksimal 20, urut views menurun;
    - `sources[{source, views}]`, tanpa `internal`;
    - `refs[{host, views}]`, maksimal 10, tanpa host altora;
    - `countries[{country, views}]`;
    - `cities[{city, country, views}]`, maksimal 10;
    - `devices[{device, views}]`.
  - `prune(db, now) -> Promise<void>`.
  - Adaptor tes `makeD1() -> {prepare(sql).bind(...).run()/all()/first(), batch(stmts)}` di atas `DatabaseSync(':memory:')`, mendukung parameter `?1..?n` seperti D1.

- [ ] **Step 1: Tulis tes yang gagal** di `tests/stats.test.mjs` (`node:test` + `assert/strict`):
  - `isBot` bernilai true untuk:
    - `'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)'`
    - `'facebookexternalhit/1.1'`
    - `'WhatsApp/2.23.20.0 A'`
    - `'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 HeadlessChrome/120.0'`
    - `'curl/8.4.0'`
    - `''`
  - `isBot` bernilai false untuk UA Safari iPhone dan Chrome Windows biasa.
  - `deviceOf`:
    - iPhone → `mobile`;
    - `'Android 14; Mobile'` → `mobile`;
    - iPad → `tablet`;
    - Android tanpa `Mobile` → `tablet`;
    - Windows → `desktop`.
  - `sourceOf`:
    - `(null, null)` → `langsung`;
    - `'www.google.co.id'` → `google`;
    - `'www.bing.com'` dan `'duckduckgo.com'` → `search`;
    - `'wa.me'` dan `'web.whatsapp.com'` → `whatsapp`;
    - `'l.facebook.com'`, `'lm.facebook.com'`, `'www.instagram.com'`, `'t.co'`, `'www.linkedin.com'`, `'www.tiktok.com'`, `'www.youtube.com'` → `sosmed`;
    - `'altora.id'` dan `'www.altora.id'` → `internal`;
    - `'kompas.com'` → `lain`;
    - `(null, 'whatsapp')` → `whatsapp`;
    - `('kompas.com', 'instagram')` → `sosmed`, karena utm menang;
    - `(null, 'newsletter')` → `lain`.
  - `cleanPath`:
    - `'/aplikasi/erp?x=1#a'` → `'/aplikasi/erp'`;
    - `'/about.html'` → `'/about'`;
    - `'/index.html'` → `'/'`;
    - `'/beranda/'` → `'/beranda'`;
    - `'/'` → `'/'`;
    - `'https://evil.com/x'` → `null`;
    - `'/admin'` dan `'/admin/statistik'` → `null`;
    - path 201 karakter → `null`;
    - `123` → `null`.
  - `allowedOrigin`:
    - true untuk `'https://altora.id'`, `'https://www.altora.id'`, `'http://localhost:8788'`, `'http://127.0.0.1:4399'`;
    - false untuk `'https://altora-landing.pages.dev'`, `'https://evil.com'`, `null`.
  - `witaDay(Date.UTC(2026,11,15,15,59))` → `'2026-12-15'`. `witaDay(Date.UTC(2026,11,15,16,0))` → `'2026-12-16'`.
  - `recordHit` di `makeD1()`:
    - Hit pertama → `saved`.
    - IP, UA, dan path yang sama 29 menit kemudian → `duplicate`. 31 menit kemudian → `saved`. Path lain → `saved`.
    - Nama kolom `hits` persis daftar di Interfaces, dan tidak ada nilai kolom yang memuat string IP.
    - IP dan UA yang sama pada hari WITA berikutnya menghasilkan `vhash` berbeda.
    - Setelah garam hari D dibuat, `salts` hanya berisi D dan D-1.
  - `summary`, dengan data tiga hari yang di-seed:
    - `totals` dan `daily` cocok dengan perhitungan manual, termasuk hari kosong bernilai 0;
    - `pages` terurut;
    - `sources` tanpa `internal`.
  - `summary` pada db kosong → semua total 0 dan `daily` berisi nol sepanjang rentang.
  - `prune` menghapus hit yang lebih tua dari 400 hari dan menyimpan yang tepat 400 hari.
- [ ] **Step 2: Jalankan dan pastikan gagal.** `node --test tests/` → FAIL karena `lib/stats.js` belum ada.
- [ ] **Step 3: Implementasikan `lib/stats.js` sesuai Interfaces.**
  - `vhash = sha256(salt + '|' + ip + '|' + ua)`.
  - Garam diambil dengan `INSERT OR IGNORE` lalu `SELECT`, supaya aman saat dua permintaan datang bersamaan.
  - Penghapusan garam lama dijalankan saat garam hari baru dibuat.
  - `ts` disimpan sebagai UTC `YYYY-MM-DD HH:MM:SS`.
  - Komentar kepala file menjelaskan cara membuat D1 `altora-stats` dan binding `STATS_DB`. Isinya hanya petunjuk: perintahnya tidak dijalankan sekarang.
- [ ] **Step 4: Jalankan sampai lulus.** `node --test tests/` → semua PASS, tanpa peringatan selain ExperimentalWarning `node:sqlite` bila ada.
- [ ] **Step 5: Commit** `git commit -- lib/stats.js tests/d1-sqlite.mjs tests/stats.test.mjs`

### Task 2: Endpoint `/api/vt` dan `/api/admin/stats`

**Files:**
- Create: `functions/api/vt.js`, `functions/api/admin/stats.js`, `tests/handlers.test.mjs`

**Interfaces:**
- Consumes: semua ekspor `lib/stats.js` (Task 1), serta `json` dan `accessUser` dari `lib/meeting.js`.
- Produces:
  - `POST /api/vt` menerima body teks JSON `{p: string, r: string, u: string}`: path, host perujuk, dan `utm_source`. Body maksimal 1024 byte.
  - Balasan `/api/vt`:
    - `204` saat tersimpan, duplikat, bot, path ditolak, atau binding tidak ada;
    - `403` bila Origin tidak diizinkan;
    - `400` bila JSON tidak valid atau body terlalu besar;
    - `405` untuk metode lain.
  - `GET /api/admin/stats?days=1|7|30|90` → `{ok:true, user, range:{from,to}, ...Summary}`. Nilai `days` lain jatuh ke 7. `days=1` berarti hari ini saja.
  - Balasan error API admin: `401` tanpa login, `503` `{ok:false, error:'Database statistik belum terhubung.'}` tanpa binding.
  - `/api/admin/stats` memanggil `prune` setiap permintaan.

- [ ] **Step 1: Tulis tes yang gagal** di `tests/handlers.test.mjs`. Panggil `onRequest` atau `onRequestPost` dengan `new Request(...)` dan `env = {STATS_DB: makeD1()}`. `request.cf` diisi lewat `Object.defineProperty`, dan IP lewat header `CF-Connecting-IP`.
  - **Kasus sah:** Origin `https://altora.id`, UA iPhone, body `{p:'/aplikasi/erp', r:'www.google.com', u:''}`, cf `{country:'ID', city:'Balikpapan'}` → 204. Satu baris tersimpan dengan `source='google'`, `device='mobile'`, `country='ID'`, `city='Balikpapan'`.
  - **Origin ditolak:** Origin `https://evil.com` → 403. Tanpa Origin → 403. Keduanya tidak menambah baris.
  - **Body tidak valid:** JSON rusak → 400. Body 2000 byte → 400.
  - **Diabaikan dengan 204, tanpa baris:** UA Googlebot, `p:'/admin/statistik'`, dan `env = {}` (tanpa binding).
  - **Admin dev:** `GET http://localhost/api/admin/stats?days=7` dengan `env.MEET_DEV_ADMIN='1'` → 200, `ok:true`, `daily.length === 7`.
  - **Admin tanpa login:** request yang sama dengan URL `https://altora.id/...` dan tanpa header Access → 401.
  - **Admin tanpa binding:** `env` tanpa `STATS_DB` dan dengan flag dev → 503.
  - **Parameter `days`:** `days=abc` → `daily.length === 7`. `days=90` → `daily.length === 90`.
  - **Tanpa data mentah:** respons admin tidak memuat kunci `vhash` di mana pun.
- [ ] **Step 2: Jalankan.** `node --test tests/` → handler gagal karena file belum ada.
- [ ] **Step 3: Implementasikan kedua file** sebagai lapisan tipis di atas `lib/stats.js`. Ikuti pola `functions/api/admin/meet.js`.
- [ ] **Step 4: Jalankan sampai lulus.** `node --test tests/` → semua PASS.
- [ ] **Step 5: Commit** `git commit -- functions/api/vt.js functions/api/admin/stats.js tests/handlers.test.mjs`

### Task 3: Skrip pengumpul dan pemasangan di semua halaman

**Files:**
- Create: `assets/js/vt.js`, `tests/vt-client.test.mjs`
- Modify:
  - `partials/footer.html`: tambah `<script defer src="/assets/js/vt.js"></script>` sebelum `</footer>`.
  - `scripts/build_pages.sh` dan `deploy.sh`: tambah `--exclude='tests/'` bila rsync-nya belum mengecualikannya.
  - `.gitignore`: pastikan `.wrangler/` ada.
- Generated: halaman publik lewat `python3 scripts/apply_shell.py`, dengan diff hanya baris footer.

**Interfaces:**
- Consumes: kontrak `POST /api/vt` (Task 2).
- Produces: setiap halaman publik memuat `vt.js`. Halaman `admin/` tidak memuatnya karena `apply_shell.py` melewati `admin/`.

- [ ] **Step 1: Tulis tes yang gagal** di `tests/vt-client.test.mjs`:
  - Isi `assets/js/vt.js` tidak memuat `cookie`, `localStorage`, `sessionStorage`, atau `document.referrer` yang dikirim utuh. Yang dikirim harus `new URL(document.referrer).host`.
  - `vt.js` dijalankan di sandbox `node:vm` dengan `window/location/navigator/document` tiruan. Hasil yang diharapkan:
    - di `altora.id/aplikasi/erp?utm_source=whatsapp` mengirim satu beacon ke `/api/vt` berisi `{p:'/aplikasi/erp', r:<host perujuk>, u:'whatsapp'}`;
    - tidak mengirim apa pun untuk `/admin/statistik`, `navigator.webdriver === true`, dan hostname `altora-landing.pages.dev`;
    - memakai `fetch(..., {keepalive:true, method:'POST'})` bila `sendBeacon` tidak ada.
  - Semua `*.html` publik yang memuat footer partial juga memuat `/assets/js/vt.js`, dan tidak ada file di `admin/` yang memuatnya.
- [ ] **Step 2: Jalankan.** `node --test tests/vt-client.test.mjs` → FAIL.
- [ ] **Step 3: Implementasikan `vt.js`** sebagai IIFE kecil. Beacon dikirim setelah `load`, atau langsung bila `document.readyState === 'complete'`. Ubah footer partial lalu jalankan `apply_shell.py`.
- [ ] **Step 4: Uji ujung ke ujung lokal.**
  - Jalankan `npx wrangler pages dev /Users/icat/altora-landing --port 8788 --d1 STATS_DB=altora-stats-local --binding MEET_DEV_ADMIN=1 --compatibility-date 2026-10-28` di background.
  - Buka `/`, `/aplikasi/erp`, dan `/about` di browser. `GET /api/admin/stats?days=1` menunjukkan `totals.views === 3`, dan me-refresh `/` tidak menambah angka.
  - Tidak ada error di konsol, dan request `/api/vt` dikirim setelah `load`.
  - Hentikan server sesudahnya. Folder `.wrangler/` tidak ikut commit.
- [ ] **Step 5: Jalankan pemeriksaan.** `node --test tests/` → PASS. `python3 scripts/check_links.py` → exit 0. `python3 scripts/check_erp_page.py` → OK. `git diff --stat` hanya berisi baris footer di halaman publik ditambah file Task 3.
- [ ] **Step 6: Commit** per path: `assets/js/vt.js`, test, partial, skrip build, `.gitignore`, dan halaman yang diubah `apply_shell.py`.

### Task 4: Halaman admin `/admin/statistik`

**Files:**
- Create: `admin/statistik.html` (ditulis tangan seperti `admin/meeting.html`), `assets/js/stats-admin.js`, `assets/css/stats-admin.css`
- Modify: `admin/meeting.html`. Tambah navigasi antar halaman admin ("Jadwal meeting" · "Statistik") di kedua halaman.

**Interfaces:**
- Consumes: `GET /api/admin/stats` (Task 2).

- [ ] **Step 1: Halaman dan skrip.**
  - Pemilih periode: Hari ini / 7 hari / 30 hari / 90 hari. Default 7 hari. Pilihan tersimpan di URL `?days=` saja, tanpa storage.
  - Kartu angka: Kunjungan dan Pengunjung unik untuk periode terpilih, ditambah angka hari ini.
  - Grafik harian SVG: batang kunjungan dan garis pengunjung, dengan sumbu tanggal format Indonesia (`15 Des`).
  - Tabel: Halaman terpopuler (path, kunjungan, pengunjung), Sumber kunjungan, Perujuk teratas, Negara dan kota, Perangkat.
  - Label sumber:
    - `google` → Google
    - `search` → Mesin pencari lain
    - `whatsapp` → WhatsApp
    - `sosmed` → Media sosial
    - `langsung` → Langsung
    - `lain` → Situs lain
  - Label perangkat: `mobile` → HP, `tablet` → Tablet, `desktop` → Desktop.
  - Status:
    - loading: skeleton;
    - kosong: "Belum ada kunjungan tercatat untuk periode ini.";
    - 401: "Sesi admin habis, muat ulang halaman.";
    - 503: pesan dari API;
    - error jaringan: "Gagal memuat statistik. Coba lagi." dengan tombol Coba lagi.
  - Angka diformat `toLocaleString('id-ID')` dengan `tabular-nums`.
- [ ] **Step 2: Verifikasi di browser** dengan server wrangler lokal dari Task 3.
  - Seed sekitar 30 kunjungan lewat POST ke `/api/vt`: Origin `http://localhost:8788`, `CF-Connecting-IP` dan UA bervariasi, serta path dan perujuk berbeda.
  - Buka `/admin/statistik` di 1440×900 dan 375×812 dengan pane terlihat. Cek:
    - angka cocok dengan respons API;
    - pergantian periode bekerja;
    - status kosong benar (D1 baru, `?days=1` sebelum seed);
    - status 401 benar (jalankan tanpa `MEET_DEV_ADMIN`);
    - tidak ada scroll horizontal;
    - tidak ada error konsol.
  - Simpan screenshot di folder scratchpad sesi.
- [ ] **Step 3: Jalankan pemeriksaan.** `node --test tests/` → PASS. `python3 scripts/check_links.py` → exit 0.
- [ ] **Step 4: Commit** `git commit -- admin/statistik.html admin/meeting.html assets/js/stats-admin.js assets/css/stats-admin.css`

## Setelah rencana selesai (bukan bagian implementasi, butuh izin user)

Langkah produksi, dijalankan hanya bila user mengizinkan:
1. Buat D1 `altora-stats`.
2. Tambahkan binding `STATS_DB` ke `deployment_configs.production` proyek Pages `altora-landing`, berdampingan dengan `MEET_DB`, memakai `cf`.
3. Deploy dengan `./deploy.sh --go`.
4. Cek `/api/vt` membalas 204 dan `/admin/statistik` menampilkan data.
