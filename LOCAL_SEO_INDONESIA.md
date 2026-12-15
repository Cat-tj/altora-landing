# Arsitektur SEO lokal dan nasional Altora

Dokumen internal (tidak ikut terbit: `*.md` dikecualikan `scripts/build_pages.sh`). Sumber kebenaran kebijakan indeks
adalah kode, bukan dokumen ini: `scripts/regions_nasional.py` (`is_indexed`, `KALIMANTAN`, `OFFICE_CITIES`).

## Kebijakan indeks halaman kota (berlaku sekarang)
- **Diindeks** (`index,follow`, masuk `sitemap.xml`):
  - Kalimantan Timur: Samarinda dan Balikpapan (kantor), plus semua daerah di `scripts/regions.py`
    (Bontang, Kutai Kartanegara, Kutai Timur, Kutai Barat, Mahakam Ulu, Berau, Paser, Penajam Paser Utara, IKN).
  - Kota Kalimantan lain (`KALIMANTAN`): Banjarmasin, Palangka Raya, Barito Utara, Pontianak, Tarakan.
  - Kota di luar Kalimantan yang punya kantor cabang Altora (`OFFICE_CITIES`): Bekasi.
- **Tidak diindeks** (`noindex,follow`, dikeluarkan dari `sitemap.xml`): kota nasional lain di `NASIONAL`
  (mis. Jakarta, Bandung, Surabaya, Makassar, Medan). Halamannya tetap hidup untuk pengunjung dan tautannya tetap diikuti.
  Alasannya: belum ada fakta lokal (kantor, tim, proyek), jadi halaman itu berisiko dibaca sebagai doorway page.

## Keputusan pemilik (15 Desember 2026)
- Semua halaman kota di Pulau Kalimantan **tetap diindeks**. Tidak ada pemangkasan halaman Kalimantan.
- Target jangka panjang: **semua kota besar punya halaman**. Indeks halaman kota nasional dibuka satu per satu,
  **setelah** halaman itu punya konten lokal yang unik (bukan sekadar nama kota yang diganti). Cara membuka: tambahkan kunci
  kota ke `KALIMANTAN`/`OFFICE_CITIES` atau ubah `is_indexed`, lalu bangun ulang halaman terkait dan sitemap.
- Jangan mengubah status indeks halaman kota mana pun tanpa keputusan pemilik.

## Keluarga halaman kota dan generatornya
| Pola URL | Generator | Cakupan |
| --- | --- | --- |
| `/software-house-<kota>` | `scripts/build_local.py` | Kaltim, Kalimantan, Bekasi (diindeks) + kota nasional (noindex); hub `/software-house-kalimantan-timur` |
| `/jasa-pembuatan-aplikasi-<kota>`, `/jasa-pembuatan-website-<kota>`, `/jasa-seo-<kota>` | `scripts/build_area.py` | sama dengan di atas |
| `/jual-starlink-<kota>` | `scripts/build_kaltim_hw.py` | khusus Kalimantan Timur; kota lain dialihkan 301 ke `/pengadaan` |
| `/jasa-pasang-cctv-<kota>` | `scripts/build_area.py` (Samarinda), `scripts/build_kaltim_hw.py` (Bontang, Kutai Kartanegara, IKN) | kota lain dialihkan 301 ke `/services/cctv` |
| `/jual-cctv-samarinda`, `/jual-smartlock-samarinda`, `/cctv-tenaga-surya-samarinda` | `scripts/build_produk_kota.py` | khusus Samarinda; kota lain dialihkan 301 (`scripts/hw_redirects.py`) |
| `/it-support-samarinda` | `scripts/build_area.py` | khusus Samarinda; kota lain dialihkan 301 ke `/services/it-support` |
| `/area-layanan` | `scripts/build_area.py` | hub semua kota |

Halaman yang butuh teknisi di lokasi (CCTV, Starlink, IT support, perangkat) hanya dibuat untuk kota yang dijangkau tim
Altora. Kota nasional hanya mendapat layanan yang bisa dikerjakan jarak jauh (software house, aplikasi, website, SEO).

## Jalur intent nasional (URL saat ini)
URL lama `/indonesia`, `/software-house-indonesia`, `/jasa-pembuatan-software-indonesia`, `/jasa-pembuatan-aplikasi-indonesia`,
dan `/jasa-pembuatan-website-indonesia` sudah dialihkan 301 (lihat `_redirects`). Tujuannya sekarang:
- Software custom dan aplikasi web/mobile: `/services/software-custom`
- Website dan SEO: `/services/website-seo`, `/services/seo`
- Semua kota dan wilayah layanan: `/area-layanan`
- Layanan lengkap: `/services`; bukti proyek: `/portofolio`

## Aturan setiap halaman
Tugas pengguna yang jelas dan berbeda per halaman, tautan ke bukti (portofolio) dan halaman layanan yang relevan, jalur
konsultasi, metadata/canonical yang akurat, dan teks yang tidak diduplikasi antarhalaman. Klaim proyek atau klien di suatu
kota hanya boleh ditulis bila memang ada.
