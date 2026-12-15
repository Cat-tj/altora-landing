# View tracker altora.id — rancangan singkat

Tanggal: 15 Des 2026. Status: menunggu persetujuan user.

## Maksud
User ingin melihat berapa orang yang mengunjungi altora.id, halaman apa yang dibuka, dan dari mana mereka datang. Datanya dibaca langsung di halaman admin altora.id (`/admin/statistik`), tanpa membuka dashboard Cloudflare.

## Tujuan
- Halaman `/admin/statistik` di balik login admin yang sudah ada (Cloudflare Access `/admin*`, dicek ulang di API seperti `functions/api/admin/meet.js`).
- Isi halaman:
  - Kunjungan dan pengunjung unik untuk hari ini, 7 hari, dan 30 hari, dengan pilihan periode.
  - Grafik harian.
  - Halaman terpopuler.
  - Sumber kunjungan (Google, langsung, WhatsApp, media sosial, situs lain).
  - Negara dan kota (dari Cloudflare).
  - Perangkat (HP atau desktop).
- Ringan: satu permintaan kecil per kunjungan halaman, dikirim setelah halaman selesai dimuat, sehingga tidak memperlambat situs.

## Bukan tujuan
- Tidak melacak orang per orang: tanpa cookie, tanpa menyimpan IP, tanpa profil pengunjung. Karena itu tidak perlu banner persetujuan cookie.
- Tidak menggantikan Google Search Console. Data kata kunci pencarian tetap ada di sana.
- Tidak real-time sampai hitungan detik. Data diperbarui saat halaman admin dibuka.

## Pendekatan (yang dipertimbangkan)
1. **D1 sendiri + beacon kecil (dipilih).**
   - Cara kerja: skrip kecil di setiap halaman mengirim `navigator.sendBeacon` ke `/api/vt`. Pages Function menyimpan satu baris per kunjungan di database D1 baru (`altora-stats`, binding `STATS_DB`). Halaman admin membaca ringkasannya lewat `/api/admin/stats`.
   - Kelebihan: data milik sendiri dan tampilan bebas diatur. Biaya Rp0 di kuota gratis, yaitu 100 ribu tulis per hari, jauh di atas trafik sekarang.
   - Kekurangan: perlu menyaring bot sendiri.
2. **Cloudflare Web Analytics lewat GraphQL API.**
   - Kelebihan: tanpa skrip baru.
   - Kekurangan: datanya disampling. Perlu token API yang disimpan sebagai secret. Data rujukan dan perangkat terbatas, dan tampilannya terikat format Cloudflare.
3. **Workers Analytics Engine.**
   - Kelebihan: skalanya besar.
   - Kekurangan: dibaca lewat SQL API dengan token, sehingga lebih rumit tanpa manfaat nyata di trafik altora.id.

Middleware server, yaitu menghitung setiap permintaan HTML di `_middleware.js`, ditolak. Cara itu membuat semua permintaan statis lewat Function (lebih lambat, makan kuota) dan ikut menghitung bot.

## Rancangan
- **Pengumpulan** (`/assets/js/vt.js`, dimuat `defer` lewat `partials/footer.html` sehingga `apply_shell.py` memasangnya di semua halaman publik):
  - Data yang dikirim: path tanpa query string, host perujuk (bukan URL lengkap), dan parameter `utm_source` bila ada.
  - Halaman `/admin*` tidak dikirim. `navigator.webdriver` dilewati.
  - Tidak ada cookie atau localStorage.
- **Endpoint `/api/vt`** (POST):
  - Menolak permintaan yang `Origin`-nya bukan altora.id, www.altora.id, atau localhost.
  - Membuang User-Agent bot (pola umum: bot, crawl, spider, headless, preview, dan sejenisnya).
  - Membatasi panjang path, lalu menyimpan: waktu (WITA), path, host perujuk, kategori sumber, negara/kota dari `request.cf`, dan jenis perangkat.
  - Pengunjung unik dihitung dengan hash harian `sha256(garam_harian + IP + UA)`. IP tidak pernah disimpan, garam berganti setiap hari, dan hash dibuang setelah 2 hari, mengikuti cara Plausible.
- **Database D1** `altora-stats`:
  - Tabel `hits` (satu baris per kunjungan) dan `salts` (garam harian).
  - Retensi `hits` 400 hari. Pembersihan dijalankan saat halaman admin dibuka, karena Pages tidak punya cron.
- **Admin**:
  - Halaman `admin/statistik.html` memakai gaya yang sama dengan `admin/meeting.html`.
  - API `functions/api/admin/stats.js` memeriksa `accessUser` dan hanya mengembalikan angka agregat.
- **Pasang di produksi** (saat deploy, dengan izin user):
  - Membuat database D1 `altora-stats`.
  - Menambah binding `STATS_DB` di pengaturan proyek Pages `altora-landing`, berdampingan dengan `MEET_DB`.
  - Menjalankan migrasi tabel.

## Batasan
- Pengunjung yang memblokir JavaScript atau memakai pemblokir iklan tidak terhitung.
- Angka unik adalah perkiraan per hari. Orang yang sama di hari berbeda dihitung dua kali.
- Endpoint publik bisa dibanjiri kiriman palsu. Penyaringan Origin, UA, dan dedupe (satu hash dan satu path per 30 menit) mengurangi dampaknya. Bila perlu, aturan rate limit Cloudflare bisa ditambah nanti.

## Diserahkan ke pembangun
Susunan tampilan halaman statistik mengikuti skill `altora-design` dan `altora-uiux`, sedangkan grafiknya mengikuti skill `dataviz`. Pembangun juga menentukan pengelompokan sumber kunjungan dan pola bot persisnya.
