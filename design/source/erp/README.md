# Aset klip & gambar Altora ERP: cara mengulang

Klip (`assets/video/erp-hl-*.mp4`), poster, hero, dan potongan bento (`assets/img/apps/erp-*.webp`) direkam dari
ERP lokal (proyek `sinergi-supply`) yang memakai database terpisah **`sinergisupply_demo`** berisi data contoh fiktif.
Database asli `sinergisupply` tidak pernah disentuh, dan tidak ada file di proyek sinergi-supply yang diubah.

## 1. Database demo

```bash
cd design/source/erp
node demo-db.mjs rebuild     # drop + create sinergisupply_demo, migrate deploy, seed standar, sanitasi, seed dummy 2 tahun
node demo-db.mjs counts      # jumlah customer (DMY-) & invoice di kedua database
```

`demo-db.mjs` membaca `DATABASE_URL` dari `backend/.env` sinergi-supply di dalam proses, mengganti nama database
menjadi `sinergisupply_demo`, lalu menjalankan perintah proyek dengan env itu. URL dan kredensial tidak pernah dicetak
(keluaran proses anak disaring). Perintah `sql main` membuka sesi `default_transaction_read_only=on`.

Urutan `rebuild` (semuanya ke database demo):

1. `CREATE DATABASE sinergisupply_demo`
2. `npx prisma migrate deploy`
3. Seed standar seperti `deploy/deploy.sh` mode seed: `prisma/seed.ts`, `prisma/seed-coa.ts`, `prisma/seed-warehouse.ts`
4. **Sanitasi** (`node demo-db.mjs sanitize`): `prisma/seed.ts` membawa data asli (nama perusahaan, e-mail owner,
   direktur & pemegang saham dari akta beserta NIK/NPWP). Di database demo data itu diganti: perusahaan menjadi
   "PT Contoh Usaha Nusantara (Demo)" dengan alamat/e-mail contoh, user owner menjadi "Owner (Demo)", direktur menjadi
   nama "(Demo)" berkode `DMY-NIK-*`, dan pemegang saham dihapus supaya seed dummy membuat 3 pemegang saham "(Demo)".
5. `scripts/seed-dummy-2y.ts` dengan **dua tambalan** (`node demo-db.mjs seed-dummy`). Tambalan dipasang pada salinan
   sementara di tmpdir (bukan di proyek); import relatifnya diarahkan ke file asli proyek, dan selain dua hal ini isi
   skrip tidak diubah:
   - Skrip per 15 Des 2026 gagal pada aturan invoice terbaru ("customer dengan >= 2 Site aktif wajib memilih
     Project/Site"), karena 35% quotation dibuat tanpa Site. Salinan memaksa pemilihan Site untuk customer multi-site.
   - Sebelum `src/config/database.ts` dimuat, salinan membuat klien Prisma bersama (`globalThis.prismaBase`) dengan
     extension `stampUpdatedBy` yang sama dan batas transaksi interaktif 60 detik (bawaan Prisma 5 detik). Tanpa ini,
     pembayaran invoice gagal `P2028 Transaction already closed` saat mesin sibuk (load average 30-60 saat direkam).
   Seed ini juga dijalankan dengan `NODE_ENV=test` supaya log query Prisma mati.

Langkah seed standar diulang sampai 3 kali bila gagal (semuanya idempoten; `seed-coa.ts` hanya mengisi bila tabel
akun masih kosong, dan transaksinya batal utuh bila gagal).

Persiapan rekaman (`node demo-db.mjs prep-recording`, ikut di akhir `rebuild`; hanya database demo):

- Master Satuan (`Uom`) diisi dari satuan teks yang dipakai produk demo (seed dummy tidak mengisinya), supaya draf
  "Buat produk" Raphael di klip memakai satuan yang memang ada di master.
- `Company.productTextUppercase = false`: nama produk demo berhuruf campuran dan berakhiran "(Demo)".
- Satu Jenis Layanan + item contoh ("Pemeliharaan Fasilitas (Demo)") untuk kontrak demo. Layanan bawaan seed standar
  bertema industri client, jadi tidak dipakai.
- Penanda **"DATA DUMMY"** (seed dummy mengisinya di `Product.description`, `*.notes` Invoice/Quotation/DO/PO/Customer/
  Project/dll, `BankStatement.matchNote`, `JournalEntry.description`, `PettyCashEntry.keterangan`) dibuang di semua kolom
  teks database demo lewat blok `DO` di `prep-recording` (bagian "(DATA DUMMY)" / "DATA DUMMY - " dihapus, sisa kosong
  menjadi NULL). Baris `ApprovalRuleSubstitute`/`ApprovalStepSubstitute` yang tersisa dari rekaman lama juga dihapus.
  Karena ikut di `prep-recording`, langkah ini berjalan lagi setiap `rebuild` dan aman diulang.
- Nama Project/Site, gudang, dan pengguna admin diberi akhiran "(Demo)" (seed dummy menamai site secara generik,
  mis. "Gudang Pusat"), supaya semua nama yang tampil di rekaman berakhiran "(Demo)".

## 2. Menjalankan ERP lokal: salinan terisolasi

Server dev sinergi-supply milik user (port 3500/5500) tidak disentuh. Backend dan frontend dijalankan dari **salinan
kode** di folder kerja sementara, ke database demo, di port 3510/5510:

```bash
export DEMO_WORK_DIR=/tmp/altora-erp-demo    # bawaan: <tmpdir>/altora-erp-demo
node demo-servers.mjs prepare   # rsync backend & frontend (tanpa node_modules, .backup-store, uploads, dist); node_modules = symlink
node demo-servers.mjs check     # pastikan tidak ada path tulis di dalam folder proyek
node demo-servers.mjs build     # vite build salinan frontend (VITE_API_URL=/api/v1)
node demo-servers.mjs start     # backend tsx :3510 + vite preview :5510 (proxy /api, /uploads, /health -> :3510)
```

Yang diubah **hanya pada salinan** (proyek asli tidak berubah):

- `backend/.env` salinan: `DATABASE_URL` -> `sinergisupply_demo`, `PORT=3510`, `FRONTEND_URL`, `UPLOAD_DIR` ke folder
  kerja. Env proses juga mengarahkan `BACKUP_DIR`, `RAPHAEL_PLAN_DIR`, `RAPHAEL_EXPORT_DIR`, `TMPDIR` ke folder kerja.
- `backend/.backup-store/config.json` salinan: backup terjadwal mati (`enabled:false`, `schedule:'disabled'`), jadi
  tidak ada backup susulan. Folder `.backup-store` proyek tidak dipakai (lokasinya dari `__dirname` salinan).
- `backend/src/server.ts`: `listen` hanya di `localhost` (aslinya semua antarmuka), karena akun admin bawaan dipakai.
- `backend/src/config/database.ts`: log query Prisma mati dan batas transaksi interaktif 60 detik (bawaan 5 detik);
  saat direkam, mesin sangat sibuk (load average 20-60) sehingga transaksi 5 detik sering kedaluwarsa (`P2028`).
- `frontend/vite.config.ts`: proxy ke :3510, port 5510 `strictPort`, alias `@` absolut, `cacheDir` di folder kerja.
- **Nama produk**: logo & wordmark "Abixell One" di kepala aplikasi diganti simbol Altora
  (`assets/img/altora-symbol.svg`) + "Altora ERP"; teks "Abixell One" lain yang tampil (judul tab, header Home,
  panduan, panel Raphael) juga diganti. Ini hanya untuk rekaman halaman Altora ERP; aplikasinya sendiri belum diganti
  namanya.

Raphael di backend demo: `RAPHAEL_ENABLED=true`, `RAPHAEL_API_KEY` diisi placeholder, `RAPHAEL_BASE_URL` ke host
`.invalid`. Tujuannya hanya agar panel Raphael tampil; tidak ada panggilan ke model AI (lihat bagian 4).

Berhenti dan bersih-bersih:

```bash
node demo-servers.mjs stop      # hanya PID yang dicatat di <DEMO_WORK_DIR>/pids.json (grup proses tsx/vite)
node demo-servers.mjs clean     # hapus seluruh folder kerja, termasuk .env salinan dan sesi login
```

Database demo dibiarkan untuk rekaman ulang.

## 3. Merekam

```bash
node record.mjs session         # login sekali (akun admin bawaan dari seed proyek, dibaca di dalam proses), simpan sesi
node record.mjs seed-demo       # gudang + kontrak per site, 14 Sales Order, persetujuan dokumen aktif (lewat API demo)
node record.mjs clip all        # tabs, draft, raphael, search, guide -> assets/video/erp-hl-*.mp4 + poster webp
node record.mjs stills all      # hero erp-overview.webp + 6 potongan erp-tidy-*.webp
node record.mjs encode all      # (opsional) susun ulang MP4 + poster dari bingkai yang sudah direkam
```

- Playwright dari `sinergi-supply/frontend/node_modules`. Chromium yang diharapkan Playwright 1.63 belum terpasang,
  jadi skrip memakai `chromium-*` lain yang sudah ada di `~/Library/Caches/ms-playwright` (tanpa unduh); bisa diganti
  dengan `CHROMIUM_PATH`.
- `session` juga menyimpan favorit sidebar admin demo (Dashboard, Quotation, Sales Order, Invoice, Customer, Produk,
  Purchase Order, Stok, PPN / e-Faktur, Laba Rugi) lewat `PUT /me/preferences` di database demo.
- `seed-demo` memakai service asli backend: Sales Order wajib punya kontrak aktif, kontrak wajib punya gudang site.
  Seed dummy tidak membuat Sales Order, jadi tab Sales Order akan kosong tanpa langkah ini. `seed-demo` juga
  menyalakan persetujuan dokumen. Pengganti approver (substitute) **tidak** diisi: fitur itu belum live di aplikasi
  produksi. Gambar `approval` menyembunyikan kolom "Pengganti" (header + sel) lewat JS yang disuntikkan Playwright saat
  merekam (`display:none`, kolom lain rapat tanpa celah); kode aplikasi salinan tidak diubah.
- Bingkai mentah + `timeline.json` (durasi tiap bingkai, tanda poster) ada di `<DEMO_WORK_DIR>/rec/<klip>/`; ikut
  terhapus oleh `demo-servers.mjs clean`.
- Klip direkam dengan **jam virtual (stop-motion)**: setiap bingkai adalah tangkapan layar eksplisit
  (`Page.captureScreenshot`, JPEG q92, 1280x800) yang diberi durasi tetap. Gerak kursor 20 langkah per detik,
  ketikan satu bingkai per huruf, cincin klik digambar per bingkai. Menunggu data/reload tidak ditangkap, jadi
  otomatis terpotong. Cara ini dipilih karena screencast waktu-nyata hanya mendapat sedikit bingkai saat mesin sangat
  sibuk (load average 20-60), sehingga gerakan patah-patah. ffmpeg menyusun MP4 H.264 30 fps tanpa audio dari daftar
  bingkai + durasi (`-movflags +faststart`, CRF mulai 20, dinaikkan sampai <= 1 048 576 byte), panjang 5-7,9 detik
  (bila lebih, dipercepat seragam maksimal 1,35x). Kursor dan chip tombol (Alt R, ⌘ K, F5) adalah overlay di
  halaman, karena tangkapan layar tidak menampilkan kursor.
- Respons Raphael ditahan oleh "gerbang" di sadapan sampai perekam selesai menangkap keadaan menunggu balasan.
- Klip `guide`: halaman Customer dibuka lalu ditutup sekali sebelum merekam. Tanpa pemanasan ini, saat mesin tidak
  sibuk, tombol "Tambah di Master Customer" membuka tab Customer tetapi form Tambah Customer kadang tidak muncul
  (intent `?new=1&name=` hilang; dugaan: render pertama halaman tertunda sehingga `useWorkspaceIntent` mengonsumsi
  intent dua kali).
- Dashboard di hero dan klip `tabs` memakai periode **Tahun** berjalan: bulan berjalan data demo baru setengah
  sehingga angkanya tidak representatif (laba negatif).
- Poster = bingkai 0,5 detik setelah hasil aksi muncul (tanda `poster`), webp q80 1280x800 (`cwebp`).
- Hero: viewport 1420x775 pada DPR 1,4 = 1988x1085, webp q80 (sama dengan `teams-overview.webp`).
- Bento: area 800x500 CSS pada DPR 1,2 = 960x600, webp q80, sidebar diciutkan. `print` adalah halaman 1 PDF invoice
  asli dari `GET /print/invoice/:id` yang dirender `pdftoppm` lalu ditata di kanvas abu-abu. `import` adalah pratinjau
  dry-run file CSV contoh (tidak ada yang disimpan).

## 4. Raphael di klip: respons disadap

Backend lokal tidak punya kunci model AI, jadi `record.mjs` memasang `page.route` untuk tiga panggilan saja:

| Panggilan | Respons sadapan |
|---|---|
| `POST /api/v1/raphael/chat` | `{ status:'success', data: { reply, plan, conversationId, messageId } }` |
| `POST /api/v1/raphael/plans/:id/apply` | `{ status:'success', data: { message, links } }` |
| `GET /api/v1/raphael/history` (hanya sesudah Apply) | `{ status:'success', data: { conversationId, messages } }` |

Bentuknya mengikuti `ChatResponse`, `ActionResult`, `HistoryResponse`, dan `Plan` di
`frontend/src/components/layout/RaphaelChat.tsx`, serta backend `raphael-chat.ts` (`handleChat`, `draftSummary`),
`raphael-plans.ts` (`publicPlan`: `id, version, title, items, expiresAt` ISO, berlaku 30 menit), dan
`raphael-tools.ts` (`products.create`). Isinya meniru perilaku nyata untuk permintaan
"Tambah produk Kunci Torsi 1/2 inci (Demo), satuan unit":

- judul draf `Buat produk <nama>`; item `Nama`, `Tipe` (Item), `Satuan` (`UNIT · Unit`, ada di Master Satuan demo),
  lalu `Kode produk` = "Dibuat otomatis oleh ERP saat disimpan";
- balasan "Periksa perubahan pada draf di bawah. ..." + catatan harga beli/DPP belum diisi (admin berhak lihat harga);
- hasil Apply `Produk PRD-001 · <nama> tersimpan.` + tautan "Buka produk" (format kode otomatis `PRD-xxx`);
- riwayat sesudah Apply: pesan user, pesan draf (isi `reply` + `draftSummary`, kartu berstatus `applied`), pesan hasil.

Percakapan (`POST /raphael/conversations`), `/raphael/tools`, `/raphael/context`, dan `/raphael/history` sebelum
Apply tetap dijawab backend demo. Produk dari klip **tidak** benar-benar dibuat.
