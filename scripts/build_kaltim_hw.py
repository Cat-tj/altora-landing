"""Halaman lokal perangkat untuk Kalimantan Timur yang dulu sudah punya peringkat di Google (Search Console, 2026-11):
- /jual-starlink-<kota>      kit Starlink + pemasangan, KHUSUS Kalimantan Timur (keputusan pemilik 2026-11-18).
                             Altora bukan mitra resmi Starlink; tanpa harga; schema hanya Service (tanpa Product).
- /jasa-pasang-cctv-<kota>   CCTV untuk perusahaan, site proyek, dan instansi. Sejak 15 Des 2026 (keputusan pemilik) tim pemasangan
                             CCTV, rak server, dan jaringan melayani seluruh Kalimantan Timur dari kantor Balikpapan dan Samarinda.
- Halaman perangkat yang ditulis tangan (SEO Tahap 2a): isinya di infra_kota_data.py, dirender infra_page(): /rak-server-samarinda,
  /rak-server-balikpapan, /jasa-instalasi-jaringan-samarinda, /jasa-instalasi-jaringan-balikpapan, /jasa-pasang-cctv-balikpapan,
  /starlink-kapal-tongkang. Blok alihan bertanda infra-kota menggantikan wildcard lama /rak-server-* dan /jasa-instalasi-jaringan-*.
Juga menulis blok alihan bertanda di _redirects: /jual-starlink-<kota lain> -> /pengadaan (pengganti aturan wildcard lama,
karena Cloudflare Pages menjalankan alihan sebelum file statis). Jalankan lewat build_all.sh setelah hw_redirects.py."""
import html, json, pathlib, re, sys
from urllib.parse import quote
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_area import shell, update_sitemap, CITIES as AREA, SITE, WA, office_of
from site_data import ORG_ID, NAME, PHONE_DISPLAY, org, with_city, label_lc
from pengadaan_data import PRODUCTS as PG
from site_data import OFFICES, office_node, office_id
from pengadaan_data import IMG_SIZE as PG_SIZE
from infra_kota_data import PAGES as INFRA, OLD_SLUGS as INFRA_OLD
from portofolio_data import BY as PF, card as pf_card
from kota_utama_data import STARLINK_LOCAL, STARLINK_STEP_HANDOVER, UPDATED, link as t2a_link
import kota_tahap2c as T2C   # isi khas kota SEO Tahap 2c (kit Starlink 9 kota Kaltim, CCTV Bontang/Kutai Kartanegara/IKN)

root = pathlib.Path(__file__).resolve().parent.parent
e = lambda t: html.escape(str(t), quote=True)
TODAY = '2026-11-20'
TODAY_ID = '20 November 2026'
LOCAL_CSS = '<link rel="stylesheet" href="/assets/css/local-seo.css?v=20261120b"/>'
PF_CSS = '<link rel="stylesheet" href="/assets/css/portofolio.css?v=20261209b"/>'
KIT = {it[0]: it for it in PG['starlink'][0][1]}

# Konteks lokal per daerah: siapa yang butuh internet satelit di sana dan kit yang biasanya cocok.
STARLINK = {
    'samarinda': dict(where='rumah dan ruko di pinggiran kota yang belum terjangkau fiber, kantor yang butuh internet cadangan, serta kapal dan tongkang di Sungai Mahakam',
        kits=['starlink-v4', 'starlink-mini', 'starlink-enterprise'],
        cases=[('Rumah & ruko di pinggiran', 'Kawasan Palaran, Sambutan, dan Samarinda Utara yang belum terjangkau fiber.'),
               ('Internet cadangan kantor', 'Starlink sebagai jalur kedua (dual-WAN) saat fiber putus.'),
               ('Kapal di Sungai Mahakam', 'Kit Mini atau Performance untuk tugboat dan kapal operasional.')],
        q=('Apakah Starlink bisa dipasang di kapal yang beroperasi di Sungai Mahakam?', 'Bisa. Untuk kapal, kami sarankan kit Mini atau Performance dengan dudukan permanen, kabel yang dirapikan, dan daya dari aki kapal. Tipe pastinya kami tentukan setelah melihat kapalnya.')),
    'balikpapan': dict(where='kantor dan gudang yang butuh internet cadangan, kapal pendukung dan tugboat di Teluk Balikpapan, serta kawasan Balikpapan Timur dan Utara yang jauh dari jaringan',
        kits=['starlink-enterprise', 'starlink-performance-2', 'starlink-v4'],
        cases=[('Kantor & gudang', 'Jalur internet kedua dengan failover otomatis bila fiber terganggu.'),
               ('Kapal & tugboat', 'Instalasi permanen dengan wedge mount di kapal pendukung.'),
               ('Lokasi baru & proyek', 'Internet cepat menyala di lokasi yang belum ada jaringan.')],
        q=('Apakah Starlink bisa jadi internet cadangan kantor di Balikpapan?', 'Bisa. Kami pasang Starlink sebagai jalur kedua di router dual-WAN, sehingga koneksi berpindah otomatis saat jalur utama terganggu.')),
    'bontang': dict(where='kantor di kawasan pelabuhan dan industri yang butuh internet cadangan, kampung pesisir, serta kapal',
        kits=['starlink-enterprise', 'starlink-mini', 'starlink-v4'],
        cases=[('Kawasan industri & pelabuhan', 'Starlink sebagai jalur cadangan untuk kantor vendor dan kontraktor.'),
               ('Kampung pesisir', 'Internet untuk rumah dan usaha di pesisir yang sulit dijangkau kabel.'),
               ('Kapal & pos lapangan', 'Kit Mini yang ringkas dan hemat daya.')],
        q=('Apakah tim Altora datang ke Bontang untuk memasang?', 'Ya. Bontang kami layani dari kantor cabang Samarinda. Jadwal survei dan pemasangan kami sepakati lewat WhatsApp.')),
    'kutai-kartanegara': dict(where='desa di pedalaman dan pesisir, site tambang dan perkebunan, serta kantor desa dan sekolah',
        kits=['starlink-v4', 'starlink-performance-3', 'starlink-mini'],
        cases=[('Kantor desa & sekolah', 'Internet untuk pelayanan dan belajar di desa yang belum ada fiber.'),
               ('Tambang & perkebunan', 'Kit Performance untuk site yang panas, berdebu, dan berangin.'),
               ('Pesisir & sungai', 'Kit Mini untuk perahu dan pos di pesisir dan sepanjang sungai.')],
        q=('Apakah bisa dipasang di desa tanpa listrik PLN?', 'Bisa. Kami siapkan panel surya dan baterai yang dihitung dari kebutuhan daya kit Starlink dan perangkat Wi-Fi.')),
    'kutai-timur': dict(where='site tambang di sekitar Sangatta, perkebunan sawit, pelabuhan, dan desa yang jauh dari jaringan',
        kits=['starlink-performance-3', 'starlink-enterprise', 'starlink-v4'],
        cases=[('Site tambang', 'Kit Performance untuk pit office dan workshop di lokasi terbuka.'),
               ('Perkebunan sawit', 'Internet untuk kantor afdeling dan mess karyawan.'),
               ('Mess & camp', 'Wi-Fi mesh supaya sinyal merata di beberapa bangunan.')],
        q=('Apakah Wi-Fi bisa menjangkau beberapa bangunan di camp?', 'Bisa. Kami pasang Wi-Fi mesh atau access point outdoor supaya sinyal merata di mess, kantor, dan workshop.')),
    'kutai-barat': dict(where='kampung di pedalaman, perkebunan dan tambang, serta kantor pemerintahan kampung',
        kits=['starlink-mini', 'starlink-v4', 'starlink-performance-3'],
        cases=[('Kantor kampung', 'Internet untuk pelayanan dan pelaporan dari kampung.'),
               ('Perkebunan & tambang', 'Koneksi untuk kantor lapangan dan pelaporan harian.'),
               ('Lokasi tanpa PLN', 'Panel surya dan baterai untuk menyalakan kit dan Wi-Fi.')],
        q=('Berapa lama survei dan pemasangan di Kutai Barat?', 'Jadwal bergantung pada akses ke lokasi. Kami susun bersama setelah titik pemasangan dan kebutuhan daya jelas.')),
    'mahakam-ulu': dict(where='kampung di hulu Mahakam dan wilayah perbatasan, sekolah dan puskesmas, serta pos yang hanya bisa dicapai lewat sungai',
        kits=['starlink-mini', 'starlink-v4', 'starlink-mini-x'],
        cases=[('Sekolah & puskesmas', 'Internet untuk pelaporan dan layanan di kampung hulu.'),
               ('Kantor kampung', 'Koneksi untuk administrasi dan komunikasi.'),
               ('Pos lapangan', 'Kit Mini yang ringan dibawa lewat jalur sungai.')],
        q=('Apakah kit bisa dikirim dan dipasang di Mahakam Ulu?', 'Bisa, dengan jadwal yang disepakati karena akses ke lokasi lewat sungai. Kami siapkan kit, dudukan, dan daya sebelum berangkat supaya pemasangan selesai dalam satu kunjungan.')),
    'berau': dict(where='pulau dan penginapan wisata seperti Derawan dan Maratua, site tambang, pelabuhan, serta kapal',
        kits=['starlink-performance-3', 'starlink-mini', 'starlink-v4'],
        cases=[('Penginapan & wisata pulau', 'Wi-Fi tamu yang stabil di pulau dan pesisir.'),
               ('Tambang & pelabuhan', 'Kit Performance untuk kantor lapangan dan dermaga.'),
               ('Kapal', 'Kit Mini atau Performance dengan dudukan permanen.')],
        q=('Apakah bisa dipasang di penginapan di pulau?', 'Bisa. Kami survei titik antena yang bebas halangan, pasang grounding, dan sebar Wi-Fi ke kamar dan area tamu.')),
    'paser': dict(where='perkebunan sawit dan pabrik, site tambang, serta desa yang belum terjangkau fiber',
        kits=['starlink-v4', 'starlink-performance-3', 'starlink-enterprise'],
        cases=[('Perkebunan & pabrik', 'Internet untuk kantor kebun, timbangan, dan mess.'),
               ('Site tambang', 'Kit Performance untuk kondisi lapangan yang berat.'),
               ('Desa', 'Internet untuk kantor desa, sekolah, dan usaha.')],
        q=('Dari kantor mana Paser dilayani?', 'Paser kami layani dari kantor pusat di Balikpapan Utara. Jadwal survei dan pemasangan kami sepakati lewat WhatsApp.')),
    'penajam-paser-utara': dict(where='site proyek konstruksi, kantor kontraktor, perkebunan, dan permukiman baru',
        kits=['starlink-enterprise', 'starlink-v4', 'starlink-performance-3'],
        cases=[('Kantor proyek', 'Internet cepat menyala di direksi keet dan kantor sementara.'),
               ('Perkebunan', 'Koneksi untuk kantor kebun dan pelaporan.'),
               ('Permukiman baru', 'Internet rumah sebelum jaringan fiber masuk.')],
        q=('Apakah kit bisa dipindah saat proyek pindah lokasi?', 'Bisa. Kit Starlink bisa dibongkar dan dipasang ulang; kami bantu memindahkan dudukan, kabel, dan Wi-Fi ke lokasi baru.')),
    'ikn': dict(where='site konstruksi Ibu Kota Nusantara, kantor proyek sementara, dan mess pekerja',
        kits=['starlink-enterprise', 'starlink-performance-3', 'starlink-v4'],
        cases=[('Site konstruksi', 'Koneksi untuk CCTV proyek, laporan harian, dan rapat online.'),
               ('Kantor proyek sementara', 'Dual-WAN dan Wi-Fi untuk banyak pengguna.'),
               ('Mess pekerja', 'Wi-Fi merata di beberapa bangunan dengan mesh outdoor.')],
        q=('Apakah Starlink bisa dipakai untuk CCTV di site proyek IKN?', 'Bisa. Starlink dan CCTV dapat dipasang sekaligus, termasuk perekaman lokal di NVR supaya rekaman tetap aman saat koneksi terganggu.')),
}
CCTV = {
    'bontang': dict(where='kawasan industri, pelabuhan, gudang vendor, kantor, sekolah, dan perumahan karyawan',
        cases=[('Gudang & yard', 'Kamera bullet dan PTZ untuk area luas, dengan rekaman di NVR.'),
               ('Kantor kontraktor', 'Kamera dome, akses dari HP, dan hak lihat per pengguna.'),
               ('Area tanpa listrik', 'CCTV tenaga surya dan 4G untuk pos dan pagar jauh.')]),
    'kutai-kartanegara': dict(where='site tambang, perkebunan, kantor pemerintahan, pelabuhan sungai, dan gudang',
        cases=[('Site tambang', 'Analitik AI untuk kepatuhan APD dan area terlarang.'),
               ('Perkebunan & gudang', 'Kamera tenaga surya dan 4G untuk lokasi tanpa listrik.'),
               ('Kantor & instansi', 'CCTV kantor dengan NVR dan akses dari HP.')]),
    'ikn': dict(where='site konstruksi Ibu Kota Nusantara, kantor proyek, gudang material, dan mess pekerja',
        cases=[('Site konstruksi', 'Pemantauan progres dan keamanan material, termasuk deteksi APD berbasis AI.'),
               ('Gudang material', 'Kamera dengan deteksi penyusup di perimeter.'),
               ('Lokasi tanpa listrik', 'CCTV tenaga surya dan 4G yang bisa dipindah mengikuti proyek.')]),
    'balikpapan': dict(page='/jasa-pasang-cctv-balikpapan'),   # isi lengkap di infra_kota_data.py (infra_page)
}
STARLINK_DOS = [('Survei titik pemasangan', 'Kami cek pandangan langit, halangan pohon dan bangunan, serta jalur kabel sebelum memasang.'),
                ('Mounting yang kokoh', 'Tiang, dudukan atap, atau dudukan kapal yang tahan angin dan getaran.'),
                ('Grounding anti-petir', 'Tiang dan perangkat dibumikan untuk mengurangi risiko sambaran petir.'),
                ('Wi-Fi sampai ke titik kerja', 'Repeater, mesh, atau access point outdoor supaya sinyal merata.'),
                ('Failover dual-WAN', 'Starlink sebagai jalur cadangan yang aktif otomatis saat fiber putus.'),
                ('Daya off-grid', 'Panel surya dan baterai untuk lokasi tanpa listrik PLN.')]
CCTV_DOS = [('Survei titik kamera', 'Kami tentukan posisi kamera agar area penting terlihat jelas tanpa titik buta.'),
            ('Kamera IP & NVR resmi', 'VIGI dan Dahua dari mitra resmi; Hikvision dan HiLook juga tersedia.'),
            ('Analitik AI', 'Deteksi APD/K3, penyusup di perimeter, dan hitung orang dari kamera.'),
            ('Tenaga surya & 4G', 'Untuk pos, pagar, dan site yang jauh dari listrik dan kabel.'),
            ('Jaringan PoE & rak', 'Switch PoE, kabel terstruktur, rak, dan UPS yang rapi.'),
            ('Perawatan berkala', 'Pembersihan kamera, cek rekaman, dan pembaruan firmware sesuai kontrak.')]


def kit_card(kid, city):
    _, brand, name, img, desc, specs = KIT[kid]
    lis = ''.join(f'<li>{e(k)}: {e(v)}</li>' for k, v in specs)
    msg = f'Halo Altora, saya di {city} dan ingin penawaran kit {name} beserta pemasangannya.'
    return (f'<article class="pk-item"><div class="pk-pic"><img alt="Kit {e(name)}" loading="lazy" src="/assets/img/pengadaan/{e(img)}"/></div>'
            f'<small>Kit Starlink</small><h3>{e(name)}</h3><p>{e(desc)}</p><ul>{lis}</ul>'
            f'<div class="vg-act"><a class="vg-ask" href="{WA}{quote(msg)}" rel="noopener" target="_blank">Minta penawaran</a></div></article>')


def faq_ld(items):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}


def common(kind, k, url, title, desc, h1, lead, eyebrow, hero, hero_alt, chips, sections, faq, links, msg, facts='', modified=TODAY, updated=None,
           faq_head='Pertanyaan umum', office=None):
    # office: kantor yang melayani (site_data.OFFICES). Bila diisi (Starlink Samarinda/Balikpapan, 16 Des 2026), simpul kantornya
    # (office_node, @id sama dengan beranda dan halaman kota) ikut di graf dan menjadi Service.provider, dengan areaServed kota + Kaltim.
    # dateModified: `updated` (tanggal, label) dari kota_utama_data (Starlink Samarinda/Balikpapan, Tahap 2b) didahulukan;
    # selain itu `modified` (INFRA_DATE untuk CCTV perusahaan, Tahap 2a; bawaan TODAY)
    c = AREA[k]
    area = {'@type': 'City' if k in ('samarinda', 'balikpapan', 'bontang') else 'AdministrativeArea', 'name': c['name']}
    if office:   # format sama dengan infra_page: Kaltim + kota
        area = [{'@type': 'AdministrativeArea', 'name': 'Kalimantan Timur'}, area]
    ld = {'@context': 'https://schema.org', '@graph': [org()] + ([office_node(office)] if office else []) + [
        {'@type': 'WebPage', '@id': SITE + url + '#halaman', 'url': SITE + url, 'name': title, 'description': desc, 'inLanguage': 'id-ID',
         'isPartOf': {'@id': SITE + '/#website'}, 'publisher': {'@id': ORG_ID}, 'about': {'@id': SITE + url + '#layanan'}, 'dateModified': updated[0] if updated else modified},
        {'@type': 'Service', '@id': SITE + url + '#layanan', 'name': h1, 'description': desc, 'url': SITE + url, 'serviceType': kind,
         'areaServed': area,
         'provider': {'@id': office_id(office) if office else ORG_ID}},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Beranda', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Pengadaan', 'item': SITE + '/pengadaan'},
            {'@type': 'ListItem', 'position': 3, 'name': h1, 'item': SITE + url}]},
        faq_ld(faq)]}
    faq_html = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faq)
    rel = ''.join(t2a_link(u, t) for u, t in links)   # tautan ke halaman tahap 2a diberi penanda (kota_utama_data.T2A)
    ch = ''.join(f'<span class="svd-chip svd-chip-{i}">{e(t)}</span>' for i, t in enumerate(chips))
    body = f'''<main class="ct-page svd-page lc-page pk-page">
<section class="svd-hero"><div class="ct-wrap svd-hero-grid">
<div class="svd-hero-copy"><nav aria-label="Breadcrumb" class="bl-crumb"><a href="/pengadaan">Pengadaan</a><span>/</span><span>{e(c["name"])}</span></nav>
<p class="eyebrow eyebrow-purple">{e(eyebrow)}</p><h1>{e(h1)}</h1><p class="ct-lead">{e(lead)}</p>
<div class="svd-actions"><a class="btn btn-purple" href="{WA}{quote(msg)}" rel="noopener" target="_blank">Minta penawaran</a><a class="svd-link" href="#layanan">Lihat layanan</a></div></div>
<figure class="svd-hero-pic pk-hero-pic"><img alt="{e(hero_alt)}" src="{hero}"/>{ch}</figure>
</div></section>
{facts}
{sections}
<section class="svd-sec"><div class="ct-wrap svd-faq"><div class="pd-block-head"><h2>{e(faq_head)}</h2></div><div>{faq_html}</div></div></section>
<section class="svd-sec" id="lihat-juga"><div class="ct-wrap"><div class="svd-related"><b>Lihat juga</b>{rel}</div></div></section>
<section class="pd-cta"><div class="ct-wrap pd-cta-inner"><div><h2>Siap dipasang di {e(c["name"])}?</h2><p>Ceritakan lokasi dan kebutuhan Anda. Penawaran tertulis kami kirim lewat chat.</p></div><a class="btn btn-purple" href="{WA}{quote(msg)}" rel="noopener" target="_blank">Chat WhatsApp</a></div></section>
</main>'''
    if len(desc) > 160:
        desc = desc[:157].rsplit(' ', 1)[0].rstrip(',.:;') + '.'
    return shell(title, desc, url, SITE + hero, ld, body, extra_head=PF_CSS + LOCAL_CSS)


def starlink_page(k):
    c, d = AREA[k], STARLINK[k]
    L = STARLINK_LOCAL.get(k)   # isi khusus kota "jasa pasang Starlink" (kota_utama_data.STARLINK_LOCAL): Samarinda & Balikpapan
    K = None if L else T2C.get('starlink', k)   # isi khas kota Tahap 2c: lead, bagian, FAQ
    o = office_of(c)
    url = f'/jual-starlink-{k}'
    name = c['name']
    title = f'Jual Starlink {name}: Kit & Jasa Pasang | Altora'
    if len(title) > 60:                                              # Google memotong judul > 60 karakter
        title = f'Jual Starlink {name}: Kit & Pasang | Altora'
    desc = f'Kit Starlink di {name}: pengadaan kit, survei, mounting, grounding, Wi-Fi, dan daya surya oleh tim Altora dari {o["city"]}. Khusus Kalimantan Timur.'
    h1 = f'Jual kit Starlink dan pemasangan di {name}'
    lead = (f'Pengadaan kit Starlink beserta pemasangannya di {name}: untuk {d["where"]}. Tim kami dari {label_lc(o)} '
            'mensurvei titik, memasang dudukan dan grounding, lalu menyebar Wi-Fi sampai ke titik kerja.')
    upd = (TODAY, TODAY_ID)
    if L:
        title, desc, h1, lead, upd = L['title'], L['desc'], L['h1'], L['lead'], UPDATED
    if K:
        lead, upd = T2C.lead(K, url), T2C.UPDATED_2C
    facts_rows = [('Layanan', L['layanan'] if L else 'Pengadaan kit Starlink, survei lokasi, mounting, grounding, Wi-Fi, failover dual-WAN, dan daya surya')] + \
                 ([('Untuk', L['untuk'])] if L else []) + [
                  ('Wilayah', f'{name} dan seluruh Kalimantan Timur (khusus Kaltim)'),
                  ('Dilayani dari', f'{o["label"]}, {with_city(o)}'),
                  ('Kontak', 'WhatsApp/telepon +62 851-9091-1170 · hello@altora.id'),
                  ('Status', 'Bukan mitra resmi Starlink; penawaran tertulis, invoice, dan berita acara'),
                  ('Harga', 'Penawaran tertulis setelah lokasi dan kebutuhan jelas')]
    dl = ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in facts_rows)
    # Paragraf jawaban langsung (16 Des 2026, Samarinda & Balikpapan): 3 kalimat yang bisa dikutip apa adanya oleh mesin pencari/asisten AI;
    # alamat dan telepon dari site_data, tetap menyebut bahwa Altora bukan mitra resmi Starlink.
    answer = (f'<p class="lc-answer">Jasa instalasi Starlink di {e(name)}: {e(NAME)}, {e(label_lc(o))} di {e(with_city(o))}, mengirim teknisi pasang Starlink '
              f'untuk {e(L["answer_work"])}. Hubungi WhatsApp atau telepon {e(PHONE_DISPLAY)} untuk jadwal survei. Altora bukan mitra resmi Starlink; '
              'kami pemasang dan integrator kit Starlink, khusus Kalimantan Timur.</p>') if L else ''
    facts = (f'<section class="svd-sec lc-facts-sec" id="ringkasan"><div class="ct-wrap"><div class="lc-facts"><h2>Ringkasan: {"jasa pasang " if L else ""}Starlink di {e(name)}</h2>{answer}<dl>{dl}</dl>'
             f'<p class="lc-note">Diperbarui <time datetime="{upd[0]}">{upd[1]}</time>.</p></div></div></section>')
    steps = [('Chat lokasi & kebutuhan', 'Kirim titik lokasi, jenis bangunan atau kapal, dan jumlah pengguna lewat WhatsApp.'),
             ('Survei & rekomendasi kit', 'Kami cek pandangan langit, jalur kabel, dan sumber daya, lalu menyarankan tipe kit.'),
             ('Penawaran tertulis', 'Rincian kit, dudukan, kabel, Wi-Fi, dan daya dikirim tertulis sebelum pekerjaan dimulai.'),
             ('Pemasangan & uji', 'Kit dipasang, dibumikan, Wi-Fi disebar, lalu koneksi diuji bersama Anda.')] + ([STARLINK_STEP_HANDOVER] if L else [])
    steps_html = ''.join(f'<li><b>{e(t)}</b><span>{e(x)}</span></li>' for t, x in steps)
    cases = ''.join(f'<article class="svd-do"><h3>{e(t)}</h3><p>{e(x)}</p></article>' for t, x in d['cases'])
    kits = ''.join(kit_card(x, name) for x in d['kits'])
    dos = ''.join(f'<article class="svd-do"><h3>{e(t)}</h3><p>{e(x)}</p></article>' for t, x in STARLINK_DOS)
    local = ''.join(x + '\n' for x in L['sections']) if L else T2C.bagian_html(K, url) if K else ''   # sesudah "Siapa yang memakai"
    dos_head = L['dos_head'] if L else 'Pemasangan sampai Wi-Fi menyala'
    steps_head = L['steps_head'] if L else f'Cara pesan Starlink di {name}'
    office_extra = f'<p>{e(L["office_extra"])}</p>\n' if L else ''
    office_open = '<div class="ct-wrap"><div class="lc-office">' if L else '<div class="ct-wrap lc-office"><div>'   # versi lokal: padding kotak tidak tertimpa ct-wrap
    sections = f'''<section class="svd-sec"><div class="ct-wrap"><div class="pd-block-head"><h2>Siapa yang memakai Starlink di {e(name)}</h2></div><div class="svd-dos">{cases}</div></div></section>
{local}<section class="svd-sec" id="produk"><div class="ct-wrap"><div class="pd-block-head"><h2>Kit yang biasanya cocok untuk {e(name)}</h2><p>Tipe pastinya kami tentukan setelah survei. Semua kit di <a href="/pengadaan#starlink">katalog pengadaan</a>.</p></div><div class="pk-grid">{kits}</div></div></section>
<section class="svd-sec" id="layanan"><div class="ct-wrap"><div class="pd-block-head"><h2>{e(dos_head)}</h2></div><div class="svd-dos">{dos}</div></div></section>
<section class="svd-sec svd-pains"><div class="ct-wrap svd-pains-grid"><div class="pd-block-head"><h2>{e(steps_head)}</h2></div><ol class="lc-needs lc-steps">{steps_html}</ol></div></section>
<section class="svd-sec">{office_open}<h2>Dilayani dari {e(label_lc(o))}</h2><p>{e(c["base"])}</p>
<p>Kantor terdekat: {e(o["label"])}, {e(with_city(o))}. Telepon/WhatsApp +62 851-9091-1170.</p>
{office_extra}<p class="lc-note">Altora bukan mitra resmi Starlink. Kami membantu pengadaan kit Starlink dan pemasangannya, khusus wilayah Kalimantan Timur. Aktivasi dan langganan kami bahas saat konsultasi. Starlink adalah merek dagang SpaceX.</p></div></div></section>'''
    faq = [d['q']] + L['faq'] if L else (T2C.faq(K, url) + T2C.template_faq('starlink', name)) if K else [d['q'],
           ('Apakah Altora mitra resmi Starlink?', 'Tidak. Altora bukan mitra resmi Starlink. Kami membantu pengadaan kit, survei lokasi, pemasangan, grounding, dan integrasi ke jaringan Anda. Starlink adalah merek dagang SpaceX.'),
           ('Wilayah mana yang dilayani untuk kit Starlink?', 'Hanya Kalimantan Timur: Samarinda, Balikpapan, Bontang, Berau, Kutai Kartanegara, Kutai Timur, Kutai Barat, Mahakam Ulu, Paser, Penajam Paser Utara, dan IKN.'),
           (f'Berapa harga kit Starlink dan pemasangan di {name}?', 'Kami tidak memasang daftar harga karena kebutuhan dudukan, kabel, Wi-Fi, dan daya berbeda di tiap lokasi. Kirim lokasi dan kebutuhan Anda lewat WhatsApp; kami balas dengan penawaran tertulis.'),
           ('Apa saja yang termasuk dalam pemasangan Starlink?', 'Survei titik, dudukan (tiang, atap, atau kapal), perapian kabel, grounding anti-petir, dan pengaturan Wi-Fi. Bila perlu: failover dual-WAN, Wi-Fi mesh, serta panel surya dan baterai.'),
           (f'Kit Starlink mana yang cocok di {name}?', 'Standard untuk rumah dan kantor kecil, Mini untuk kapal atau lokasi yang sering berpindah, serta Performance atau Enterprise untuk tambang, proyek, dan banyak pengguna. Tipe pastinya kami tentukan setelah survei.'),
           ('Bagaimana dengan aktivasi dan langganan?', 'Aktivasi dan pilihan langganan kami bahas saat konsultasi, sesuai pemakaian Anda.'),
           ('Apakah bisa untuk pengadaan instansi?', 'Bisa. Kami menyiapkan penawaran, kontrak, invoice, dan berita acara serah terima sesuai kebutuhan administrasi instansi. Untuk skema pengadaan tertentu, kami bahas dulu persyaratannya bersama tim Anda.')]
    links = [('/pengadaan#starlink', 'Katalog kit Starlink'), ('/infrastruktur-hardware-kaltim', 'Infrastruktur & hardware Kaltim'),
             (f'/software-house-{k}', f'Software house {name}')] + ([(f'/jasa-pasang-cctv-{k}', f'Jasa pasang CCTV {name}')] if k in CCTV or k == 'samarinda' else []) + \
            [(f'/jual-starlink-{n}', f'Kit Starlink {AREA[n]["name"]}') for n in c.get('near', []) if n in STARLINK][:3]
    if k != 'samarinda' and not any(u == '/jual-starlink-samarinda' for u, _ in links):   # 16 Des 2026: setiap halaman Starlink kota menaut ke Samarinda
        links.append(('/jual-starlink-samarinda', 'Jasa instalasi Starlink Samarinda'))
    if L:   # tautan tambahan (4 halaman satu kota, kota pasangan, portofolio, area layanan, tahap 2a); tanpa alamat ganda
        seen = set()
        links = [x for x in links + L['links'] if not (x[0] in seen or seen.add(x[0]))]
    msg = f'Halo Altora, saya di {name} dan ingin konsultasi kit Starlink beserta pemasangannya.'
    return url, common('Pengadaan dan pemasangan kit Starlink', k, url, title, desc, h1, lead, L['eyebrow'] if L else f'Kit Starlink · {name} · Kalimantan Timur',
                       '/assets/img/pengadaan/starlink-v5.webp', f'Kit Starlink untuk pemasangan di {name}', [name, 'Survei & pasang', 'Khusus Kaltim'],
                       sections, faq, links, msg, facts, updated=upd if L or K else None,
                       faq_head=f'Pertanyaan seputar jasa pasang Starlink di {name}' if L else T2C.faq_head('starlink', name) if K else 'Pertanyaan umum',
                       office=o if L else None)


def cctv_page(k):
    if 'page' in CCTV[k]:
        return infra_page(CCTV[k]['page'])
    c, d = AREA[k], CCTV[k]
    o = office_of(c)
    url = f'/jasa-pasang-cctv-{k}'
    K = T2C.get('cctv', k)   # isi khas kota Tahap 2c: lead, bagian, FAQ
    name = c['name']
    title = f'Jasa Pasang CCTV {name} untuk Perusahaan | Altora'
    desc = f'Jasa pasang CCTV di {name} untuk perusahaan, site proyek, dan instansi: kamera IP & NVR resmi, analitik AI, tenaga surya & 4G, dan perawatan.'
    h1 = f'Jasa pasang CCTV di {name} untuk perusahaan dan instansi'
    lead = (f'CCTV untuk {d["where"]} di {name}. Dari survei titik kamera, pemasangan kamera IP dan NVR, sampai analitik AI '
            f'dan perawatan berkala, dikerjakan tim Altora dari {label_lc(o)}.')
    if K:
        lead = T2C.lead(K, url)
    k_bagian = T2C.bagian_html(K, url) if K else ''   # sesudah "Kebutuhan CCTV", sebelum "Yang kami kerjakan" dan bukti proyek
    cases = ''.join(f'<article class="svd-do"><h3>{e(t)}</h3><p>{e(x)}</p></article>' for t, x in d['cases'])
    dos = ''.join(f'<article class="svd-do"><h3>{e(t)}</h3><p>{e(x)}</p></article>' for t, x in CCTV_DOS)
    proof = ''.join(pf_card(PF[s]) for s in ('deteksi-apd-ai', 'cctv-ai-farmasi-unmul', 'iot-monitoring-gudang') if s in PF)
    sections = f'''<section class="svd-sec"><div class="ct-wrap"><div class="pd-block-head"><h2>Kebutuhan CCTV di {e(name)}</h2></div><div class="svd-dos">{cases}</div></div></section>
{k_bagian}<section class="svd-sec" id="layanan"><div class="ct-wrap"><div class="pd-block-head"><h2>Yang kami kerjakan</h2><p>Perangkat lengkap ada di <a href="/pengadaan#cctv">katalog pengadaan CCTV</a>.</p></div><div class="svd-dos">{dos}</div></div></section>
<section class="svd-sec" id="proyek"><div class="ct-wrap"><div class="pd-block-head"><h2>Contoh proyek CCTV dan pemantauan kami</h2><p>Proyek nyata tim Altora.</p></div><div class="pf-grid">{proof}</div></div></section>
<section class="svd-sec"><div class="ct-wrap lc-office"><div><h2>Dilayani dari {e(label_lc(o))}</h2><p>{e(c["base"])}</p>
<p class="lc-note">Halaman ini membahas CCTV untuk perusahaan, site proyek, dan instansi. Tim pemasangan CCTV, rak server, dan jaringan melayani seluruh Kalimantan Timur dari kantor pusat Balikpapan dan cabang Samarinda.</p></div></div></section>'''
    faq = [(f'Apakah tim CCTV Altora datang ke {name}?', 'Ya. Tim pemasangan CCTV melayani seluruh Kalimantan Timur dari kantor pusat Balikpapan dan cabang Samarinda; '
            f'{name} kami layani dari {label_lc(o)}. Jadwal survei kami sepakati lewat WhatsApp.'),
           ('Merek CCTV apa yang dipasang?', 'VIGI by TP-Link dan Dahua sebagai mitra resmi; Hikvision dan HiLook juga tersedia sesuai kebutuhan proyek.'),
           ('Apakah CCTV bisa mendeteksi pelanggaran APD?', 'Bisa. Analitik AI dapat mengenali helm, rompi, dan sepatu safety, lalu mencatat kejadian beserta fotonya untuk tim K3.'),
           ('Bagaimana untuk lokasi tanpa listrik dan internet?', 'Kami pasang CCTV tenaga surya dengan modem 4G, atau digabung dengan kit Starlink untuk lokasi tanpa sinyal seluler.'),
           ('Berapa biaya pemasangan CCTV?', 'Bergantung jumlah titik, jarak kabel, dan perangkat pendukung. Kami tentukan setelah survei, lalu kirim penawaran tertulis lewat chat.'),
           ('Apakah bisa untuk pengadaan instansi?', 'Bisa. Kami menyiapkan penawaran, kontrak, invoice, dan berita acara serah terima sesuai kebutuhan administrasi instansi. Untuk skema pengadaan tertentu, kami bahas dulu persyaratannya bersama tim Anda.')]
    if K:   # FAQ khas kota + FAQ biaya (kebijakan harga: penawaran tertulis setelah survei)
        faq = T2C.faq(K, url) + T2C.template_faq('cctv', name)
    links = [('/pengadaan#cctv', 'Katalog CCTV'), ('/infrastruktur-hardware-kaltim', 'CCTV AI untuk perusahaan (Kaltim)'), (f'/jual-starlink-{k}', f'Kit Starlink {name}'),
             (f'/software-house-{k}', f'Software house {name}'), (f'/jasa-pembuatan-aplikasi-{k}', f'Jasa pembuatan aplikasi {name}')]
    hub = 'samarinda' if o['key'] == 'samarinda' else 'balikpapan'   # halaman rak & jaringan kota kantor yang melayani daerah ini
    links += [('/jasa-pasang-cctv-balikpapan', 'Jasa pasang CCTV Balikpapan'), (f'/rak-server-{hub}', f'Rak server {AREA[hub]["name"]}'),
              (f'/jasa-instalasi-jaringan-{hub}', f'Instalasi jaringan {AREA[hub]["name"]}')]
    msg = f'Halo Altora, saya di {name} dan butuh pemasangan CCTV untuk perusahaan/proyek.'
    return url, common('Pemasangan CCTV untuk perusahaan dan instansi', k, url, title, desc, h1, lead, f'CCTV perusahaan & proyek · {name}',
                       '/assets/img/services/cctv.webp', f'Kamera CCTV terpasang untuk pemantauan area kerja di {name}', [name, 'Analitik AI', 'Tenaga surya & 4G'],
                       sections, faq, links, msg, modified=CCTV_DATE, updated=T2C.UPDATED_2C if K else None,
                       faq_head=T2C.faq_head('cctv', name) if K else 'Pertanyaan umum')


# ── Halaman perangkat yang ditulis tangan (SEO Tahap 2a): rak server, instalasi jaringan, CCTV Balikpapan, Starlink kapal ──
INFRA_DATE, INFRA_DATE_ID = '2026-12-15', '15 Desember 2026'   # tanggal isi halaman ini terakhir diubah
# Halaman yang isinya diubah lagi sesudahnya membawa tanggalnya sendiri: infra_kota_data.PAGES[url]['updated'] (mis. revisi 16 Des 2026).
# Halaman CCTV perusahaan per kota (cctv_page): CCTV_DATE (dateModified + lastmod sitemap). 16 Des 2026: keterangan bukti proyek
# "Nama klien tertera di setiap kartu" dihapus karena kartu Pemantau ruang server dan gudang tidak menampilkan nama klien.
CCTV_DATE = '2026-12-16'
OFFICE_KEY = {o['key']: o for o in OFFICES}
PG_ITEM = {it[0]: it for cat in PG.values() for _, items in cat for it in items}


def pg_card(pid, where):
    """Kartu produk dari katalog /pengadaan (pengadaan_data.py), tanpa harga: tombol ke penawaran lewat WhatsApp."""
    _, brand, name, img, desc, specs = PG_ITEM[pid]
    w, h = PG_SIZE[img]
    lis = ''.join(f'<li>{e(k)}: {e(v)}</li>' for k, v in specs)
    msg = f'Halo Altora, saya {where} dan ingin penawaran {name} ({brand}) beserta pemasangannya.'
    return (f'<article class="pk-item"><div class="pk-pic"><img alt="{e(brand)} {e(name)}" decoding="async" height="{h}" loading="lazy" '
            f'src="/assets/img/pengadaan/{e(img)}" width="{w}"/></div><small>{e(brand)}</small><h3>{e(name)}</h3><p>{e(desc)}</p><ul>{lis}</ul>'
            f'<div class="vg-act"><a class="vg-ask" href="{WA}{quote(msg)}" rel="noopener" target="_blank">Minta penawaran</a></div></article>')


def infra_section(sec, where):
    kind = sec[0]
    head = lambda h2, intro='': f'<div class="pd-block-head"><h2>{e(h2)}</h2>{f"<p>{e(intro)}</p>" if intro else ""}</div>'
    if kind == 'pains':
        _, h2, intro, items = sec
        lis = ''.join(f'<li><b>{e(t)}</b><span>{e(x)}</span></li>' for t, x in items)
        return f'<section class="svd-sec svd-pains"><div class="ct-wrap svd-pains-grid">{head(h2, intro)}<ul>{lis}</ul></div></section>'
    if kind == 'dos':
        _, h2, intro, items = sec
        cards = ''.join(f'<article class="svd-do"><h3>{e(t)}</h3><p>{e(x)}</p></article>' for t, x in items)
        return f'<section class="svd-sec" id="layanan"><div class="ct-wrap">{head(h2, intro)}<div class="svd-dos">{cards}</div></div></section>'
    if kind == 'products':
        _, h2, intro, ids = sec
        anchor = '/pengadaan#' + next(cat for cat, groups in PG.items() for _, items in groups for it in items if it[0] == ids[0])
        cards = ''.join(pg_card(i, where) for i in ids)
        return (f'<section class="svd-sec" id="produk"><div class="ct-wrap"><div class="pd-block-head"><h2>{e(h2)}</h2><p>{e(intro)} '
                f'Tipe lain ada di <a href="{anchor}">katalog pengadaan</a>.</p></div><div class="pk-grid">{cards}</div></div></section>')
    if kind == 'steps':
        _, h2, items = sec
        lis = ''.join(f'<li><b>{e(t)}</b><span>{e(x)}</span></li>' for t, x in items)
        return f'<section class="svd-sec svd-pains"><div class="ct-wrap svd-pains-grid">{head(h2)}<ol class="lc-needs lc-steps">{lis}</ol></div></section>'
    if kind == 'office':
        _, h2, paras, note = sec
        body = ''.join(f'<p>{e(x)}</p>' for x in paras) + (f'<p class="lc-note">{e(note)}</p>' if note else '')
        return f'<section class="svd-sec"><div class="ct-wrap lc-office"><div><h2>{e(h2)}</h2>{body}</div></div></section>'
    if kind == 'proof':
        _, h2, intro, slugs = sec
        return (f'<section class="svd-sec" id="proyek"><div class="ct-wrap">{head(h2, intro)}'
                f'<div class="pf-grid">{"".join(pf_card(PF[x]) for x in slugs)}</div></div></section>')
    raise ValueError(kind)


def summary_head(crumb):
    """Judul 'Ringkasan: ...' memakai huruf kecil di awal (sentence case, sama dengan halaman kota Tahap 2b), kecuali nama
    diri/singkatan di awal: 'Rak server Samarinda' -> 'rak server Samarinda', 'Starlink kapal & tongkang' dan 'CCTV Balikpapan' tetap."""
    return crumb if crumb.startswith(('Starlink', 'CCTV')) else crumb[:1].lower() + crumb[1:]


def infra_page(url):
    """Halaman perangkat dari infra_kota_data.PAGES. Kerangka (hero, ringkasan, FAQ, lihat juga, CTA) sama dengan common();
    schema: Organization, kantor (ProfessionalService), WebPage, Service, BreadcrumbList, FAQPage untuk FAQ yang terlihat."""
    d = INFRA[url]
    mod, mod_id = d.get('updated', (INFRA_DATE, INFRA_DATE_ID))
    offices = [OFFICE_KEY[k] for k in d['offices']]
    place, faq = d['place'], d['faq']
    where = f'di {place}' if d['area'] == 'City' else 'butuh untuk kapal/tongkang di Kalimantan Timur'
    area = {'@type': d['area'], 'name': place}
    if d['area'] == 'City' and 'seluruh Kalimantan Timur' in dict(d['facts']).get('Wilayah', ''):   # baris "Wilayah" menulis seluruh Kaltim (16 Des 2026)
        area = [{'@type': 'AdministrativeArea', 'name': 'Kalimantan Timur'}, area]   # format sama dengan areaServed /services/cctv
    ld = {'@context': 'https://schema.org', '@graph': [org()] + [office_node(o) for o in offices] + [
        {'@type': 'WebPage', '@id': SITE + url + '#halaman', 'url': SITE + url, 'name': d['title'], 'description': d['desc'], 'inLanguage': 'id-ID',
         'isPartOf': {'@id': SITE + '/#website'}, 'publisher': {'@id': ORG_ID}, 'about': {'@id': SITE + url + '#layanan'}, 'dateModified': mod},
        {'@type': 'Service', '@id': SITE + url + '#layanan', 'name': d['h1'], 'description': d['desc'], 'url': SITE + url, 'serviceType': d['service_type'],
         'areaServed': area,
         'provider': {'@id': office_id(offices[0]) if len(offices) == 1 else ORG_ID}},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Beranda', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Pengadaan', 'item': SITE + '/pengadaan'},
            {'@type': 'ListItem', 'position': 3, 'name': d['crumb'], 'item': SITE + url}]},
        faq_ld(faq)]}
    wa = WA + quote(d['msg'])
    dl = ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in d['facts'])
    facts = (f'<section class="svd-sec lc-facts-sec" id="ringkasan"><div class="ct-wrap"><div class="lc-facts"><h2>Ringkasan: {e(summary_head(d["crumb"]))}</h2><dl>{dl}</dl>'
             f'<p class="lc-note">Diperbarui <time datetime="{mod}">{mod_id}</time>.</p></div></div></section>')
    sections = '\n'.join(infra_section(sec, where) for sec in d['sections'])
    faq_html = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faq)
    rel = ''.join(f'<a href="{u}">{e(t)}</a>' for u, t in d['links'])
    ch = ''.join(f'<span class="svd-chip svd-chip-{i}">{e(t)}</span>' for i, t in enumerate(d['chips']))
    w, h = PG_SIZE.get(d['hero'].rsplit('/', 1)[1], (1600, 1000))
    body = f'''<main class="ct-page svd-page lc-page pk-page">
<section class="svd-hero"><div class="ct-wrap svd-hero-grid">
<div class="svd-hero-copy"><nav aria-label="Breadcrumb" class="bl-crumb"><a href="/pengadaan">Pengadaan</a><span>/</span><span>{e(d["crumb"])}</span></nav>
<p class="eyebrow eyebrow-purple">{e(d["eyebrow"])}</p><h1>{e(d["h1"])}</h1><p class="ct-lead">{e(d["lead"])}</p>
<div class="svd-actions"><a class="btn btn-purple" href="{wa}" rel="noopener" target="_blank">Minta penawaran</a><a class="svd-link" href="#layanan">Lihat layanan</a></div></div>
<figure class="svd-hero-pic pk-hero-pic"><img alt="{e(d["hero_alt"])}" fetchpriority="high" height="{h}" src="{d["hero"]}" width="{w}"/>{ch}</figure>
</div></section>
{facts}
{sections}
<section class="svd-sec"><div class="ct-wrap svd-faq"><div class="pd-block-head"><h2>Pertanyaan umum</h2></div><div>{faq_html}</div></div></section>
<section class="svd-sec" id="lihat-juga"><div class="ct-wrap"><div class="svd-related"><b>Lihat juga</b>{rel}</div></div></section>
<section class="pd-cta"><div class="ct-wrap pd-cta-inner"><div><h2>{e(d["cta"][0])}</h2><p>{e(d["cta"][1])}</p></div><a class="btn btn-purple" href="{wa}" rel="noopener" target="_blank">Chat WhatsApp</a></div></section>
</main>'''
    assert len(d['title']) <= 60 and 120 <= len(d['desc']) <= 160, url
    return url, shell(d['title'], d['desc'], url, SITE + d['hero'], ld, body, extra_head=PF_CSS + LOCAL_CSS)


def write_infra_redirects():
    """Ganti wildcard lama /rak-server-* dan /jasa-instalasi-jaringan-* (yang ikut menangkap halaman baru, karena Cloudflare Pages
    menjalankan alihan sebelum file statis) dengan alihan eksplisit ke /pengadaan untuk URL lama yang tidak punya halaman."""
    lines = [f'/{fam}-{k}    /pengadaan    301' for fam, keys in INFRA_OLD.items() for k in keys if f'/{fam}-{k}' not in INFRA]
    p = root / '_redirects'; s = p.read_text(encoding='utf-8')
    s = re.sub(r'# infra-kota:start.*?# infra-kota:end\n', '', s, flags=re.S)
    for fam in INFRA_OLD:
        s = s.replace(f'/{fam}-*    /pengadaan    301\n', '')
    block = ('# infra-kota:start (scripts/build_kaltim_hw.py) rak server & instalasi jaringan: URL lama tanpa halaman -> /pengadaan\n'
             + '\n'.join(lines) + '\n# infra-kota:end\n')
    p.write_text(block + s.lstrip('\n'), encoding='utf-8')
    return len(lines)


def write_redirects():
    """Ganti aturan wildcard /jual-starlink-* dengan alihan eksplisit untuk kota yang tidak punya halaman (di luar Kaltim)."""
    from regions_nasional import NASIONAL
    lines = [f'/jual-starlink-{k}    /pengadaan    301' for k in NASIONAL if k not in STARLINK]
    p = root / '_redirects'; s = p.read_text(encoding='utf-8')
    s = re.sub(r'# starlink-kota:start.*?# starlink-kota:end\n', '', s, flags=re.S)
    s = s.replace('/jual-starlink-*    /pengadaan    301\n', '')
    block = ('# starlink-kota:start (scripts/build_kaltim_hw.py) kit Starlink khusus Kaltim; kota lain -> /pengadaan\n'
             + '\n'.join(lines) + '\n# starlink-kota:end\n')
    p.write_text(block + s.lstrip('\n'), encoding='utf-8')
    return len(lines)


if __name__ == '__main__':
    from build_area import CCTV_PERUSAHAAN
    assert set(CCTV_PERUSAHAAN) == set(CCTV), 'samakan build_area.CCTV_PERUSAHAAN dengan CCTV'
    assert set(STARLINK) == {k for k, v in AREA.items() if v.get('scope') != 'nasional'}, 'kit Starlink: semua kota Kaltim'
    urls = []
    for k in STARLINK:
        url, page = starlink_page(k); (root / f'{url[1:]}.html').write_text(page, encoding='utf-8'); urls.append(url)
    update_sitemap(urls, lastmod=TODAY)
    update_sitemap([f'/jual-starlink-{k}' for k in STARLINK_LOCAL], lastmod=UPDATED[0])   # isi khusus kota (kota_utama_data)
    update_sitemap([f'/jual-starlink-{k}' for k in STARLINK if k not in STARLINK_LOCAL and T2C.get('starlink', k)], lastmod=T2C.UPDATED_2C[0])   # Tahap 2c
    infra = []   # CCTV perusahaan per kota + halaman infra_kota_data (isi diubah 15 Des 2026)
    for k in CCTV:
        url, page = cctv_page(k); (root / f'{url[1:]}.html').write_text(page, encoding='utf-8'); infra.append(url)
    for url in INFRA:
        if url not in infra:
            url, page = infra_page(url); (root / f'{url[1:]}.html').write_text(page, encoding='utf-8'); infra.append(url)
    update_sitemap(infra, lastmod=INFRA_DATE)
    update_sitemap([f'/jasa-pasang-cctv-{k}' for k in CCTV if 'page' not in CCTV[k]], lastmod=CCTV_DATE)   # CCTV perusahaan per kota
    for url in INFRA:   # halaman yang isinya diubah lagi sesudah 15 Des 2026
        if INFRA[url].get('updated'):
            update_sitemap([url], lastmod=INFRA[url]['updated'][0])
    n = write_redirects()
    m = write_infra_redirects()
    print(f'perangkat Kaltim: {len(urls) + len(infra)} halaman, {n} alihan starlink luar Kaltim, {m} alihan rak/jaringan lama')
