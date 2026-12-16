"""Render isi khas kota SEO Tahap 2c (16 Des 2026) ke 72 halaman uang kota: 15 kota x software house, pembuatan aplikasi,
pembuatan website, dan SEO, ditambah kit Starlink (9 kota Kaltim) dan CCTV perusahaan (Bontang, Kutai Kartanegara, IKN).
Isinya ada di kota_data_kaltim_a.py, kota_data_kaltim_b.py, dan kota_data_luar.py (sumber fakta: SUMBER, klaim Altora: CATATAN_KLAIM).
Dipakai build_local.py (software house), build_area.py (aplikasi, website, SEO), dan build_kaltim_hw.py (Starlink, CCTV).

Aturan render (sama untuk semua jenis halaman):
- lead menggantikan lead hero bawaan; H1, title, dan meta description tetap (kata kunci utama tetap di H1).
- bagian = section baru ber-h2, disisipkan tepat sesudah section kebutuhan lokal bawaan ("Kebutuhan yang ..." / "Siapa yang memakai
  Starlink ..." / "Kebutuhan CCTV ..."), jadi selalu sebelum blok bukti proyek. Teksnya HTML dengan tautan internal <a href="/...">
  saja; isi lain diperiksa (fail-closed) supaya tidak ada tag atau karakter & mentah.
- FAQ = FAQ khas kota, lalu paling banyak satu FAQ templat lama yang memuat kebijakan harga/penawaran atau kontrak (TEMPLATE_FAQ,
  pertanyaannya memuat nama kota supaya tidak ada pertanyaan yang sama persis di dua halaman). FAQPage JSON-LD = FAQ yang tampil.
- Halaman lain tidak berubah: tanpa data 2c, generator menghasilkan HTML yang sama byte demi byte."""
import html
import re

from kota_data_kaltim_a import KOTA as _KALTIM_A
from kota_data_kaltim_b import KOTA as _KALTIM_B
from kota_data_luar import KOTA as _LUAR
from kota_utama_data import UPDATED

KOTA = {**_KALTIM_A, **_KALTIM_B, **_LUAR}
assert len(KOTA) == len(_KALTIM_A) + len(_KALTIM_B) + len(_LUAR), 'kota ganda di file data Tahap 2c'
UPDATED_2C = UPDATED   # ('2026-12-16', '16 Desember 2026'): dateModified, teks "Diperbarui", dan lastmod sitemap

e = lambda t: html.escape(str(t), quote=True)
_A = re.compile(r'<a href="(/[^"<>&\s]*)">([^<>]*)</a>')


def get(jenis, kota):
    """Isi Tahap 2c untuk (jenis halaman, kota), atau None (halaman tetap memakai templat lama)."""
    return KOTA.get(kota, {}).get('halaman', {}).get(jenis)


def _plain(t, where):
    if re.search(r'[<>&]', t):
        raise ValueError(f'Tahap 2c: {where} harus teks biasa tanpa tag atau "&": {t[:80]}')
    return t


def isi_html(t, where=''):
    """Teks bagian: tautan internal <a href="/..."> dipertahankan, sisanya harus teks biasa (fail-closed)."""
    _plain(_A.sub(lambda m: m.group(2), t), where)
    return t


def lead(k, where=''):
    return _plain(k['lead'], where + ' lead')


def faq(k, where=''):
    for q, a in k['faq']:
        _plain(q, where + ' faq'); _plain(a, where + ' faq')
    return list(k['faq'])


def bagian_html(k, where=''):
    """Section ber-h2 untuk setiap bagian; tiap section diakhiri baris baru (disisipkan di antara section bawaan)."""
    return ''.join(f'<section class="svd-sec lc-kota"><div class="ct-wrap"><div class="pd-block-head"><h2>{e(_plain(j, where))}</h2></div>'
                   f'<p>{isi_html(x, where)}</p></div></section>\n' for j, x in k['bagian'])


# FAQ templat lama yang dipertahankan per jenis halaman (kebijakan harga/penawaran atau kontrak). {C} = nama kota.
# software house: hanya templat daerah Kaltim (region_entry) yang punya FAQ penawaran/kontrak; templat kota di luar Kaltim dan
# Bekasi tidak punya, jadi tanpa tambahan. Website dan SEO: templatnya tidak memuat kebijakan harga/kontrak, jadi tanpa tambahan.
TEMPLATE_FAQ = {
    'software-house': ('Apakah Altora bisa melayani instansi di {C}?',
                       'Bisa. Kami menyiapkan penawaran, kontrak, invoice, dan berita acara serah terima sesuai kebutuhan administrasi instansi. '
                       'Untuk skema pengadaan tertentu, kami bahas dulu persyaratannya bersama tim Anda.'),
    'aplikasi': ('Siapa pemilik source code dan data aplikasi yang dibuat untuk klien di {C}?',
                 'Kepemilikan dibahas dan ditulis di kontrak sejak awal.'),
    'website': None,
    'seo': None,
    # Starlink: FAQ harga templat tidak dipertahankan karena dengan FAQ itu kemiripan rata-rata halaman Starlink antarkota 0,359
    # (target < 0,35). Kebijakan harganya tetap tampil di ringkasan fakta halaman (baris "Harga": penawaran tertulis).
    'starlink': None,
    'cctv': ('Berapa biaya pemasangan CCTV di {C}?',
             'Bergantung jumlah titik, jarak kabel, dan perangkat pendukung. Kami tentukan setelah survei, lalu kirim penawaran tertulis lewat chat.'),
}


def template_faq(jenis, name):
    t = TEMPLATE_FAQ.get(jenis)
    return [(t[0].replace('{C}', name), t[1])] if t else []


FAQ_HEAD = {'software-house': 'Pertanyaan seputar software house {C}', 'aplikasi': 'Pertanyaan seputar pembuatan aplikasi di {C}',
            'website': 'Pertanyaan seputar pembuatan website di {C}', 'seo': 'Pertanyaan seputar jasa SEO di {C}',
            'starlink': 'Pertanyaan seputar Starlink di {C}', 'cctv': 'Pertanyaan seputar CCTV di {C}'}


def faq_head(jenis, name):
    return FAQ_HEAD[jenis].replace('{C}', name)
