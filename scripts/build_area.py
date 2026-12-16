"""Bangun halaman lokal layanan x kota (mis. /jasa-pasang-cctv-balikpapan) + hub /area-layanan.
Jalankan dari root repo:  python3 scripts/build_area.py && python3 scripts/apply_shell.py && python3 scripts/apply_seo.py
Setiap halaman = penjelasan layanan yang spesifik + bagian khusus kota (kantor, proyek nyata, kebutuhan lokal).
Jangan menambah kota tanpa fakta lokal yang nyata (risiko 'doorway pages')."""
import html, json, pathlib, re, sys
from urllib.parse import quote
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from site_data import OFFICES, ORG_ID, org, office_node, label_lc
from regions import REGIONS
from regions_nasional import NASIONAL, is_indexed, OFFICE_CITIES, DILAYANI_CABANG
from portofolio_data import BY as PF_BY, card as pf_card
from kota_utama_data import AREA as LOCAL, UPDATED, facts_sec, text_sec, link as t2a_link
import kota_tahap2c as T2C   # isi khas kota SEO Tahap 2c (aplikasi/website/SEO x 15 kota)

root = pathlib.Path(__file__).resolve().parent.parent
CSS_VER = '20261016i'
SITE = 'https://altora.id'
WA = 'https://wa.me/6285190911170?text='
e = lambda t: html.escape(t, quote=True)

PF = {}   # portofolio proyek dihapus (pisah dari Sentra); tetap ada agar impor lama tidak rusak

CITIES = {
    'balikpapan': dict(name='Balikpapan',
        base='Kantor pusat kami di Balikpapan Utara: Jl. Soekarno Hatta, Muara Rapak. Tim bisa datang untuk diskusi kebutuhan dan pelatihan pengguna di lokasi Anda.',
        sectors='perusahaan jasa migas, logistik, kontraktor, perkantoran, sekolah, klinik, dan UMKM',
        local_proof=[], office='balikpapan-utara', near=['samarinda', 'penajam-paser-utara', 'ikn']),
    'samarinda': dict(name='Samarinda',
        base='Kantor cabang kami di Jl. Dayak ASB, Bukuan, Kec. Palaran, Samarinda. Tim bisa datang ke lokasi Anda untuk diskusi kebutuhan dan pelatihan pengguna.',
        sectors='kantor kelurahan dan dinas, kampus, sekolah, klinik, perkantoran, dan UMKM',
        local_proof=[], office='samarinda', near=['balikpapan', 'kutai-kartanegara', 'bontang']),
}
OFFICE_BY_KEY = {o['key']: o for o in OFFICES}
for _k, _r in REGIONS.items():
    _o = OFFICE_BY_KEY[_r['office']]
    CITIES[_k] = dict(_r, local_proof=[],
                      base=f"{_r['name']} kami layani dari {label_lc(_o)}. Untuk diskusi kebutuhan dan pelatihan pengguna, tim kami bisa datang ke lokasi sesuai jadwal; pengerjaan dan dukungan lanjutan berjalan lewat video call dan WhatsApp.")


# Kota di luar Kaltim: hanya layanan jarak jauh (lihat regions_nasional.py)
REMOTE_SERVICES = ('website', 'aplikasi', 'seo')
for _k, _r in NASIONAL.items():
    CITIES[_k] = dict(_r, local_proof=_r.get('proof', []), office='balikpapan-utara', scope='nasional',
                      base=f"Untuk klien di {_r['name']}, aplikasi dan website kami kerjakan jarak jauh dari kantor pusat di Balikpapan: diskusi lewat video call, demo berkala di server uji, lalu serah terima, pelatihan, dan dukungan secara online. Pertemuan langsung bisa dijadwalkan bila diperlukan.")
    if _k in OFFICE_CITIES:
        _o = OFFICE_BY_KEY[OFFICE_CITIES[_k]]
        CITIES[_k].update(office=_o['key'], base=f"Cabang Altora di {_r['name']}: {_o['street']}, {_o['district']}, {_r['name']}, {_o['region']} {_o['postal']}. "
                          f"Dari cabang ini kami melayani software, aplikasi, website, dan SEO untuk klien di {_r['name']} dan seluruh Jabodetabek. Kantor ini tidak "
                          "menerima kunjungan; diskusi kebutuhan dan pelatihan pengguna kami lakukan tatap muka di lokasi Anda, dengan jadwal yang diatur lewat WhatsApp.")
    elif _k in DILAYANI_CABANG:   # Jabodetabek tanpa kantor: dilayani cabang Bekasi (keputusan pemilik 16 Des 2026)
        _o = OFFICE_BY_KEY[DILAYANI_CABANG[_k]]
        CITIES[_k].update(served_by=_o['key'], base=f"Klien di {_r['name']} kami layani dari {label_lc(_o)}. Diskusi kebutuhan, demo, dan pelatihan pengguna "
                          "bisa tatap muka di lokasi Anda, dengan jadwal yang kami atur lewat WhatsApp. Analisis, desain, dan pengembangan dikerjakan tim inti "
                          f"Altora di Kalimantan Timur, dan progres tiap tahap bisa dicoba di server uji. Altora tidak punya kantor di {_r['name']}, dan kantor "
                          f"{label_lc(_o)} tidak menerima kunjungan.")


def is_nasional(ckey):
    return CITIES[ckey].get('scope') == 'nasional'


# Templat area layanan perangkat (CCTV, IT support) hanya dibuat untuk Samarinda. Sejak 15 Des 2026 (keputusan pemilik) tim pemasangan
# CCTV, rak server, dan jaringan melayani seluruh Kaltim; halaman CCTV kota lain dibuat build_kaltim_hw.py (CCTV_PERUSAHAAN di bawah),
# halaman rak & jaringan oleh build_kaltim_hw.infra_page(). Sejak 16 Des 2026 (keputusan pemilik) IT support bulanan, smart lock, dan
# smart home juga melayani seluruh Kaltim, tetapi halaman kotanya tetap hanya Samarinda; URL kota lain tetap dialihkan 301 ke halaman
# layanan (hw_redirects.py) karena halamannya tidak ada, dan halaman layanan itu kini mencakup seluruh Kaltim.
HW_ONLY = {'cctv': ('samarinda',), 'itsupport': ('samarinda',)}
# Tautan dari /jasa-pasang-cctv-samarinda ke halaman perangkat terkait (Tahap 2a)
CCTV_RELATED = {'samarinda': [('/jasa-pasang-cctv-balikpapan', 'Pasang CCTV Balikpapan'), ('/rak-server-samarinda', 'Rak server Samarinda'),
                              ('/jasa-instalasi-jaringan-samarinda', 'Instalasi jaringan Samarinda')]}


def services_for(ckey):
    return [k for k in SERVICES if (not is_nasional(ckey) or k in REMOTE_SERVICES) and (k not in HW_ONLY or ckey in HW_ONLY[k])]


def office_of(c):
    return OFFICE_BY_KEY[c['office']]


def near_of(ckey):
    return [k for k in CITIES[ckey].get('near', []) if k in CITIES and is_indexed(k)][:3]


def needs_html(c):
    if not c.get('needs'):
        return ''
    items = ''.join(f'<article class="svd-do"><h3>{e(t)}</h3><p>{e(d)}</p></article>' for t, d in c['needs'])
    return (f'<section class="svd-sec"><div class="ct-wrap"><div class="pd-block-head"><h2>Kebutuhan yang sering muncul di {e(c["name"])}</h2>'
            f'<p>{e(c["name"])} ({e(c["seat"])}): {e(c["sectors"])}.</p></div><div class="svd-dos">{items}</div></div></section>')

SERVICES = {
    'cctv': dict(slug='jasa-pasang-cctv-{c}', h1='Jasa pasang CCTV di {C}', short='Pasang CCTV',
        title='Jasa Pasang CCTV {C} | Altora Indonesia',
        desc='Jasa pasang CCTV di {C}: survei titik, kamera IP & NVR, pantau dari HP, CCTV tenaga surya, dan perawatan berkala oleh tim Altora.',
        lead='Pemasangan CCTV untuk kantor, gudang, toko, sekolah, dan area proyek di {C}. Mulai dari survei titik kamera, pemasangan, sampai bisa dipantau dari HP, lalu dirawat secara berkala.',
        hero='/assets/img/services/cctv.webp',
        dos=[('Survei titik kamera', 'Kami tentukan posisi kamera supaya area penting terlihat jelas dan tidak ada titik buta.'),
             ('Kamera IP & NVR', 'Kamera dan perekam dari principal resmi seperti VIGI dan Dahua, dengan garansi resmi.'),
             ('Pantau dari HP', 'Rekaman langsung dan rekaman lama bisa dibuka dari HP atau komputer.'),
             ('Perangkat pendukung', 'NVR, penyimpanan, jaringan PoE, dan UPS yang disesuaikan dengan jumlah kamera.'),
             ('CCTV tenaga surya', 'Untuk lokasi tanpa listrik atau kabel, seperti proyek, kebun, dan tambak.'),
             ('Perawatan berkala', 'Pembersihan kamera, cek rekaman, dan update firmware.')],
        faq=[('Berapa kamera yang dibutuhkan?', 'Tergantung luas area dan titik yang ingin dipantau. Jumlah pastinya kami tentukan saat survei, supaya tidak berlebihan.'),
             ('Apakah bisa dipantau dari HP?', 'Bisa. Setelah terpasang, kami bantu atur aplikasinya di HP Anda.'),
             ('Rekaman tersimpan berapa lama?', 'Tergantung kapasitas penyimpanan dan jumlah kamera. Kami hitung bersama saat survei sesuai kebutuhan Anda.'),
             ('CCTV lama bisa dipakai lagi?', 'Sering kali bisa, tergantung usia dan kualitas kamera. Kami cek saat survei, lalu tentukan mana yang dipertahankan dan mana yang diganti.')],
        main='/services/cctv', main_label='Layanan pasang CCTV'),
    'itsupport': dict(slug='it-support-{c}', h1='IT support di {C}', short='IT support',
        title='IT Support {C} | Komputer, Jaringan & Server | Altora',
        desc='IT support di {C} untuk kantor dan instansi: perawatan komputer, jaringan & WiFi, server, CCTV, dan bantuan teknis lewat WhatsApp maupun datang ke lokasi.',
        lead='Bantuan teknis untuk kantor, instansi, dan usaha di {C}: komputer, jaringan, WiFi, server, printer, dan CCTV. Bisa lewat WhatsApp untuk masalah ringan, atau teknisi datang ke lokasi.',
        hero='/assets/img/services/it-support.webp',
        dos=[('Komputer & laptop', 'Instalasi, perawatan, perbaikan, dan pengadaan unit baru.'),
             ('Jaringan & WiFi', 'Internet lambat atau sering putus? Kami cek dan rapikan jaringan kantor.'),
             ('Server & backup', 'Pemasangan server, penyimpanan data, dan backup berkala.'),
             ('CCTV & perangkat kantor', 'Printer, CCTV, akses pintu, dan perangkat lain di kantor.'),
             ('Bantuan lewat WhatsApp', 'Masalah ringan dibantu jarak jauh tanpa menunggu teknisi datang.'),
             ('Kunjungan berkala', 'Pengecekan rutin sesuai kesepakatan supaya masalah ketahuan lebih awal.')],
        faq=[('Apakah bisa kontrak bulanan?', 'Bisa. Cakupan dan frekuensi kunjungan disesuaikan dengan jumlah perangkat dan kebutuhan kantor Anda.'),
             ('Apakah melayani panggilan sekali datang?', 'Hubungi kami lewat WhatsApp untuk menjelaskan masalahnya, lalu kami sampaikan cara penanganannya.'),
             ('Apakah bisa sekalian pengadaan perangkat?', 'Bisa. Kami mengadakan komputer, perangkat jaringan, dan CCTV dari principal resmi.'),
             ('Bagaimana dengan keamanan data?', 'Kami bantu mengatur akses, backup, dan pembaruan sistem. Akses ke data Anda hanya dipakai untuk pekerjaan yang disepakati.')],
        main='/services/it-support', main_label='IT support bulanan'),
    'website': dict(slug='jasa-pembuatan-website-{c}', h1='Jasa pembuatan website di {C}', short='Pembuatan website',
        title='Jasa Pembuatan Website {C}: Company Profile | Altora', title_alt=('Jasa Pembuatan Website {C} | Altora',),
        desc='Jasa pembuatan website di {C}: company profile, website instansi, dan landing page yang cepat di HP, mudah diperbarui, dan ramah SEO.',
        lead='Website company profile, website instansi, dan landing page untuk bisnis dan organisasi di {C}. Cepat dibuka di HP, isinya bisa diperbarui sendiri, dan disusun supaya mudah ditemukan di Google.',
        hero='/assets/img/services/website.webp',
        dos=[('Company profile', 'Menjelaskan layanan, portofolio, dan kontak dengan jelas.'),
             ('Website instansi', 'Berita, layanan publik, dan dokumen yang mudah dicari warga.'),
             ('Landing page', 'Satu halaman fokus untuk promosi atau layanan tertentu.'),
             ('Bisa diperbarui sendiri', 'Dilengkapi CMS supaya tim Anda bisa mengubah isi tanpa developer.'),
             ('SEO lokal', 'Disusun supaya muncul saat orang mencari layanan Anda di {C}.'),
             ('Domain, hosting & keamanan', 'Kami bantu urus domain, SSL, dan perawatan berkala.')],
        faq=[('Berapa lama pembuatan website?', 'Tergantung jumlah halaman dan kesiapan isi seperti foto dan teks. Jadwalnya kami sampaikan di penawaran.'),
             ('Apakah bisa memperbarui isi sendiri?', 'Bisa. Website dapat dilengkapi CMS sehingga tim Anda bisa menambah berita atau mengubah isi.'),
             ('Apakah website lama bisa diperbaiki?', 'Bisa. Kami audit dulu, lalu putuskan apakah cukup diperbaiki atau perlu dibuat ulang.'),
             ('Apakah langsung muncul di Google?', 'Website kami susun dan daftarkan ke Google. Peringkat terbentuk bertahap, tergantung persaingan dan isi.')],
        proof=[],
        main='/services/website-seo', main_label='Layanan website & SEO'),
    'aplikasi': dict(slug='jasa-pembuatan-aplikasi-{c}', h1='Jasa pembuatan aplikasi dan software custom di {C}', short='Pembuatan aplikasi',
        title='Jasa Pembuatan Aplikasi {C}: Software Custom | Altora', title_alt=('Jasa Pembuatan Aplikasi {C} | Altora',),
        desc='Jasa pembuatan aplikasi dan software custom di {C}: web dan Android untuk approval, antrian, stok, dan laporan, dibuat sesuai proses kerja Anda.',
        lead='Software custom berupa aplikasi web dan HP untuk perusahaan, instansi, dan usaha di {C}: approval, antrian, stok, dan laporan. Dibuat khusus mengikuti proses kerja Anda, bukan paket jadi.',
        hero='/assets/img/apps/office-project.webp',
        dos=[('Aplikasi web', 'Dibuka dari browser di komputer maupun HP.'),
             ('Aplikasi HP', 'Untuk absensi GPS, kamera, notifikasi, dan pemakaian di lapangan.'),
             ('Modul sesuai proses', 'Absensi, cuti, stok, atau pengajuan, disusun mengikuti alur kerja Anda.'),
             ('Approval & dokumen', 'Pengajuan dan persetujuan tanpa kertas dan chat yang tercecer.'),
             ('Dashboard & laporan', 'Ringkasan yang siap dibaca pimpinan.'),
             ('Integrasi', 'Tersambung ke aplikasi lama, mesin absensi, atau sistem lain yang sudah berjalan.')],
        faq=[('Dibuat khusus atau memakai aplikasi yang sudah ada?', 'Kalau prosesnya umum, aplikasi yang sudah ada di pasaran mungkin cukup. Kalau prosesnya khusus, lebih tepat dibuat khusus; kami bantu menilai keduanya.'),
             ('Siapa pemilik source code dan data?', 'Kepemilikan dibahas dan ditulis di kontrak sejak awal.'),
             ('Apakah ada pendampingan setelah aplikasi jadi?', 'Ada pelatihan pengguna dan dukungan setelah aplikasi dipakai, sesuai kesepakatan.')],
        proof=[],
        main='/services/software-custom', main_label='Layanan software custom'),
    'seo': dict(slug='jasa-seo-{c}', h1='Jasa SEO di {C}', short='Jasa SEO',
        title='Jasa SEO {C}: Audit, On-Page & SEO Lokal | Altora', title_alt=('Jasa SEO {C}: Audit & SEO Lokal | Altora', 'Jasa SEO {C} | Altora'),
        desc='Jasa SEO di {C}: audit website, riset kata kunci, perbaikan on-page dan teknis, serta SEO lokal supaya bisnis Anda muncul di pencarian Google.',
        lead='SEO untuk website bisnis dan organisasi di {C}: dari audit dan riset kata kunci sampai perbaikan halaman, kecepatan, dan SEO lokal, supaya calon pelanggan menemukan Anda saat mencari di Google.',
        hero='/assets/img/services/seo.webp',
        dos=[('Audit website', 'Cek masalah teknis, kecepatan, struktur halaman, dan konten yang menghambat peringkat.'),
             ('Riset kata kunci', 'Menentukan kata yang benar-benar dicari calon pelanggan Anda di {C}.'),
             ('SEO on-page', 'Judul, deskripsi, heading, tautan internal, dan data terstruktur dirapikan per halaman.'),
             ('SEO lokal', 'Profil Google Bisnis, halaman per area, dan konsistensi nama-alamat-telepon.'),
             ('Konten & artikel', 'Panduan dan halaman layanan yang menjawab pertanyaan calon pelanggan.'),
             ('Laporan berkala', 'Pantauan peringkat dan kunjungan, disampaikan dengan bahasa yang mudah dipahami.')],
        faq=[('Berapa lama SEO terlihat hasilnya?', 'SEO bergantung pada persaingan kata kunci dan konsistensi perbaikan, jadi hasilnya bertahap. Kami tidak menjanjikan peringkat tertentu, tetapi melaporkan perkembangannya.'),
             ('Apakah SEO bisa dilakukan untuk website yang bukan buatan Altora?', 'Bisa. Kami audit dulu website yang ada, lalu menyampaikan perbaikan yang perlu dilakukan.'),
             ('Apa bedanya SEO dengan iklan Google?', 'SEO memperbaiki website agar muncul secara organik, sedangkan iklan berbayar muncul selama dibayar. Keduanya bisa dipakai bersama.')],
        proof=[],
        main='/services/website-seo', main_label='Layanan website & SEO'),
}


def fmt(t, c):
    return t.replace('{C}', c['name']).replace('{c}', c['key'])


# Maksud pencarian tiap halaman layanan x kota (supaya 4 halaman satu kota tidak saling bersaing):
# software house = memilih vendor/tim; aplikasi = membangun aplikasi; website = membuat situs; SEO = muncul di Google.
INTENT = {
    'aplikasi': 'Untuk Anda yang sudah tahu butuh aplikasi: web, Android, atau iOS untuk approval, absensi, stok, antrian, atau laporan.',
    'website': 'Untuk Anda yang butuh situs: company profile, website instansi, atau landing page, lengkap dengan CMS.',
    'seo': 'Untuk Anda yang sudah punya website tetapi belum muncul di Google saat calon pelanggan mencari.',
    'software': 'Untuk Anda yang sedang memilih software house: siapa kami, kantor, proyek, dan cara kerja.',
    'cctv': 'Untuk Anda yang butuh kamera pengawas di kantor, rumah, toko, atau gudang.',
    'itsupport': 'Untuk kantor yang butuh perawatan komputer, jaringan, dan server secara rutin.',
}
# Proyek nyata per layanan x kota (slug portofolio_data). Kartu menampilkan nama klien apa adanya.
SERVICE_PROOF = {
    ('aplikasi', 'samarinda'): ['smart-attendance-unmul', 'antrian-poliklinik', 'hris-mobile-payroll'],
    ('website', 'samarinda'): ['website-feb-unmul', 'website-farmasi-unmul'],
    ('aplikasi', 'balikpapan'): ['optimasi-rute-armada', 'hris-mobile-payroll', 'fleet-management-tambang'],
    ('aplikasi', 'barito-utara'): ['pompy-batara', 'dashboard-geospasial-dapodik'],
    ('website', 'barito-utara'): ['pompy-batara'],
}
KALTIM_DEFAULT_PROOF = {'aplikasi': ['hris-mobile-payroll', 'fleet-management-tambang'], 'website': ['website-feb-unmul', 'website-farmasi-unmul']}
# Keterangan bawaan di atas kartu proyek (halaman tanpa isi khusus kota). "Nama klien tertera di setiap kartu." hanya bila setiap kartu
# memang menampilkan nama lembaga/perusahaan klien (KLIEN_BERNAMA); kartu berlabel sektor (mis. fleet-management-tambang:
# "Kontraktor tambang · Kaltim") membuat keterangannya "Proyek nyata tim Altora." (sama dengan halaman perangkat; review SEO Tahap 2,
# 16 Des 2026, PROOF_NOTE_DATE = lastmod sitemap halaman yang keterangannya berubah).
KLIEN_BERNAMA = {'smart-attendance-unmul', 'hris-mobile-payroll', 'website-feb-unmul', 'website-farmasi-unmul', 'pompy-batara', 'dashboard-geospasial-dapodik'}
PROOF_NOTE_NAMED, PROOF_NOTE, PROOF_NOTE_DATE = 'Proyek nyata yang dikerjakan tim Altora. Nama klien tertera di setiap kartu.', 'Proyek nyata tim Altora.', '2026-12-16'


def proof_for(skey, ckey):
    if (skey, ckey) in SERVICE_PROOF:
        return SERVICE_PROOF[(skey, ckey)]
    return [] if is_nasional(ckey) else KALTIM_DEFAULT_PROOF.get(skey, [])


def proof_note(proof):
    return PROOF_NOTE_NAMED if all(p['slug'] in KLIEN_BERNAMA for p in proof) else PROOF_NOTE


def city_services_html(skey, ckey):
    """Kartu ke halaman lain di kota yang sama, masing-masing dengan maksudnya sendiri."""
    c = dict(CITIES[ckey], key=ckey)
    cards = [(f'/software-house-{ckey}', 'Software house', INTENT['software'])]
    cards += [(f'/{fmt(SERVICES[k]["slug"], c)}', SERVICES[k]["short"], INTENT[k]) for k in services_for(ckey) if k != skey]
    items = ''.join(f'<a class="lc-svc" href="{u}"><b>{e(t)}</b><span>{e(d)}</span></a>' for u, t, d in cards)
    return (f'<section class="svd-sec"><div class="ct-wrap"><div class="pd-block-head"><h2>Layanan Altora lain di {e(c["name"])}</h2>'
            f'<p>{e(INTENT[skey])}</p></div><div class="lc-svcs">{items}</div></div></section>')


def page(skey, ckey):
    s = SERVICES[skey]; c = dict(CITIES[ckey], key=ckey)
    L = LOCAL.get((skey, ckey))   # isi khusus kota (kota_utama_data.AREA): aplikasi/website x Samarinda/Balikpapan
    K = None if L else T2C.get(skey, ckey)   # isi khas kota Tahap 2c (kota_tahap2c): lead, bagian, FAQ
    url = '/' + fmt(s['slug'], c)
    h1 = fmt(s['h1'], c); title = fmt(s['title'], c); desc = fmt(s['desc'], c)
    label = h1                    # label tautan di hub /area-layanan tetap h1 bawaan
    if L:
        h1, title, desc = L['h1'], L['title'], L['desc']
    for alt in s.get('title_alt', ()):       # nama kota panjang: judul cadangan supaya tetap <= 60 karakter (tidak terpotong di Google)
        if len(title) <= 60:
            break
        title = fmt(alt, c)
    if len(title) > 60:
        title = f'{s["short"]} {c["name"]} | Altora'
    if len(desc) > 160:
        desc = desc[:157].rsplit(' ', 1)[0].rstrip(',.:;') + '.'
    dos = ''.join(f'<article class="svd-do"><h3>{e(t)}</h3><p>{e(fmt(d, c))}</p></article>' for t, d in s['dos'])
    nas = c.get('scope') == 'nasional'
    last_q = (f'Bagaimana proyek {"SEO" if skey == "seo" else skey} untuk klien di {c["name"]} berjalan?' if c.get('served_by') else   # unik per halaman
              f'Apakah bisa dikerjakan dari jauh untuk klien di {c["name"]}?' if nas else 'Apakah tim Altora bisa datang ke lokasi Anda?')
    last_a = c['base']
    if skey == 'seo' and c.get('served_by'):   # Jabodetabek tanpa kantor (16 Des 2026, review): jawaban khusus SEO, bukan alur proyek aplikasi
        _o = OFFICE_BY_KEY[c['served_by']]
        last_a = (f"Klien di {c['name']} kami layani dari {label_lc(_o)}. Pembahasan hasil SEO bisa tatap muka di kantor Anda, dengan jadwal yang kami atur "
                  "lewat WhatsApp; audit, perbaikan, dan laporan berkala dikerjakan tim inti Altora di Kalimantan Timur. "
                  f"Altora tidak punya kantor di {c['name']}, dan kantor {label_lc(_o)} tidak menerima kunjungan.")
    faq_items = [(fmt(q, c), fmt(a, c)) for q, a in s['faq']] + [(last_q, last_a)]
    if L:
        faq_items = L['faq']
    if K:   # FAQ khas kota + satu FAQ templat berkebijakan kontrak (aplikasi); kalimat base tetap tampil sekali di section kantor
        faq_items = T2C.faq(K, url) + T2C.template_faq(skey, c['name'])
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faq_items)
    near = near_of(ckey)
    same_city = ''.join(f'<a href="/{fmt(SERVICES[k]["slug"], dict(CITIES[ckey], key=ckey))}">{e(SERVICES[k]["short"])} {e(c["name"])}</a>' for k in services_for(ckey) if k != skey)
    links = (''.join(f'<a href="/{fmt(s["slug"], dict(CITIES[k], key=k))}">{e(s["short"])} {e(CITIES[k]["name"])}</a>' for k in near if skey in services_for(k)) +
             f'<a href="{s["main"]}">{e(s["main_label"])}</a><a href="/software-house-{ckey}">Software house {e(c["name"])}</a>' +
             (''.join(t2a_link(u, t) for u, t in L['links']) if L else ''))
    if skey == 'cctv':
        links += ''.join(f'<a href="{u}">{e(t)}</a>' for u, t in CCTV_RELATED.get(ckey, ()))
    # Nama layanan di tengah kalimat (pesan WhatsApp, alt hero, judul bukti proyek, CTA): huruf kecil, tetapi singkatan seperti SEO tetap
    # kapital di halaman Tahap 2c ("Butuh jasa SEO di ..."; review SEO Tahap 2c, 16 Des 2026). Halaman lain tetap .lower() (byte-identik).
    short_lc = ' '.join(w if w.isupper() else w.lower() for w in s['short'].split()) if K else s['short'].lower()
    msg = f'Halo Altora, saya di {c["name"]} dan butuh {short_lc}.'
    robots = 'index,follow,max-image-preview:large' if is_indexed(ckey) else 'noindex,follow'
    proof = [PF_BY[x] for x in proof_for(skey, ckey) if x in PF_BY]
    proof_html = ('' if not proof else f'<section class="svd-sec" id="proyek"><div class="ct-wrap"><div class="pd-block-head"><h2>Contoh proyek {e(short_lc)} kami</h2>'
                  f'<p>{e(L["proof_note"]) if L else proof_note(proof)}</p></div><div class="pf-grid">' + ''.join(pf_card(p) for p in proof) + '</div></div></section>')
    hero_alt = f'Ilustrasi layanan {short_lc} Altora Indonesia untuk {c["name"]}'
    clients_p = '' if c.get('needs') else f'<p>Di kota ini, klien kami antara lain {e(c["sectors"])}.</p>' if not nas else f'<p>Klien kami di {e(c["name"])} antara lain {e(c["sectors"])}.</p>'
    local_offices = [o for o in OFFICES if o['city'] == c['name']]
    ld = {'@context': 'https://schema.org', '@graph': [org()] + [office_node(o) for o in local_offices] + [
        {'@type': 'Service', '@id': SITE + url + '#layanan', 'name': h1, 'description': desc, 'url': SITE + url, 'serviceType': s['short'],
         'areaServed': {'@type': 'City', 'name': c['name']},
         'provider': {'@id': f"{SITE}/#kantor-{local_offices[0]['key']}" if local_offices else ORG_ID}},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Beranda', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Area layanan', 'item': SITE + '/area-layanan'},
            {'@type': 'ListItem', 'position': 3, 'name': h1, 'item': SITE + url}]},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq_items]}]}
    if L or K:   # halaman berisi khusus kota: simpul WebPage dengan tanggal isi terakhir diubah
        ld['@graph'].insert(len(ld['@graph']) - 3, {'@type': 'WebPage', '@id': SITE + url + '#halaman', 'url': SITE + url, 'name': title, 'description': desc,
            'inLanguage': 'id-ID', 'isPartOf': {'@id': SITE + '/#website'}, 'publisher': {'@id': ORG_ID}, 'about': {'@id': SITE + url + '#layanan'},
            'dateModified': UPDATED[0]})
    # Kota Kaltim tanpa kantor (REGIONS, dilayani dari cabang Samarinda atau kantor pusat Balikpapan): chip hero dan judul section kantor
    # menyebut kantor yang melayani, bukan "Tim lokal" (review SEO Tahap 2c, 16 Des 2026). Samarinda dan Balikpapan (punya kantor) serta
    # kota di luar Kaltim (nas) tidak berubah.
    served_from = None if nas or local_offices else office_of(c)
    chip_1 = ('Dilayani dari ' + OFFICE_BY_KEY[c['served_by']]['city'] if c.get('served_by') else   # Jabodetabek: cabang Bekasi
              'Dikerjakan jarak jauh' if nas and not local_offices else ('Cabang ' + c['name'] if nas else
              'Dilayani dari ' + served_from['city'] if served_from else 'Tim lokal'))
    office_head = ('Cara kami bekerja untuk klien di ' + c['name'] if nas else
                   'Kunjungan dari ' + label_lc(served_from) if served_from else 'Tim lokal dan kunjungan ke lokasi')
    office_html = f'<section class="svd-sec"><div class="ct-wrap lc-office"><div><h2>{e(office_head)}</h2><p>{e(c["base"])}</p>{clients_p}</div></div></section>'
    # halaman berisi khusus kota: kantor & kunjungan + section lokal (pilihan, proses, serah terima) sesudah bukti proyek
    # (halaman lain tetap byte-identik: local_pre/local_end kosong, local_mid = section kantor seperti sebelumnya)
    local_pre = '' if not L else facts_sec(L['facts_head'], L['facts']) + '\n'
    local_mid = office_html if not L else ''
    local_end = '' if not L else '\n' + '\n'.join(L['sections'] + [text_sec(L['office_head'], L['office'])])
    k_bagian = T2C.bagian_html(K, url) if K else ''   # Tahap 2c: sesudah "Kebutuhan yang sering muncul", sebelum bukti proyek
    body = f'''<main class="ct-page svd-page lc-page">
<section class="svd-hero"><div class="ct-wrap svd-hero-grid">
<div class="svd-hero-copy"><nav aria-label="Breadcrumb" class="bl-crumb"><a href="/area-layanan">Area layanan</a><span>/</span><span>{e(c["name"])}</span></nav>
<p class="eyebrow eyebrow-purple">Altora Indonesia{" · " + e(c["name"]) + ", " + e(c["seat"]) if nas else ""}</p><h1>{e(h1)}</h1><p class="ct-lead">{e(L["lead"] if L else T2C.lead(K, url) if K else fmt(s["lead"], c))}</p>
<div class="svd-actions"><a class="btn btn-purple" href="{WA}{quote(msg)}" rel="noopener" target="_blank">Konsultasi gratis</a><a class="svd-link" href="#lihat-juga">Lihat juga</a></div></div>
<figure class="svd-hero-pic"><img alt="{e(hero_alt)}" src="{s["hero"]}" style="object-position:50% 45%"/><span class="svd-chip svd-chip-0">{e(s["short"]) if not nas else e(c["name"])}</span><span class="svd-chip svd-chip-1">{e(chip_1)}</span><span class="svd-chip svd-chip-2">Konsultasi gratis</span></figure>
</div></section>
{local_pre}<section class="svd-sec"><div class="ct-wrap"><div class="pd-block-head"><h2>Yang kami kerjakan</h2></div><div class="svd-dos">{dos}</div></div></section>
{local_mid}
{needs_html(c)}
{k_bagian}{proof_html}{local_end}
{city_services_html(skey, ckey)}
<section class="svd-sec" id="lihat-juga"><div class="ct-wrap">
<div class="svd-related"><b>Lihat juga</b>{links}</div></div></section>
<section class="svd-sec"><div class="ct-wrap svd-faq"><div class="pd-block-head"><h2>{"Pertanyaan seputar " + e(s["short"].lower()) + " di " + e(c["name"]) if L else e(T2C.faq_head(skey, c["name"])) if K else "Pertanyaan umum"}</h2></div><div>{faq}</div></div></section>
<section class="pd-cta"><div class="ct-wrap pd-cta-inner"><div><h2>Butuh {e(short_lc)} di {e(c["name"])}?</h2><p>Ceritakan kebutuhan Anda. Diskusi awal gratis.</p></div><a class="btn btn-purple" href="{WA}{quote(msg)}" rel="noopener" target="_blank">Chat WhatsApp</a></div></section>
</main>'''
    extra = '<link rel="stylesheet" href="/assets/css/portofolio.css?v=20261209b"/>' if proof else ''
    if L or K:
        extra += '<link rel="stylesheet" href="/assets/css/local-seo.css?v=20261120b"/>'
    return url, label, shell(title, desc, url, SITE + s['hero'], ld, body, robots=robots, extra_head=extra)


def shell(title, desc, url, img, ld, body, robots='index,follow,max-image-preview:large', extra_head=''):
    return f'''<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"/><meta content="width=device-width,initial-scale=1" name="viewport"/><title>{e(title)}</title><meta content="{e(desc)}" name="description"/><link href="{SITE}{url}" rel="canonical"/><meta content="{robots}" name="robots"/><meta content="id_ID" property="og:locale"/><meta content="website" property="og:type"/><meta content="{e(title)}" property="og:title"/><meta content="{e(desc)}" property="og:description"/><meta content="{SITE}{url}" property="og:url"/><meta content="{img}" property="og:image"/><link href="https://fonts.googleapis.com" rel="preconnect"/><link crossorigin="" href="https://fonts.gstatic.com" rel="preconnect"/><link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&amp;display=swap" rel="stylesheet"/><link href="/assets/css/styles.css?v=20260920-company-pages" rel="stylesheet"/><link href="/assets/css/company-pages.css?v=20260920-company-pages" rel="stylesheet"/><link href="/assets/css/shared-shell.css?v=20260920-shared-shell" rel="stylesheet"/><link href="/assets/css/site-shell.css?v=20260922-white-frost-v7" rel="stylesheet"/><link rel="stylesheet" href="/assets/css/unify.css?v={CSS_VER}"/><link rel="stylesheet" href="/assets/css/apps.css?v=5"/>{extra_head}<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head><body class="company-page"><header></header>
{body}
<footer></footer>
<script defer="" src="/assets/js/site-shell.js?v=20261209a"></script></body></html>
'''


# Kota dengan halaman CCTV perusahaan (harus sama dengan build_kaltim_hw.CCTV)
CCTV_PERUSAHAAN = ('bontang', 'kutai-kartanegara', 'ikn', 'balikpapan')
# Halaman rak server, instalasi jaringan, dan Starlink kapal per kota kantor (build_kaltim_hw.infra_page, isi di infra_kota_data.py)
HUB_INFRA = {'samarinda': [('/rak-server-samarinda', 'Rak server Samarinda'), ('/jasa-instalasi-jaringan-samarinda', 'Instalasi jaringan Samarinda'),
                           ('/starlink-kapal-tongkang', 'Starlink kapal & tongkang')],
             'balikpapan': [('/rak-server-balikpapan', 'Rak server Balikpapan'), ('/jasa-instalasi-jaringan-balikpapan', 'Instalasi jaringan Balikpapan'),
                            ('/starlink-kapal-tongkang', 'Starlink kapal & tongkang')]}


def hub(built):
    """Hub /area-layanan: Kalimantan Timur lengkap (semua layanan per kota), Kalimantan lain ringkas,
    dan kota di luar Kalimantan hanya sebagai daftar kecil 'juga melayani jarak jauh' (halamannya noindex)."""
    rows, kal, remote, cab = '', '', [], ''
    for ckey, cdat in CITIES.items():
        if is_nasional(ckey):
            if ckey in OFFICE_CITIES:
                links = ''.join(f'<a href="{u}">{e(h)}</a>' for (ck, u, h) in built if ck == ckey)
                cab += f'<div class="pk-hubcity"><h3>{e(cdat["name"])} <small>{e(cdat["seat"])}</small></h3><p>{e(cdat["base"])}</p><div class="svd-related"><a href="/software-house-{ckey}">Software house {e(cdat["name"])}</a>{links}</div></div>'
                continue
            if not is_indexed(ckey):
                if ckey not in DILAYANI_CABANG:   # Jabodetabek disebut di blok cabang Bekasi, bukan di daftar jarak jauh
                    remote.append(e(cdat["name"]))
                continue
            links = ''.join(f'<a href="{u}">{e(h)}</a>' for (ck, u, h) in built if ck == ckey)
            kal += f'<div class="pk-hubcity"><h3>{e(cdat["name"])} <small>{e(cdat["seat"])}</small></h3><div class="svd-related"><a href="/software-house-{ckey}">Software house {e(cdat["name"])}</a>{links}</div></div>'
            continue
        links = ''.join(f'<a class="lc-svc" href="{u}"><b>{e(h)}</b></a>' for (ck, u, h) in built if ck == ckey)
        # halaman perangkat Kaltim dari build_kaltim_hw.py: kit Starlink (semua kota Kaltim) dan CCTV perusahaan (kota tertentu)
        links += f'<a class="lc-svc" href="/jual-starlink-{ckey}"><b>Kit Starlink {e(cdat["name"])}</b></a>'
        if ckey in CCTV_PERUSAHAAN:
            links += f'<a class="lc-svc" href="/jasa-pasang-cctv-{ckey}"><b>CCTV perusahaan {e(cdat["name"])}</b></a>'
        links += ''.join(f'<a class="lc-svc" href="{u}"><b>{e(t)}</b></a>' for u, t in HUB_INFRA.get(ckey, ()))
        rows += (f'<section class="svd-sec"><div class="ct-wrap"><div class="pd-block-head"><h2>{e(cdat["name"])}</h2><p>{e(cdat["base"])}</p></div>'
                 f'<div class="lc-svcs"><a class="lc-svc" href="/software-house-{ckey}"><b>Software house {e(cdat["name"])}</b></a>{links}</div></div></section>')
    body = ('<main class="ct-page svd-page lc-page"><section class="svd-hero"><div class="ct-wrap"><p class="eyebrow eyebrow-purple">Area layanan</p>'
            '<h1>Area layanan Altora di Kalimantan Timur</h1><p class="ct-lead">Kantor pusat di Balikpapan Utara, cabang Samarinda, dan cabang Bekasi untuk Jabodetabek. Dari Kaltim kami melayani seluruh Kalimantan Timur, termasuk Bontang, Kutai Kartanegara, Kutai Timur, Kutai Barat, Mahakam Ulu, Berau, Paser, Penajam Paser Utara, dan IKN Nusantara. Tim lapangan kami berangkat dari kantor pusat Balikpapan dan cabang Samarinda untuk pemasangan CCTV, rak server, jaringan, smart lock, dan smart home, serta IT support bulanan.</p>'
            '<div class="svd-related"><b>Mulai dari</b><a href="/software-house-samarinda">Software house Samarinda</a><a href="/software-house-balikpapan">Software house Balikpapan</a><a href="/software-house-kalimantan-timur">Software house Kalimantan Timur</a></div></div></section>'
            + rows +
            '<section class="svd-sec" id="kalimantan"><div class="ct-wrap"><div class="pd-block-head"><h2>Kalimantan lainnya</h2>'
            '<p>Untuk Kalimantan Utara, Kalimantan Selatan, Kalimantan Tengah, dan Kalimantan Barat, aplikasi dan website kami kerjakan dari Balikpapan dan Samarinda dengan demo berkala; pertemuan langsung dijadwalkan bila perlu.</p></div>'
            + kal + '</div></section>'
            + ('<section class="svd-sec" id="cabang-jawa"><div class="ct-wrap"><div class="pd-block-head"><h2>Cabang di luar Kalimantan</h2>'
               '<p>Untuk software, aplikasi, website, dan SEO di seluruh Jabodetabek: '
               + ', '.join(e(CITIES[k]['name']) for k in DILAYANI_CABANG) + ', dan Bekasi. Diskusi, demo, dan pelatihan bisa tatap muka di lokasi Anda, '
               'dengan jadwal yang kami atur lewat WhatsApp. Perangkat selain kit Starlink bisa kami kirim ke Jabodetabek; pemasangan di lokasi kami '
               'bahas per proyek.</p></div>' + cab + '</div></section>' if cab else '') +
            '<section class="svd-sec" id="nasional"><div class="ct-wrap"><div class="pd-block-head"><h2>Juga melayani jarak jauh</h2>'
            '<p>Software, website, dan SEO juga kami kerjakan jarak jauh untuk klien di kota lain di Indonesia. Perangkat selain kit Starlink juga bisa kami kirim ke kota-kota ini, '
            'dengan pemasangan di lokasi yang kami bahas per proyek; lihat <a href="/pengadaan">pengadaan perangkat</a>.</p></div>'
            '<p class="lc-remote">Kami juga melayani klien di ' + ', '.join(remote[:-1]) + ', dan ' + remote[-1] + ' secara jarak jauh.</p></div></section>'
            '<section class="svd-sec"><div class="ct-wrap"><div class="svd-related"><b>Wilayah lain</b><a href="/software-house-kalimantan-timur">Software house Kalimantan Timur</a><a href="/contact">Lokasi lain? Hubungi kami</a></div></div></section>'
            '</main>')
    ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', '@id': SITE + '/area-layanan#halaman', 'name': 'Area layanan Altora',
          'url': SITE + '/area-layanan', 'inLanguage': 'id-ID', 'publisher': {'@id': ORG_ID}, 'about': {'@id': ORG_ID}}
    return shell('Area Layanan Altora | Balikpapan, Samarinda & Kaltim', 'Area layanan Altora Indonesia: kantor pusat Balikpapan, cabang Samarinda, dan seluruh Kalimantan Timur untuk aplikasi, website, SEO, dan perangkat.', '/area-layanan', SITE + '/assets/img/altora-logo-600.png', ld, body)


def update_sitemap(urls, drop=(), lastmod=None, new_date='2026-11-18'):
    """Tambahkan URL yang belum ada (lastmod = tanggal perubahan isi), perbarui lastmod URL yang ada, dan buang URL di `drop`
    (halaman noindex tidak boleh ada di sitemap)."""
    import re as _re
    sm = root / 'sitemap.xml'; s = sm.read_text(encoding='utf-8')
    for u in drop:
        s = _re.sub(r'\s*<url><loc>' + _re.escape(SITE + u) + r'</loc>.*?</url>', '', s, flags=_re.S)
    for u in urls:
        loc = f'<loc>{SITE}{u}</loc>'
        if loc not in s:
            s = s.replace('</urlset>', f'  <url>{loc}<lastmod>{lastmod or new_date}</lastmod><priority>0.8</priority></url>\n</urlset>')
        elif lastmod:
            s = _re.sub(_re.escape(loc) + r'<lastmod>[^<]*</lastmod>', loc + f'<lastmod>{lastmod}</lastmod>', s)
    sm.write_text(s, encoding='utf-8')


if __name__ == '__main__':
    built, short_note = [], []
    for ckey in CITIES:
        for skey in services_for(ckey):
            url, h1, htmlp = page(skey, ckey)
            (root / (url.lstrip('/') + '.html')).write_text(htmlp, encoding='utf-8')
            built.append((ckey, url, h1))
            if (skey, ckey) not in LOCAL and proof_note([PF_BY[x] for x in proof_for(skey, ckey) if x in PF_BY]) == PROOF_NOTE:
                short_note.append((ckey, url))
    (root / 'area-layanan.html').write_text(hub(built), encoding='utf-8')
    update_sitemap([u for ck, u, _ in built if is_indexed(ck)] + ['/area-layanan'],
                   drop=[u for ck, u, _ in built if not is_indexed(ck)], lastmod='2026-11-18')
    update_sitemap(['/jasa-pasang-cctv-samarinda'], lastmod='2026-12-15')   # isi diubah 15 Des 2026 (SEO Tahap 2a)
    update_sitemap(['/area-layanan'], lastmod='2026-12-16')   # 15 Des 2026 (Tahap 2a) + 16 Des 2026 (wilayah layanan perangkat: seluruh Kaltim)
    update_sitemap([u for ck, u in short_note if is_indexed(ck)], lastmod=PROOF_NOTE_DATE)   # keterangan bukti proyek tanpa "Nama klien tertera"
    update_sitemap(['/' + fmt(SERVICES[sk]['slug'], dict(CITIES[ck], key=ck)) for sk, ck in LOCAL], lastmod=UPDATED[0])   # isi khusus kota
    update_sitemap([u for ck, u, _ in built if any(u == '/' + fmt(SERVICES[sk]['slug'], dict(CITIES[ck], key=ck)) and T2C.get(sk, ck)
                                                   for sk in REMOTE_SERVICES)], lastmod=T2C.UPDATED_2C[0])   # isi khas kota Tahap 2c
    print('area:', len(built), 'halaman +', '/area-layanan')
