# Rancangan: Altora ERP di altora.id (15 Des 2026)

Status: menunggu persetujuan user. Folder `design/` dan file `*.md` tidak ikut ter-deploy (`scripts/build_pages.sh`).

## Tujuan dan alasan
Abixell One, ERP buatan PT. Insting Tekno Sinergi yang selama ini hanya ada di proposal komersial, ganti nama jadi **Altora ERP** dan tampil di altora.id. Tujuannya agar calon klien melihat sistem operasional lengkap dari Altora (penjualan sampai pajak), bukan cuma aplikasi-aplikasi kecil.

## Sasaran
- Halaman produk `/aplikasi/erp` dengan susunan yang sama seperti aplikasi lain.
- Altora ERP masuk ke halaman Aplikasi, bagian aplikasi di beranda (kartu pertama), serta menu dan footer.
- Halaman SEO `/aplikasi-erp`, mengikuti pola halaman "Aplikasi HRIS" untuk Teams.
- Bagian **Paket** (Starter, Business, Enterprise) berupa perbandingan modul **tanpa harga**, ditutup tombol "Minta penawaran" (keputusan user 15 Des).

## Bukan sasaran
- Altora Teams tetap aplikasi terpisah dengan halamannya sendiri (keputusan user 15 Des). Teams tidak dilebur ke ERP.
- Mengganti nama "Abixell One" di proposal/PDF dan di dalam aplikasi ERP sendiri. Itu pekerjaan terpisah.
- Demo publik ("Coba demo" seperti Store) atau subdomain produk sendiri.
- Deploy. Deploy butuh izin user tersendiri.

## Anti-sasaran (gagal walau teknisnya jalan)
- Ada angka harga di halaman.
- Ada data klien nyata di tangkapan layar (nama Adrina atau client lain, nilai transaksi asli).
- Teks khusus satu industri (katering, mandays, porsi). Altora ERP dipasarkan untuk semua industri.
- Halaman yang tampilannya beda sendiri dari aplikasi lain.

## Pendekatan
| Opsi | Isi | Trade-off |
|---|---|---|
| **A. Entri baru di daftar aplikasi `scripts/build_aplikasi.py` (dipilih)** | Satu entri `erp` di `APPS`; halaman detail, kartu hub, kartu beranda, menu/footer ikut terbentuk dari generator yang sama | Konsisten dan murah dirawat. Template perlu satu bagian opsional baru: Paket |
| B. Halaman HTML tulis tangan | Halaman ERP dibuat terpisah | Lepas dari template, tidak otomatis masuk beranda/menu, lama-lama tidak seragam |
| C. Subdomain produk (erp.altora.id) | Seperti store.altora.id | Belum ada demo publik untuk dituju. Terlalu besar untuk sekarang |

## Isi halaman `/aplikasi/erp`
- **Hero:** "Altora ERP: penjualan, pembelian, gudang, keuangan, dan pajak dalam satu sistem." Lead: dokumen mengalir dari penawaran sampai jurnal tanpa input ulang, bisa disesuaikan untuk industri apa pun, dibuat sendiri oleh Altora.
- **Yang bisa dikerjakan** (modul): Penjualan & kontrak (quotation, SO, invoice, DO); Pembelian (RFQ, PO, penerimaan ke stok); Gudang (multi-gudang, kartu stok, opname); Keuangan & akuntansi (jurnal otomatis, AR/AP, kas & bank, aset tetap, laporan); Pajak Indonesia (PPN + ekspor Coretax, PPh 21/23/25/Final, SPT Masa); SDM & payroll; Operasional lapangan (work order, project/site, survey & komplain); Asisten AI Raphael (add-on).
- **Tampilan aplikasi:** 3–4 tangkapan layar ber-caption "data contoh".
- **Alur terintegrasi:** penawaran → sales order → invoice → jurnal → laporan.
- **Paket** (tanpa harga), diringkas dari proposal bagian 4:
  - Starter: penjualan, pembelian, gudang, operasional & analitik dasar.
  - Business: Starter + keuangan, akuntansi, dan perpajakan penuh.
  - Enterprise: semua modul, termasuk SDM & payroll, operasional lengkap, dan analitik menyeluruh.
  - Raphael: add-on untuk semua paket.
- **Tautan ke Teams:** "Butuh KPI, cuti, dan kinerja tim? Lihat Altora Teams."
- **FAQ:** cocok untuk industri apa saja; bisa di server sendiri atau cloud; berapa lama sampai go-live (4 tahap: persiapan, data, UAT, BAST); bisa mulai dari paket kecil lalu naik.
- **CTA:** "Minta demo" lewat WhatsApp (sama dengan aplikasi lain) + "Minta penawaran".

## Batasan
- Generator yang ada: `build_aplikasi.py` (halaman, hub, kartu beranda), `build_app_seo.py` (halaman SEO), `build_llms.py` dan skrip lain yang mendaftarkan nama aplikasi. Jalankan hanya skrip yang dibutuhkan, karena `build_all.sh` menulis ulang banyak halaman.
- Tampilan mengikuti skill `altora-design` dan `altora-uiux`.
- Gambar disimpan sebagai `.webp` di `/assets/img/apps/` dengan nama `erp-*`.
- Tangkapan layar diambil dari instance ERP lokal (proyek sinergi-supply) dengan data contoh fiktif. Jika database lokal berisi data klien nyata, pakai data contoh terpisah atau samarkan dulu.

## Diserahkan ke pembuat
Kata-kata akhir, pilihan layar yang difoto, susunan tabel paket di mobile, kata kunci SEO, dan urutan FAQ.

## Keputusan saya (bisa dikoreksi user)
- Kartu Altora ERP diletakkan paling depan di beranda dan halaman Aplikasi.
- CTA memakai WhatsApp seperti aplikasi lain, bukan form baru.
- Tangkapan layar diambil dari instance lokal dengan data contoh.
