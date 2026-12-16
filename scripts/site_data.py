"""Satu sumber data perusahaan (NAP, kantor, angka) untuk semua generator.
Ubah di sini lalu jalankan ulang build_*.py + apply_shell.py + apply_seo.py."""

SITE = 'https://altora.id'
PHONE = '+6285190911170'
PHONE_DISPLAY = '+62 851-9091-1170'
EMAIL = 'hello@altora.id'

OFFICES = [
    # Kantor pusat pindah ke Balikpapan (dikonfirmasi pemilik 2026-12-08): kantor yang sama dengan cabang Balikpapan Utara
    # sebelumnya. key tetap 'balikpapan-utara' supaya @id schema & tautan halaman kota tidak berubah.
    dict(key='balikpapan-utara', label='Kantor pusat Balikpapan', city='Balikpapan', street='Jl. Soekarno Hatta, Muara Rapak',
         district='Balikpapan Utara', region='Kalimantan Timur', postal='76125', hq=True),
    # Samarinda (kantor pusat 2019–2026) kini kantor cabang.
    dict(key='samarinda', label='Cabang Samarinda', city='Samarinda', street='Jl. Dayak ASB, Bukuan',
         district='Kec. Palaran', region='Kalimantan Timur', postal='', hq=False, geo=(-0.5810649, 117.2105898)),
    # Cabang Bekasi (dikonfirmasi pemilik 2026-11-20). Atas permintaan pemilik alamat sengaja ditampilkan samar
    # (tingkat kelurahan, tanpa nama jalan, RT/RW, atau titik pin). Layanan: software, website, SEO untuk seluruh Jabodetabek.
    # Kantor ini TIDAK menerima kunjungan tamu (keputusan pemilik 16 Des 2026): pertemuan tatap muka diatur di lokasi klien lewat
    # WhatsApp, jadi tanpa tautan "Buka di Google Maps" di blok kantor dan tanpa hasMap di schema (terima_tamu=False).
    dict(key='bekasi', label='Cabang Bekasi', city='Bekasi', street='Kaliabang Tengah',
         district='Kec. Bekasi Utara', region='Jawa Barat', postal='17125', hq=False, terima_tamu=False),
]

# Titik kantor pusat Balikpapan: pin Google Business Profile "Altora" dari pemilik (2026-12-08).
OFFICE_HQ_GEO = (-1.2289564, 116.8398595)
# Profil Google Business "Altora" (kantor pusat Balikpapan); bentuk ?cid= dari ID tempat 0x6738e409a85b1831.
GBP_HQ = 'https://maps.google.com/?cid=7437945514732754993'
# Titik cabang Samarinda (Jl. Dayak ASB, Bukuan, Kec. Palaran): titik tengah Kelurahan Bukuan dari OpenStreetMap.
OFFICE_SAMARINDA_GEO = (-0.5810649, 117.2105898)

# Angka perusahaan, sama dengan situs saudara (dikonfirmasi pemilik, 2026-11-18). Dipakai build_trust.py.
FACTS = dict(partners='6', since='2019', years='6+', projects='50+', team='13')

# Profil resmi Altora di luar situs (schema.org sameAs). Ini yang membuat Google & mesin AI yakin "Altora Indonesia"
# di altora.id adalah entitas yang sama dengan profil-profil ini, bukan Altora/Alterra lain (ada "Altora" di Australia).
# SENGAJA MASIH KOSONG: isi HANYA URL milik Altora yang sudah aktif, jangan menebak. Urutan yang disarankan:
#   1. Google Business Profile kantor pusat Balikpapan (sudah: GBP_HQ)
#   2. Google Business Profile cabang Samarinda (bila sudah diverifikasi)
#   3. LinkedIn Company Page  (https://www.linkedin.com/company/...)
#   4. Instagram resmi        (https://www.instagram.com/...)
#   5. Clutch atau direktori bisnis lain yang memuat NAP yang sama (hanya bila Altora memang sudah terdaftar di sana)
# Setelah diisi: sh scripts/build_all.sh (sameAs ikut ke semua simpul Organization + llms.txt).
SAME_AS = [GBP_HQ, 'https://www.linkedin.com/company/altora-id/']  # LinkedIn Company Page dikonfirmasi pemilik 2026-12-09

ORG_ID = SITE + '/#organization'
LOGO = SITE + '/assets/img/altora-logo-600.png'

# Pendiri. Simpul Person ber-@id tetap supaya Google menautkan Altora, pendirinya, dan liputan media.
PERSON_ID = SITE + '/#richard-chandra-tjiang'
PERSON_NAME = 'Richard Chandra Tjiang'
# Profil pribadi pendiri (dikonfirmasi pemilik 2026-12-09). Jangan menebak, dan jangan isi URL berita di sini.
PERSON_SAME_AS = [
    'https://www.linkedin.com/in/icattj/',
]
# Liputan media yang menyebut Altora / pendirinya (semua 30 November 2026). Hanya media yang benar-benar menyebut namanya.
PRESS_DATE = '2026-11-30'
PRESS = [
    dict(outlet='Warta Ekonomi',
         title='Akses Terukur dan Data Terlindungi: IDE.IND Samarinda Bahas Cara Aman Bekerja dengan Agen AI',
         url='https://wartaekonomi.co.id/read651394/akses-terukur-dan-data-terlindungi-ideind-samarinda-bahas-cara-aman-bekerja-dengan-agen-ai'),
    dict(outlet='SINDOnews Ekbis',
         title='Kemenekraf Gelar IDE.IND, Bahas Cara Aman Bekerja dengan Agen AI',
         url='https://ekbis.sindonews.com/read/1778039/34/kemenekraf-gelar-ideind-bahas-cara-aman-bekerja-dengan-agen-ai-1796033501'),
    dict(outlet='TIMES Indonesia',
         title='IDE.IND Samarinda Bahas Pemanfaatan Agen AI yang Aman untuk Dunia Kerja',
         url='https://timesindonesia.co.id/peristiwa-daerah/620198/ideind-samarinda-bahas-pemanfaatan-agen-ai-yang-aman-untuk-dunia-kerja'),
    dict(outlet='MNC Trijaya',
         title='Akses Terukur dan Data Terlindungi: Ide.ind Samarinda Bahas Cara Aman Bekerja Dengan Agen AI',
         url='https://www.mnctrijaya.com/news/detail/78873/akses-terukur-dan-data-terlindungi-ideind-samarinda-bahas-cara-aman'),
]
PRESS_BLOG = SITE + '/blog/ide-ind-samarinda-agentic-employee'

def hq():
    return next(o for o in OFFICES if o['hq'])


def one_line(o):
    parts = [o['street'], o['district'] if o['district'] != o['city'] else '', o['city'] if o['city'] not in o['district'] else '']
    return ', '.join(p for p in parts if p)


def label_lc(o):
    """Label kantor untuk di tengah kalimat: 'kantor pusat Balikpapan', 'cabang Samarinda' (nama kota tetap kapital)."""
    return o['label'].replace('Kantor pusat', 'kantor pusat').replace('Cabang', 'cabang')


def with_city(o):
    """Alamat satu baris yang pasti memuat nama kota tepat sekali (one_line + kota bila belum ada)."""
    a = one_line(o)
    return a if o['city'] in a else f"{a}, {o['city']}"


def postal_address(o):
    a = {'@type': 'PostalAddress', 'streetAddress': o['street'], 'addressLocality': o['city'],
         'addressRegion': o['region'], 'addressCountry': 'ID'}
    if o['postal']:
        a['postalCode'] = o['postal']
    return a


def maps_link(o):
    from urllib.parse import quote
    if o.get('hq'):
        return GBP_HQ
    if o.get('geo'):
        return 'https://www.google.com/maps?q={},{}'.format(*o['geo'])
    return 'https://www.google.com/maps/search/?api=1&query=' + quote(f"Altora Indonesia {one_line(o)}, {o['region']}")


def maps_embed():
    """URL iframe Google Maps (tanpa API key) dengan pin kantor pusat Balikpapan."""
    return 'https://www.google.com/maps?q={},{}&z=16&output=embed'.format(*OFFICE_HQ_GEO)


def maps_directions():
    return 'https://www.google.com/maps/dir/?api=1&destination={},{}'.format(*OFFICE_HQ_GEO)


NAME = 'Altora Indonesia'
ALT_NAMES = ['Altora', 'Altora Indonesia']
FOUNDING_DATE = '2019'
EMPLOYEES = 13
DESCRIPTION = ('Altora Indonesia adalah software house asal Kalimantan Timur yang berdiri sejak 2019 dan kini berkantor pusat di Balikpapan, '
               'dengan cabang di Samarinda. Altora membuat software custom, aplikasi web dan mobile, website, SEO, AI, dan IoT, '
               'serta menyediakan pengadaan dan pemasangan perangkat untuk perusahaan dan instansi di Kalimantan Timur. '
               'Cabang Bekasi, Jawa Barat, melayani software, website, dan SEO untuk klien di Bekasi dan Jabodetabek.')
KNOWS_ABOUT = ['Software custom', 'Pembuatan aplikasi web', 'Pembuatan aplikasi mobile', 'Pembuatan website', 'Search engine optimization',
               'Artificial intelligence', 'Computer vision', 'Internet of Things', 'Fleet management', 'HRIS',
               'Pengadaan perangkat IT', 'CCTV', 'Jaringan komputer', 'Sistem informasi pemerintahan']
AREA_SERVED = [{'@type': 'City', 'name': 'Balikpapan'}, {'@type': 'City', 'name': 'Samarinda'},
               {'@type': 'AdministrativeArea', 'name': 'Kalimantan Timur'}, {'@type': 'City', 'name': 'Bekasi'},
               {'@type': 'Country', 'name': 'Indonesia'}]
# halaman kota tiap kantor (dipakai sebagai url simpul kantor)
OFFICE_PAGE = {'samarinda': '/software-house-samarinda', 'balikpapan-utara': '/software-house-balikpapan', 'bekasi': '/software-house-bekasi'}


def office_id(o):
    return f"{SITE}/#kantor-{o['key']}"


def org():
    """Simpul Organization ringkas yang sama di setiap halaman. @id-nya sama dengan beranda, jadi Google menggabungkannya
    jadi satu entitas. Semua nilainya identik dengan org_full() (subset), jadi tidak ada data yang saling bertentangan."""
    n = {'@type': 'Organization', '@id': ORG_ID, 'name': NAME, 'legalName': NAME, 'alternateName': list(ALT_NAMES),
         'url': SITE + '/', 'logo': {'@type': 'ImageObject', 'url': LOGO, 'width': 600, 'height': 600},
         'email': EMAIL, 'telephone': PHONE}
    if SAME_AS:
        n['sameAs'] = list(SAME_AS)
    return n


def org_full():
    """Simpul Organization lengkap (beranda, /about, /contact). Kantor fisik ditautkan lewat subOrganization."""
    n = org()
    n.update({'description': DESCRIPTION, 'image': LOGO, 'foundingDate': FOUNDING_DATE,
              'foundingLocation': {'@type': 'Place', 'name': 'Samarinda, Kalimantan Timur, Indonesia'},
              'numberOfEmployees': {'@type': 'QuantitativeValue', 'value': EMPLOYEES},
              'address': postal_address(hq()), 'areaServed': AREA_SERVED, 'knowsAbout': KNOWS_ABOUT,
              'contactPoint': [{'@type': 'ContactPoint', 'telephone': PHONE, 'email': EMAIL, 'contactType': 'customer service',
                                'areaServed': 'ID', 'availableLanguage': ['id', 'en']}],
              'subOrganization': [{'@id': office_id(o)} for o in OFFICES],
              'founder': {'@id': PERSON_ID}})
    return n


def person_node():
    """Simpul Person pendiri. Dipakai di /about dan /liputan (dan beranda/kontak lewat apply_schema)."""
    n = {'@type': 'Person', '@id': PERSON_ID, 'name': PERSON_NAME, 'jobTitle': 'Founder', 'url': SITE + '/about',
         'worksFor': {'@id': ORG_ID}, 'subjectOf': [p['url'] for p in PRESS]}
    if PERSON_SAME_AS:
        n['sameAs'] = list(PERSON_SAME_AS)
    return n


def office_node(o):
    """Kantor fisik sebagai ProfessionalService (LocalBusiness) bertipe tambahan 'software company'.
    Hanya untuk kantor yang benar-benar ada di OFFICES. Tanpa jam buka dan priceRange (belum dinyatakan di situs)."""
    n = {'@type': 'ProfessionalService', '@id': office_id(o), 'additionalType': 'https://en.wikipedia.org/wiki/Software_company',
         'name': f"{NAME} – {o['label']}", 'image': LOGO, 'url': SITE + OFFICE_PAGE.get(o['key'], '/'),
         'telephone': PHONE, 'email': EMAIL, 'address': postal_address(o),
         'hasMap': maps_link(o), 'parentOrganization': {'@id': ORG_ID},
         'areaServed': [{'@type': 'City', 'name': o['city']}, {'@type': 'AdministrativeArea', 'name': o['region']}]}
    if o.get('terima_tamu') is False:   # kantor tanpa kunjungan tamu (cabang Bekasi): tanpa tautan peta di schema
        del n['hasMap']
    g = OFFICE_HQ_GEO if o.get('hq') else o.get('geo')
    if g:
        n['geo'] = {'@type': 'GeoCoordinates', 'latitude': g[0], 'longitude': g[1]}
    return n


def map_html(o=None):
    """Peta Google Maps (iframe tanpa API key, dimuat malas) + tautan petunjuk arah. Tanpa argumen: pin kantor pusat Balikpapan.
    Untuk cabang (belum punya titik pasti) peta dicari dari alamat, jadi yang tampil adalah area jalannya.
    Gaya .ofc-map ada di assets/css/footer.css (dimuat di semua halaman lewat partial footer)."""
    if o is not None and not o.get('hq'):
        from urllib.parse import quote
        q = '{},{}'.format(*o['geo']) if o.get('geo') else quote(f"{with_city(o)}, {o['region']}")
        return ('<figure class="ofc-map"><iframe allowfullscreen="" height="260" loading="lazy" referrerpolicy="no-referrer-when-downgrade" '
                f'src="https://www.google.com/maps?q={q}&amp;z=15&amp;output=embed" title="Peta area {label_lc(o)} Altora: {one_line(o)}" width="600"></iframe>'
                f'<figcaption><span><b>{o["label"]}</b>{with_city(o)}</span></figcaption></figure>')
    return ('<figure class="ofc-map"><iframe allowfullscreen="" height="260" loading="lazy" referrerpolicy="no-referrer-when-downgrade" '
            f'src="{maps_embed()}" title="Peta lokasi kantor pusat Altora di Jl. Soekarno Hatta, Muara Rapak, Balikpapan Utara" width="600"></iframe>'
            '<figcaption><span><b>Kantor pusat Balikpapan</b>Jl. Soekarno Hatta, Muara Rapak, Balikpapan Utara</span></figcaption></figure>')


# FAQ entitas di beranda (HTML statis + FAQPage). Jawaban ditulis sebagai kalimat lengkap yang bisa dikutip mesin AI.
# FAQ yang dipakai beranda (tampilan + FAQPage schema): pertanyaan calon klien, bukan info alamat (sudah ada di footer).
HOME_FAQ = [
    ('Saya belum tahu fitur apa yang dibutuhkan. Bisa mulai dari mana?',
     'Tidak masalah. Ceritakan dulu masalah dan alur kerja Anda saat ini. Di diskusi awal yang gratis, kami bantu memetakan kebutuhan, '
     'menyarankan solusi yang paling masuk akal, lalu mengirim penawaran tertulis setelah ruang lingkupnya jelas.'),
    ('Apakah Altora bisa melanjutkan atau menghubungkan sistem yang sudah ada?',
     'Bisa. Kami cek dulu sistem yang berjalan, lalu memutuskan bersama Anda: diperbaiki, dikembangkan, atau dihubungkan dengan aplikasi baru '
     'lewat integrasi data, supaya pekerjaan yang sudah ada tidak terbuang.'),
    ('Berapa lama pembuatan aplikasi custom?',
     'Tergantung ruang lingkupnya. Proyek kami pecah menjadi tahap-tahap kecil yang bisa dicoba lebih awal, dan jadwal tiap tahap '
     'tertulis di penawaran sebelum pekerjaan dimulai.'),
    ('Siapa yang memegang source code dan data aplikasi?',
     'Kepemilikan source code, data, dan akses server dituliskan dengan jelas di kontrak sebelum proyek dimulai, jadi Anda tahu persis apa yang Anda terima di akhir proyek.'),
    ('Bisakah software dan perangkatnya dikerjakan sekaligus?',
     'Bisa. Selain aplikasi, kami menyiapkan dan memasang perangkat yang menjalankannya, seperti jaringan, CCTV, server rack, GPS tracker, dan kit Starlink, '
     'jadi Anda cukup berurusan dengan satu tim.'),
    ('Apakah Altora melayani instansi pemerintah?',
     'Bisa. Kami menyiapkan penawaran, kontrak, invoice, dan berita acara serah terima sesuai kebutuhan administrasi instansi. Untuk skema pengadaan tertentu, kami bahas dulu persyaratannya bersama tim Anda.'),
    ('Apakah bisa dikerjakan untuk klien di luar Kalimantan Timur?',
     'Bisa. Pengembangan software kami kerjakan jarak jauh untuk klien di seluruh Indonesia, dan untuk Jabodetabek pertemuan tatap muka '
     'di lokasi Anda diatur oleh cabang Bekasi. Perangkat selain kit Starlink bisa kami kirim ke luar Kalimantan Timur; pemasangan di lokasi '
     'kami bahas per proyek.'),
    ('Bagaimana pendampingan setelah proyek selesai?',
     'Kami melatih pengguna, lalu memberi dukungan lewat WhatsApp dan akses jarak jauh, serta kunjungan ke lokasi bila perlu, sesuai kontrak.'),
]

# Pertanyaan identitas perusahaan: tidak ditampilkan di beranda, tetap dipakai llms.txt agar mesin AI mendapat fakta dasar.
ORG_FAQ = [
    ('Apa itu Altora?',
     'Altora Indonesia (Altora) adalah software house dan penyedia solusi teknologi asal Kalimantan Timur yang berdiri sejak 2019 dan berkantor pusat di Balikpapan. '
     'Altora membuat software custom, aplikasi web dan mobile, website, SEO, AI, dan IoT, serta menyediakan pengadaan dan pemasangan perangkat. '
     'Lebih dari 50 proyek sudah diselesaikan oleh 13 ahli in-house.'),
    ('Di mana kantor Altora?',
     'Kantor pusat Altora Indonesia di Jl. Soekarno Hatta, Muara Rapak, Balikpapan Utara, Kota Balikpapan, Kalimantan Timur. '
     'Cabang di Samarinda (Jl. Dayak ASB, Bukuan, Kec. Palaran) dan di Bekasi (Kaliabang Tengah, Bekasi Utara, Jawa Barat). Telepon/WhatsApp +62 851-9091-1170, email hello@altora.id.'),
]
