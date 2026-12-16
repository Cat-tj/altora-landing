"""Isi khusus kota untuk halaman 'uang' Samarinda & Balikpapan (SEO tahap 2b, Desember 2026).
Dipakai build_area.py (jasa pembuatan aplikasi/website x samarinda/balikpapan) dan build_kaltim_hw.py (jual-starlink-samarinda/
balikpapan). Halaman software house kedua kota tetap diisi di build_local.py (CITIES), memakai helper dari file ini.

Aturan isi (sama dengan generator lain): hanya fakta yang sudah ada di repo (site_data, portofolio_data, pengadaan_data,
build_about, build_services, build_pengadaan, build_infra, blog), tanpa harga, Altora bukan mitra resmi Starlink.
Teks Samarinda dan Balikpapan sengaja ditulis berbeda (bukti, contoh, dan pertanyaan lokal), bukan ganti nama kota.

Selama cabang seo/tahap-2a belum digabung, tautan ke halamannya dibungkus penanda komentar HTML tahap2a-links
otomatis oleh link()/rich() (daftar alamat di T2A). Cabang itu sudah digabung (16 Des 2026), jadi T2A dikosongkan dan
tautannya menjadi tautan biasa. t2a_wrap() tetap ada (tanpa efek selama T2A kosong)."""
import html
import re

from site_data import OFFICES, PHONE_DISPLAY, with_city

_OFC = {o['key']: o for o in OFFICES}

e = lambda t: html.escape(str(t), quote=True)

UPDATED = ('2026-12-16', '16 Desember 2026')   # tanggal isi halaman uang terakhir diubah (tampil + schema dateModified + sitemap)

# Alamat yang tautannya masih diberi penanda tahap2a. Kosong sejak seo/tahap-2a digabung (16 Des 2026): keenam halamannya
# (/jasa-instalasi-jaringan-samarinda|balikpapan, /rak-server-samarinda|balikpapan, /jasa-pasang-cctv-balikpapan,
# /starlink-kapal-tongkang) sudah ada, jadi tautan ke sana dirender sebagai tautan biasa tanpa penanda.
T2A = set()
T2A_OPEN, T2A_CLOSE = '<!-- tahap2a-links -->', '<!-- /tahap2a-links -->'


def t2a_wrap(u, a):
    """Bungkus potongan HTML `a` yang menaut ke `u` dengan penanda tahap2a bila `u` termasuk T2A."""
    return f'{T2A_OPEN}{a}{T2A_CLOSE}' if u.split('#')[0] in T2A else a


def link(u, t, cls=''):
    c = f' class="{cls}"' if cls else ''
    return t2a_wrap(u, f'<a{c} href="{u}">{e(t)}</a>')


_MD = re.compile(r'\[([^\]]+)\]\((/[^)\s]*)\)')


def rich(t):
    """Teks biasa dengan tautan gaya [label](/alamat); teks di-escape, tautan internal saja."""
    out, i = '', 0
    for m in _MD.finditer(t):
        out += e(t[i:m.start()]) + link(m.group(2), m.group(1))
        i = m.end()
    return out + e(t[i:])


# ── Komponen section (kelas yang sudah ada di unify.css / local-seo.css; tanpa gaya baru) ──
def facts_sec(head, rows, upd=UPDATED):
    dl = ''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in rows)
    return (f'<section class="svd-sec lc-facts-sec" id="ringkasan"><div class="ct-wrap"><div class="lc-facts"><h2>{e(head)}</h2><dl>{dl}</dl>'
            f'<p class="lc-note">Diperbarui <time datetime="{upd[0]}">{upd[1]}</time>.</p></div></div></section>')


def _head(head, intro):
    return f'<div class="pd-block-head"><h2>{e(head)}</h2>' + (f'<p>{rich(intro)}</p>' if intro else '') + '</div>'


def list_sec(head, intro, items, ordered=False, sec_id=''):
    lis = ''.join(f'<li><b>{e(t)}</b><span>{rich(d)}</span></li>' for t, d in items)
    lst = f'<ol class="lc-needs lc-steps">{lis}</ol>' if ordered else f'<ul class="lc-needs">{lis}</ul>'
    sid = f' id="{sec_id}"' if sec_id else ''
    return f'<section class="svd-sec svd-pains"{sid}><div class="ct-wrap svd-pains-grid">{_head(head, intro)}{lst}</div></section>'


def cards_sec(head, intro, cards, note='', sec_id=''):
    arts = ''.join(f'<article class="svd-do"><h3>{e(t)}</h3><p>{rich(d)}</p></article>' for t, d in cards)
    sid = f' id="{sec_id}"' if sec_id else ''
    nt = f'<p class="lc-note">{rich(note)}</p>' if note else ''
    return f'<section class="svd-sec"{sid}><div class="ct-wrap">{_head(head, intro)}<div class="svd-dos">{arts}</div>{nt}</div></section>'


def text_sec(head, paras, note=''):
    ps = ''.join(f'<p>{rich(p)}</p>' for p in paras)
    nt = f'<p class="lc-note">{rich(note)}</p>' if note else ''
    # lc-office di dalam ct-wrap (bukan satu elemen): padding kotak tidak tertimpa padding-inline ct-wrap
    return f'<section class="svd-sec"><div class="ct-wrap"><div class="lc-office"><h2>{e(head)}</h2>{ps}{nt}</div></div></section>'


# ══════════════════════════════════════════════════════════════════════════════════════════════
# Jasa pembuatan aplikasi / website x Samarinda / Balikpapan (build_area.page)
# Kunci: (layanan, kota). title/desc <= 60 / 120-160 karakter. faq = satu-satunya FAQ halaman (juga FAQPage schema).
# ══════════════════════════════════════════════════════════════════════════════════════════════
AREA = {}

AREA[('aplikasi', 'samarinda')] = dict(
    title='Jasa Pembuatan Aplikasi Samarinda: Software Custom | Altora',
    desc='Jasa pembuatan aplikasi Samarinda: web, Android, dan iOS sesuai proses kerja Anda, oleh tim in-house di Palaran. Contoh: absensi wajah Unmul, antrian klinik.',
    h1='Jasa pembuatan aplikasi Samarinda: web dan mobile sesuai proses kerja Anda',
    lead='Aplikasi web, Android, dan iOS untuk kampus, klinik, instansi, dan perusahaan di Samarinda: absensi, antrian, persuratan, approval, stok, '
         'dan laporan. Dibuat khusus mengikuti proses kerja Anda oleh tim in-house Altora dari kantor cabang di Jl. Dayak ASB, Bukuan, Palaran.',
    facts_head='Ringkasan: jasa pembuatan aplikasi di Samarinda',
    facts=[('Jenis aplikasi', 'Aplikasi web, aplikasi Android dan iOS, software custom, dashboard, dan integrasi ke sistem yang sudah berjalan'),
           ('Dikerjakan oleh', 'Tim in-house Altora, 13 ahli: analisis, desain, pengembangan, pelatihan, dan dukungan dalam satu tim'),
           ('Kantor', 'Cabang Samarinda: Jl. Dayak ASB, Bukuan, Kec. Palaran, Kota Samarinda'),
           ('Di Samarinda', 'Absensi pengenalan wajah dan sistem surat-menyurat untuk Universitas Mulawarman; sistem antrian dan pendaftaran untuk klinik swasta'),
           ('Yang Anda terima', 'Aplikasi yang sudah diuji pengguna, pelatihan, dokumentasi, kode sumber sesuai kontrak, dan berita acara serah terima'),
           ('Biaya', 'Tanpa daftar harga; penawaran tertulis setelah lingkup jelas. Diskusi awal gratis')],
    proof_note='Absensi pengenalan wajah untuk Universitas Mulawarman dan sistem antrian untuk klinik swasta di Samarinda, ditambah HRIS mobile '
               'untuk Bukit Baiduri Energi.',
    sections=[
        list_sec('Aplikasi custom, software jadi, atau cukup website?',
                 'Tidak semua kebutuhan harus dibuat dari nol. Ini cara kami menilainya bersama Anda.',
                 [('Aplikasi custom', 'Bila alurnya khas organisasi Anda, seperti sistem surat-menyurat kampus atau absensi yang mengenali wajah dari kamera CCTV. '
                                      'Yang dibuat khusus hanya bagian yang benar-benar unik di proses Anda.'),
                  ('Software jadi', 'Bila prosesnya umum, aplikasi yang sudah ada di pasaran mungkin cukup. Kami bantu menilainya dulu sebelum Anda memutuskan.'),
                  ('Cukup website', 'Bila tujuannya dikenal dan dihubungi: profil, layanan, berita, dan kontak. Lihat [jasa pembuatan website Samarinda](/jasa-pembuatan-website-samarinda).'),
                  ('Aplikasi dengan perangkat', 'Bila aplikasi butuh kamera, sensor, atau kios, software dan perangkatnya bisa dikerjakan satu tim. Di Fakultas Farmasi '
                                                'Universitas Mulawarman kami memasang lebih dari 50 kamera CCTV yang siap analitik AI.')]),
        list_sec('Cara kami membuat aplikasi Anda', '',
                 [('Pemetaan alur kerja', 'Diskusi awal gratis di kantor Anda atau di cabang kami di Palaran. Kami pelajari alur yang berjalan sekarang, termasuk pengajuan dan persetujuannya.'),
                  ('Rancangan layar & data', 'Tampilan dan data disusun bersama Anda, lalu dituangkan di penawaran tertulis beserta jadwal tiap tahap.'),
                  ('Pengembangan bertahap', 'Dikerjakan per tahap dengan demo berkala, supaya bagian pertama bisa dipakai lebih cepat. Sistem besar bisa dimulai dari pilot 2–4 minggu.'),
                  ('Uji coba bersama pengguna', 'Aplikasi dicoba bersama calon penggunanya sebelum dipakai penuh.'),
                  ('Peluncuran & pendampingan', 'Pengguna dilatih, lalu dukungan berjalan lewat WhatsApp di jam kerja, akses jarak jauh, dan kunjungan ke lokasi bila perlu.')],
                 ordered=True, sec_id='proses'),
        cards_sec('Yang Anda terima saat serah terima', '',
                  [('Kode sumber sesuai kontrak', 'Kepemilikan kode sumber, data, dan akses server ditulis di kontrak sebelum proyek dimulai.'),
                   ('Pelatihan pengguna', 'Pengguna dilatih memakai aplikasi, di kantor Anda atau di kantor cabang kami.'),
                   ('Dokumentasi & berita acara', 'Dokumentasi aplikasi dan berita acara serah terima, sesuai kebutuhan administrasi perusahaan maupun instansi.')],
                  note='Cakupan pemeliharaan, pembaruan, dan backup setelah aplikasi dipakai juga ditulis di kontrak.'),
    ],
    office_head='Kantor cabang dan kunjungan di Samarinda',
    office=['Kantor cabang kami ada di Jl. Dayak ASB, Bukuan, Kec. Palaran, di sisi selatan Sungai Mahakam. Diskusi kebutuhan, demo, dan pelatihan bisa di kantor kami '
            'atau di lokasi Anda; kabari kami lewat WhatsApp sebelum datang. [Lihat peta kantor](/software-house-samarinda#kantor).'],
    faq=[('Apakah ada jasa pembuatan aplikasi di Samarinda yang bisa ditemui langsung?',
          'Ada. Kantor cabang Altora di Jl. Dayak ASB, Bukuan, Kec. Palaran. Kabari kami lewat WhatsApp sebelum datang supaya tim yang menangani kebutuhan Anda ada di kantor, '
          'atau minta tim kami datang ke lokasi Anda untuk diskusi dan demo.'),
         ('Aplikasi apa yang sudah Altora buat untuk klien di Samarinda?',
          'Absensi pengenalan wajah dari kamera CCTV untuk Universitas Mulawarman, pembaruan sistem surat-menyurat dan administrasi internal untuk Fakultas Ekonomi dan Bisnis '
          'serta Fakultas Farmasi Unmul, dan sistem antrian serta pendaftaran untuk klinik dan rumah sakit swasta.'),
         ('Bisakah aplikasi dibuat bertahap, mulai dari satu bagian dulu?',
          'Bisa. Proyek kami pecah menjadi tahap kecil yang bisa dicoba lebih awal, dan jadwal tiap tahap tertulis di penawaran. '
          'Untuk sistem yang lebih besar, kami sarankan pilot 2–4 minggu dengan indikator yang jelas sebelum diperluas.'),
         ('Apakah kode sumber aplikasi diserahkan kepada kami?',
          'Kepemilikan dan penyerahan kode sumber, data, dan akses server ditulis di kontrak sebelum proyek dimulai, jadi Anda tahu persis apa yang diterima di akhir proyek '
          'dan aplikasi tetap bisa dirawat walau ada pergantian orang.'),
         ('Apakah aplikasi bisa tersambung ke CCTV, mesin absensi, atau sistem lama?',
          'Bisa. Absensi Universitas Mulawarman mengenali wajah dari kamera CCTV yang sudah terpasang. Aplikasi juga bisa tersambung ke mesin absensi, aplikasi lama, '
          'atau sistem lain yang sudah berjalan; kami cek dulu sistemnya sebelum memutuskan cara menghubungkannya.'),
         ('Bagaimana biaya pembuatan aplikasi di Samarinda ditentukan?',
          'Dari lingkup, jumlah modul, dan integrasi yang dibutuhkan, jadi kami tidak memasang daftar harga. Ceritakan kebutuhan Anda lewat WhatsApp; '
          'setelah lingkupnya jelas, kami kirim penawaran tertulis. Diskusi awal gratis.')],
    links=[('/jual-starlink-samarinda', 'Jasa pasang Starlink Samarinda'), ('/services/mobile-app-custom', 'Aplikasi mobile custom'),
           ('/services/web-custom', 'Aplikasi web custom'), ('/pengadaan', 'Pengadaan perangkat'),
           ('/blog/merencanakan-pembuatan-aplikasi', 'Merencanakan pembuatan aplikasi')],
)

AREA[('aplikasi', 'balikpapan')] = dict(
    title='Jasa Pembuatan Aplikasi Balikpapan: Software Custom | Altora',
    desc='Jasa pembuatan aplikasi Balikpapan: aplikasi web dan mobile untuk logistik, migas, dan kontraktor yang tetap jalan saat sinyal lemah. Tim di kantor pusat.',
    h1='Jasa pembuatan aplikasi Balikpapan untuk kantor dan tim lapangan',
    lead='Aplikasi web dan mobile untuk perusahaan jasa migas, logistik, kontraktor, dan instansi di Balikpapan: pelaporan lapangan, approval, monitoring armada, '
         'dan HRIS. Dikerjakan tim in-house di kantor pusat Altora, Jl. Soekarno Hatta, Muara Rapak, Balikpapan Utara.',
    facts_head='Ringkasan: jasa pembuatan aplikasi di Balikpapan',
    facts=[('Jenis aplikasi', 'Aplikasi mobile Android dan iOS untuk tim lapangan, aplikasi web dan dashboard untuk kantor, serta integrasi ke GPS dan sistem yang sudah ada'),
           ('Dikerjakan oleh', 'Tim in-house di kantor pusat Altora, 13 ahli, dari analisis sampai dukungan'),
           ('Kantor', 'Kantor pusat: Jl. Soekarno Hatta, Muara Rapak, Balikpapan Utara, Kota Balikpapan 76125'),
           ('Proyek terkait', 'Monitoring rute armada untuk operator logistik di Balikpapan (2024), HRIS mobile untuk Bukit Baiduri Energi (2024), '
                              'fleet management armada hauling tambang di Kaltim (2025)'),
           ('Sinyal lemah', 'Mode offline: data disimpan di HP lalu dikirim saat sinyal kembali'),
           ('Yang Anda terima', 'Aplikasi yang sudah diuji di lapangan, pelatihan, dokumentasi, kode sumber sesuai kontrak, dan berita acara'),
           ('Biaya', 'Tanpa daftar harga; penawaran tertulis setelah lingkup jelas')],
    proof_note='Monitoring rute armada untuk operator logistik di Balikpapan, HRIS mobile untuk Bukit Baiduri Energi, dan fleet management armada hauling '
               'untuk kontraktor tambang di Kalimantan Timur.',
    sections=[
        list_sec('Aplikasi mobile, web, atau software jadi?',
                 'Pilihannya bergantung pada dari mana data datang dan siapa yang memakainya.',
                 [('Aplikasi mobile', 'Bila data datang dari lapangan: check-in lokasi, foto bukti, dan tanda tangan, termasuk di site yang sinyalnya lemah.'),
                  ('Aplikasi web & dashboard', 'Bila pengajuan, approval, dan laporan diurus dari kantor. Rekap otomatis bisa diekspor ke Excel atau PDF.'),
                  ('Software jadi', 'Bila prosesnya umum. Untuk operasional lapangan tambang dan migas ada [Altora FieldOps](/aplikasi-pertambangan), dan untuk toko '
                                    'serta distributor ada [Altora Store](/aplikasi-toko); yang dibuat khusus hanya bagian yang unik.'),
                  ('Cukup website', 'Bila yang dibutuhkan profil perusahaan dan halaman layanan. Lihat [jasa pembuatan website Balikpapan](/jasa-pembuatan-website-balikpapan).')]),
        list_sec('Dari alur lapangan sampai aplikasi dipakai', '',
                 [('Pemetaan alur lapangan', 'Kami pelajari apa yang dicatat tim di lokasi, dari mana, dan di bagian mana sinyalnya lemah. Diskusi bisa di kantor pusat kami atau di kantor Anda.'),
                  ('Rancangan layar', 'Layar dirancang untuk dipakai di lapangan, lalu dituangkan di penawaran tertulis beserta jadwalnya.'),
                  ('Pengembangan & uji perangkat', 'Dikerjakan bertahap dengan demo berkala dan diuji di perangkat sebelum dibawa ke lapangan.'),
                  ('Uji coba lapangan', 'Aplikasi dicoba tim Anda di lokasi kerja sebelum dipakai penuh.'),
                  ('Rilis & pendampingan', 'Rilis ke Google Play dan App Store kami dampingi, pengguna dilatih, lalu kendala ditanggapi lewat WhatsApp dan akses jarak jauh, '
                                           'dengan kunjungan ke lokasi bila perlu.')],
                 ordered=True, sec_id='proses'),
        cards_sec('Yang diserahkan ke tim Anda', '',
                  [('Kode sumber dan data', 'Penyerahan kode sumber, kepemilikan data, dan akses server dicantumkan di kontrak sejak awal kerja sama.'),
                   ('Pelatihan di lokasi', 'Pengguna di kantor dan di lapangan dilatih memakai aplikasi; pelatihan bisa langsung di lokasi Anda.'),
                   ('Berita acara & pemeliharaan', 'Serah terima dicatat dalam berita acara; cakupan pemeliharaan, pembaruan, dan backup ditulis di kontrak.')]),
    ],
    office_head='Kantor pusat dan kunjungan di Balikpapan',
    office=['Kantor pusat Altora ada di Jl. Soekarno Hatta, Muara Rapak, Balikpapan Utara. Diskusi kebutuhan dan pelatihan bisa di kantor kami atau langsung di lokasi Anda, '
            'termasuk kawasan industri dan pergudangan, serta Penajam Paser Utara dan IKN sesuai jadwal. [Lihat peta kantor](/software-house-balikpapan#kantor).'],
    faq=[('Apakah ada jasa pembuatan aplikasi yang berkantor di Balikpapan?',
          'Ada. Kantor pusat Altora Indonesia di Jl. Soekarno Hatta, Muara Rapak, Balikpapan Utara. Kabari kami lewat WhatsApp untuk mengatur jadwal di kantor, '
          'atau minta tim kami datang ke kantor Anda.'),
         ('Bagaimana aplikasi bekerja kalau tim lapangan tidak dapat sinyal?',
          'Data disimpan dulu di HP, lalu dikirim ke server begitu terhubung, jadi pencatatan di site tidak berhenti saat sinyal hilang.'),
         ('Tim kami memakai Android dan iPhone. Apakah perlu dua aplikasi?',
          'Tidak selalu. Kami menyarankan pendekatan yang paling sesuai, termasuk satu basis kode untuk dua platform, dan mendampingi rilis ke Google Play dan App Store.'),
         ('Apakah aplikasi bisa membaca data GPS armada atau sistem yang sudah ada?',
          'Bisa. Untuk operator logistik di Balikpapan, data GPS armada distribusi kami baca untuk memantau rute dan membandingkannya dengan rencana. '
          'Aplikasi juga bisa tersambung ke aplikasi akuntansi, perangkat, atau API yang sudah berjalan.'),
         ('Siapa yang merawat aplikasi setelah dipakai?',
          'Tim yang sama yang membuatnya. Setelah serah terima kami melatih pengguna, lalu menanggapi kendala lewat WhatsApp di jam kerja dan akses jarak jauh, '
          'dengan kunjungan ke lokasi bila perlu. Cakupan pemeliharaan, pembaruan, dan backup ditulis di kontrak.'),
         ('Bagaimana biaya pembuatan aplikasi di Balikpapan dihitung?',
          'Dari lingkup pekerjaan, jumlah modul, dan integrasi yang dibutuhkan, misalnya ke data GPS armada atau aplikasi akuntansi. Daftar harga tidak kami pasang; '
          'penawaran tertulis kami kirim setelah lingkupnya jelas.')],
    links=[('/jual-starlink-balikpapan', 'Jasa pasang Starlink Balikpapan'), ('/services/mobile-app-custom', 'Aplikasi mobile custom'),
           ('/services/tracking', 'Tracking armada'), ('/pengadaan', 'Pengadaan perangkat'),
           ('/blog/kapan-software-custom', 'Kapan perlu software custom')],
)

AREA[('website', 'samarinda')] = dict(
    title='Jasa Pembuatan Website Samarinda: Company Profile | Altora',
    desc='Jasa pembuatan website Samarinda: company profile, website instansi dan kampus dengan CMS, serta landing page. Contoh nyata: website FEB dan Farmasi Unmul.',
    h1='Jasa pembuatan website Samarinda untuk usaha, instansi, dan kampus',
    lead='Website company profile, website instansi dan kampus, serta landing page untuk organisasi di Samarinda. Kami membuat website Fakultas Ekonomi dan Bisnis '
         'dan Fakultas Farmasi Universitas Mulawarman, yang isinya dikelola sendiri oleh tim fakultas lewat CMS. Dikerjakan tim in-house dari kantor cabang di Palaran.',
    facts_head='Ringkasan: jasa pembuatan website di Samarinda',
    facts=[('Jenis website', 'Company profile, website instansi dan kampus, dan landing page, dengan CMS supaya isi bisa diperbarui sendiri'),
           ('Contoh di Samarinda', 'Website dan sistem informasi FEB Unmul (feb.unmul.ac.id, 2024); website resmi Fakultas Farmasi Unmul (ff.unmul.ac.id, 2023)'),
           ('Kantor', 'Cabang Samarinda: Jl. Dayak ASB, Bukuan, Kec. Palaran, Kota Samarinda'),
           ('Yang Anda terima', 'Website dengan CMS, pelatihan pengelola isi, struktur SEO dasar, serta bantuan domain dan SSL'),
           ('Biaya', 'Tanpa daftar harga; penawaran tertulis setelah lingkup jelas. Diskusi awal gratis')],
    proof_note='Dua website fakultas Universitas Mulawarman di Samarinda, keduanya dikelola tim fakultas lewat CMS. Nama klien tertera di setiap kartu.',
    sections=[
        list_sec('Company profile, website instansi, atau aplikasi?', '',
                 [('Company profile', 'Untuk usaha yang ingin dikenal dan dihubungi: layanan, portofolio, dan kontak dijelaskan dengan jelas.'),
                  ('Website instansi atau kampus', 'Untuk berita, layanan publik, dan dokumen yang mudah dicari warga. Bila penulisnya banyak, isi bisa melewati alur '
                                                   'editorial di CMS, seperti di website FEB Unmul.'),
                  ('Landing page', 'Satu halaman fokus untuk promosi atau layanan tertentu. Untuk FEB dan Farmasi Unmul kami juga membuat landing page kedua fakultas.'),
                  ('Aplikasi', 'Bila pengguna perlu login, mengajukan, atau memproses data, misalnya sistem surat-menyurat kampus. '
                               'Lihat [jasa pembuatan aplikasi Samarinda](/jasa-pembuatan-aplikasi-samarinda).')]),
        list_sec('Cara kami membuat website Anda', '',
                 [('Audit & kata kunci', 'Website lama (bila ada) kami audit, lalu kami tentukan kata yang benar-benar dicari calon pengunjung Anda di Samarinda.'),
                  ('Struktur halaman & konten', 'Susunan halaman yang menjawab pertanyaan pengunjung secara berurutan.'),
                  ('Desain & pengembangan', 'Tampilan disesuaikan untuk layar HP, dengan CMS untuk berita, layanan, dan galeri.'),
                  ('Optimasi SEO & kecepatan', 'Judul, deskripsi, data terstruktur, dan sitemap dirapikan; gambar dioptimalkan supaya halaman cepat dibuka.'),
                  ('Peluncuran & pemantauan', 'Website didaftarkan ke Google, pengelola isi dilatih, lalu kunjungan dipantau.')],
                 ordered=True, sec_id='proses'),
        cards_sec('Yang Anda terima', '',
                  [('CMS dan pelatihan', 'Tim Anda bisa menambah berita, pengumuman, dan galeri sendiri tanpa menunggu developer.'),
                   ('Fondasi SEO', 'Judul, deskripsi, data terstruktur, sitemap, dan halaman yang menyebut lokasi Anda.'),
                   ('Domain, SSL & perawatan', 'Kami bantu urus domain dan SSL, lalu merawat website secara berkala.')]),
    ],
    office_head='Kantor cabang Samarinda',
    office=['Diskusi isi dan pelatihan pengelola website bisa di kantor cabang kami di Jl. Dayak ASB, Bukuan, Kec. Palaran, atau di kantor Anda. '
            'Kabari kami lewat WhatsApp sebelum datang. [Lihat peta kantor](/software-house-samarinda#kantor).'],
    faq=[('Website apa saja yang sudah Altora buat di Samarinda?',
          'Website dan sistem informasi Fakultas Ekonomi dan Bisnis Universitas Mulawarman (2024) serta website resmi Fakultas Farmasi Universitas Mulawarman (2023). '
          'Pada 2025 kami juga membuat landing page untuk kedua fakultas tersebut.'),
         ('Apakah staf kami bisa menulis berita dan pengumuman sendiri?',
          'Bisa. Website dilengkapi CMS, dan bila penulisnya banyak, isi bisa melewati alur editorial di CMS, seperti di website FEB Unmul. '
          'Pengelola isi kami latih saat serah terima.'),
         ('Bisakah website dan aplikasi dikerjakan sekaligus?',
          'Bisa. Untuk dua fakultas Universitas Mulawarman, kami memperbarui sistem surat-menyurat dan administrasi internal sekaligus membuat landing page kedua fakultas.'),
         ('Apakah website akan muncul saat orang di Samarinda mencari di Google?',
          'Website kami susun dengan judul, deskripsi, data terstruktur, sitemap, dan halaman yang menyebut lokasi Anda, lalu kami daftarkan ke Google. '
          'Peringkat terbentuk bertahap tergantung persaingan dan isi, jadi kami tidak menjanjikan peringkat tertentu.'),
         ('Di mana kami bisa bertemu tim pembuat website di Samarinda?',
          'Di kantor cabang Altora, Jl. Dayak ASB, Bukuan, Kec. Palaran. Kabari kami lewat WhatsApp sebelum datang, atau minta tim kami yang datang ke kantor Anda.'),
         ('Berapa biaya pembuatan website di Samarinda?',
          'Biaya bergantung pada lingkup pekerjaan, jadi kami tidak memasang daftar harga di situs. Ceritakan kebutuhan website Anda lewat WhatsApp; '
          'setelah lingkupnya jelas, kami kirim penawaran tertulis. Diskusi awal gratis.')],
    links=[('/jual-starlink-samarinda', 'Jasa pasang Starlink Samarinda'), ('/services/seo', 'Layanan SEO'),
           ('/portofolio/website-feb-unmul', 'Website FEB Unmul'), ('/blog/website-company-profile-prospek', 'Website company profile yang mendatangkan prospek')],
)

AREA[('website', 'balikpapan')] = dict(
    title='Jasa Pembuatan Website Balikpapan: Company Profile | Altora',
    desc='Jasa pembuatan website Balikpapan: company profile untuk perusahaan jasa, kontraktor, dan logistik, dengan CMS dan SEO lokal. Tim in-house di kantor pusat.',
    h1='Jasa pembuatan website Balikpapan untuk perusahaan jasa dan kontraktor',
    lead='Website company profile, landing page, dan website instansi untuk perusahaan jasa migas, logistik, kontraktor, dan usaha di Balikpapan. Disusun supaya '
         'calon klien cepat menemukan layanan, bukti kerja, dan kontak Anda, lalu bisa diperbarui sendiri lewat CMS. Dikerjakan tim in-house di kantor pusat Altora, Balikpapan Utara.',
    facts_head='Ringkasan: jasa pembuatan website di Balikpapan',
    facts=[('Jenis website', 'Company profile, landing page, dan website instansi, dengan CMS dan SEO lokal'),
           ('Untuk', 'Perusahaan jasa migas, logistik, kontraktor, perkantoran, sekolah, klinik, dan UMKM'),
           ('Kantor', 'Kantor pusat: Jl. Soekarno Hatta, Muara Rapak, Balikpapan Utara, Kota Balikpapan 76125'),
           ('Yang Anda terima', 'Website dengan CMS, pelatihan pengelola isi, struktur SEO dasar, analitik pengunjung, serta bantuan domain dan SSL'),
           ('Biaya', 'Tanpa daftar harga; penawaran tertulis setelah lingkup jelas')],
    proof_note='Contoh website yang kami kerjakan di Kalimantan Timur, untuk dua fakultas Universitas Mulawarman di Samarinda. Nama klien tertera di setiap kartu.',
    sections=[
        cards_sec('Isi company profile yang dicari calon klien',
                  'Calon klien perusahaan dan instansi ingin cepat tahu solusi Anda, bukti pengalaman, dan cara menghubungi. '
                  'Ringkasan dari panduan company profile kami:',
                  [('Halaman per lini jasa', 'Setiap jasa punya halaman sendiri berisi ruang lingkup, proses, dan jenis industri yang pernah dilayani.'),
                   ('Bukti kerja nyata', 'Dokumentasi proyek dan wilayah kerja, bukan foto stok, supaya klaim pengalaman bisa diperiksa.'),
                   ('Kontak dan satu ajakan utama', 'Alamat kantor, telepon, WhatsApp, dan formulir singkat, dengan satu tombol utama untuk konsultasi.')],
                  note='Selengkapnya di panduan [website company profile yang mendatangkan prospek](/blog/website-company-profile-prospek).'),
        list_sec('Cukup website, atau perlu aplikasi?', '',
                 [('Company profile', 'Bila tujuannya dipercaya dan dihubungi calon klien, mitra, dan instansi.'),
                  ('Landing page', 'Untuk satu layanan atau promosi tertentu, dengan satu ajakan utama.'),
                  ('Website dan aplikasi stok', 'Untuk toko dan distributor: website agar ditemukan di Google, ditambah aplikasi stok dan penjualan seperti [Altora Store](/aplikasi-toko).'),
                  ('Aplikasi', 'Bila pengguna perlu login, mengajukan, atau mengisi laporan lapangan. Lihat [jasa pembuatan aplikasi Balikpapan](/jasa-pembuatan-aplikasi-balikpapan).')]),
        list_sec('Cara kami membuat website perusahaan Anda', '',
                 [('Audit & kata kunci', 'Website lama kami audit, lalu kami tentukan kata yang benar-benar dicari calon klien Anda di Balikpapan.'),
                  ('Struktur halaman', 'Beranda, satu halaman untuk setiap lini jasa, tentang perusahaan, portofolio, dan kontak.'),
                  ('Desain & pengembangan', 'Tampilan dirancang untuk layar HP dan dilengkapi CMS.'),
                  ('SEO & kecepatan', 'Judul, deskripsi, data terstruktur, sitemap, dan gambar yang dioptimalkan.'),
                  ('Peluncuran & laporan', 'Website didaftarkan ke Google dan pengelola isi dilatih, lalu kami ukur dari mana pengunjung datang dan tombol apa yang mereka klik.')],
                 ordered=True, sec_id='proses'),
    ],
    office_head='Kantor pusat di Balikpapan Utara',
    office=['Kantor pusat Altora ada di Jl. Soekarno Hatta, Muara Rapak, Balikpapan Utara. Diskusi isi website dan pelatihan pengelola bisa di kantor kami atau di kantor Anda; '
            'kabari kami lewat WhatsApp untuk mengatur jadwal. [Lihat peta kantor](/software-house-balikpapan#kantor).'],
    faq=[('Apa yang sebaiknya ada di website company profile perusahaan jasa?',
          'Halaman untuk setiap lini jasa, bukti kerja nyata seperti dokumentasi proyek dan wilayah kerja, alamat kantor dan kontak yang mudah ditemukan, '
          'serta satu tombol utama untuk konsultasi. Hindari foto stok yang tampak tidak nyata.'),
         ('Bisakah tim kami memperbarui website sendiri setelah serah terima?',
          'Bisa. Website dilengkapi CMS untuk berita, layanan, dan galeri, dan pengelola isi kami latih saat serah terima.'),
         ('Website perusahaan kami sudah ada, tapi jarang mendatangkan kontak. Apa yang bisa diperbaiki?',
          'Kami audit dulu struktur halaman, kecepatan, isi, dan jalur kontaknya. Dari situ kami putuskan apakah cukup diperbaiki atau perlu dibuat ulang.'),
         ('Apa yang perlu kami siapkan supaya website cepat selesai?',
          'Bahan isi seperti teks layanan dan foto proyek asli. Lama pengerjaan bergantung pada jumlah halaman dan kesiapan bahan ini, dan jadwalnya kami tulis di penawaran.'),
         ('Siapa yang mengurus domain, hosting, dan SSL?',
          'Kami bantu mengurus domain, hosting, dan SSL, lalu merawat website secara berkala sesuai kesepakatan.'),
         ('Berapa biaya pembuatan website company profile di Balikpapan?',
          'Tergantung lingkup pekerjaan, jadi daftar harga tidak kami pasang. Kirim gambaran kebutuhan lewat WhatsApp; setelah lingkupnya jelas, penawaran tertulis kami kirim.')],
    links=[('/jual-starlink-balikpapan', 'Jasa pasang Starlink Balikpapan'), ('/services/seo', 'Layanan SEO'),
           ('/aplikasi-toko', 'Altora Store untuk toko')],
)


# ══════════════════════════════════════════════════════════════════════════════════════════════
# Jasa pasang Starlink Samarinda / Balikpapan (build_kaltim_hw.starlink_page). Disclaimer bukan-mitra-resmi tetap dari generator
# (baris 'Status' di ringkasan + catatan di section kantor) dan diulang di FAQ.
# ══════════════════════════════════════════════════════════════════════════════════════════════
STARLINK_LOCAL = {}

STARLINK_LOCAL['samarinda'] = dict(
    # 16 Des 2026: kata yang dipakai orang bertanya ke asisten AI ('jasa instalasi Starlink Samarinda', 'teknisi pasang Starlink', 'di mana')
    title='Jasa Instalasi Starlink Samarinda & Jual Kit | Altora',
    desc='Jasa instalasi Starlink Samarinda dari cabang Palaran: survei titik, mounting, grounding, dan Wi-Fi untuk rumah, kantor, serta kapal Mahakam. Khusus Kaltim.',
    h1='Jasa instalasi dan pasang Starlink Samarinda untuk rumah, kantor, dan kapal Mahakam',
    eyebrow='Jasa pasang Starlink · Samarinda · Kalimantan Timur',
    lead='Teknisi Altora dari kantor cabang Samarinda di Palaran mengerjakan instalasi Starlink untuk rumah dan ruko di pinggiran kota yang belum terjangkau fiber, kantor yang butuh '
         'internet cadangan, serta kapal dan tongkang di Sungai Mahakam. Pemasangan dimulai dari survei titik, lalu dudukan dan grounding, sampai Wi-Fi menyala di titik kerja.',
    # paragraf jawaban langsung di atas ringkasan (build_kaltim_hw.starlink_page menyusunnya dengan alamat & telepon dari site_data)
    answer_work='survei titik, pemasangan dudukan dan grounding, serta pengaturan Wi-Fi di rumah, kantor, dan kapal',
    layanan='Jasa pasang Starlink: survei titik, mounting, grounding, Wi-Fi, failover dual-WAN, dan daya surya. Kit Starlink juga bisa dibeli saja, tanpa pemasangan',
    untuk='Rumah dan ruko di pinggiran kota, kantor, serta kapal dan tongkang di Sungai Mahakam',
    sections=[
        cards_sec('Starlink di kapal dan tongkang Sungai Mahakam',
                  'Di kapal, dudukan harus tahan getaran dan dayanya diambil dari kapal sendiri. Tipe kit kami tentukan setelah melihat kapalnya.',
                  [('Starlink Mini untuk kapal kecil', 'Wi-Fi sudah terintegrasi di antena dan dayanya DC, bisa dari aki. Ringkas untuk perahu dan kapal operasional.'),
                   ('Performance untuk pemasangan permanen', 'Gen 2 dipasang permanen dengan wedge mount; Gen 3 dibuat untuk angin kencang, panas, getaran, '
                                                             'dan pemakaian sambil bergerak.'),
                   ('Dudukan, kabel, dan daya kapal', 'Dudukan permanen, kabel yang dirapikan, dan daya dari aki kapal, lalu Wi-Fi diatur dan koneksi diuji bersama Anda.')],
                  note='Pekerjaan terkait yang sudah kami kerjakan: pemasangan GPS tracker untuk armada logistik tambang di Kalimantan Timur dan radio marine VHF untuk transportasi perairan di Sungai Mahakam, '
                       'termasuk uji sinyal dan serah terima ke tim operasional ([lihat proyeknya](/portofolio/fleet-radio-kapal)). '
                       'Untuk armada kapal dan tongkang, lihat juga [Starlink kapal dan tongkang](/starlink-kapal-tongkang).',
                  sec_id='kapal'),
    ],
    dos_head='Yang termasuk jasa instalasi Starlink di Samarinda',
    steps_head='Cara pesan jasa pasang Starlink di Samarinda',
    office_extra='Dari cabang ini tim pemasang juga berangkat ke daerah lain di Kalimantan Timur sesuai jadwal, misalnya Kutai Kartanegara, Bontang, dan Mahakam Ulu.',
    faq=[('Apakah Altora agen atau mitra resmi Starlink di Samarinda?',
          'Bukan. Altora bukan agen atau mitra resmi Starlink. Kami bekerja sebagai pemasang dan integrator: membantu pengadaan kit, survei titik, pemasangan dudukan '
          'dan grounding, sampai Wi-Fi tersambung ke jaringan Anda. Starlink adalah merek dagang SpaceX.'),
         ('Rumah saya di pinggiran Samarinda belum terjangkau fiber. Kit mana yang cocok?',
          'Biasanya kit Standard untuk rumah dan kantor kecil, atau Mini bila kit sering dibawa berpindah. Tipe pastinya kami tentukan setelah survei, '
          'karena pohon dan bangunan di sekitar rumah bisa menghalangi pandangan antena ke langit.'),
         ('Apakah bisa membeli kit Starlink saja di Samarinda, tanpa pemasangan?',
          'Bisa. Kit bisa dibeli saja, atau sekaligus dengan survei, pemasangan, dan pengaturan Wi-Fi oleh tim kami. Aktivasi dan pilihan langganan kami bahas saat konsultasi.'),
         ('Berapa biaya jasa pasang Starlink di Samarinda?',
          'Kami tidak memasang daftar harga karena dudukan, kabel, Wi-Fi, dan kebutuhan daya berbeda di tiap lokasi dan tiap kapal. Kirim titik lokasi, jenis bangunan '
          'atau kapal, dan jumlah pengguna lewat WhatsApp; kami balas dengan penawaran tertulis.'),
         ('Di mana jasa instalasi Starlink di Samarinda?',
          f"Di kantor cabang Altora Indonesia, {with_city(_OFC['samarinda'])}. Dari cabang ini teknisi pasang Starlink datang ke lokasi Anda untuk survei dan pemasangan; "
          f'jadwalnya kami sepakati lewat WhatsApp atau telepon {PHONE_DISPLAY}. Tim yang sama juga memasang di daerah lain di Kalimantan Timur sesuai jadwal, '
          'misalnya Kutai Kartanegara, Bontang, dan Mahakam Ulu.'),
         ('Apakah kelurahan atau dinas di Samarinda bisa memesan lewat pengadaan instansi?',
          'Bisa. Kami menyiapkan penawaran, kontrak, invoice, dan berita acara serah terima sesuai administrasi instansi. Untuk perangkat lain, Pemerintah Kota Samarinda '
          'pernah mempercayakan pengadaan hardware dan komputer untuk 9 kelurahan kepada kami.')],
    links=[('/jasa-pembuatan-aplikasi-samarinda', 'Jasa pembuatan aplikasi Samarinda'), ('/jasa-pembuatan-website-samarinda', 'Jasa pembuatan website Samarinda'),
           ('/jasa-instalasi-jaringan-samarinda', 'Jasa instalasi jaringan Samarinda'), ('/rak-server-samarinda', 'Rak server Samarinda'),
           ('/portofolio/fleet-radio-kapal', 'Proyek GPS armada & radio kapal'), ('/area-layanan', 'Area layanan')],
)

STARLINK_LOCAL['balikpapan'] = dict(
    title='Jasa Pasang Starlink Balikpapan & Jual Kit | Altora',
    desc='Jasa pasang Starlink Balikpapan: internet cadangan kantor dan gudang dengan failover, Wi-Fi, dan grounding, juga di kapal dan tugboat. Jual kit, khusus Kaltim.',
    h1='Jasa pasang Starlink Balikpapan untuk kantor, gudang, dan kapal',
    eyebrow='Jasa pasang Starlink · Balikpapan · Kalimantan Timur',
    lead='Tim Altora dari kantor pusat di Balikpapan Utara mengerjakan instalasi Starlink sebagai jalur internet kedua untuk kantor dan gudang, di kapal pendukung dan tugboat '
         'di Teluk Balikpapan, serta di lokasi baru yang belum ada jaringan. Kami survei titik, memasang dudukan dan grounding, menyambungkan Starlink ke router, '
         'lalu menguji koneksinya bersama Anda.',
    answer_work='survei titik, pemasangan dudukan dan grounding, router failover dual-WAN, serta Wi-Fi di kantor, gudang, dan kapal',
    layanan='Jasa pasang Starlink: survei titik, mounting, grounding, router failover dual-WAN, Wi-Fi, dan daya surya. Kit Starlink juga bisa dibeli saja, tanpa pemasangan',
    untuk='Kantor dan gudang yang butuh internet cadangan, kapal pendukung dan tugboat, serta lokasi baru dan proyek',
    sections=[
        cards_sec('Starlink sebagai internet cadangan kantor dan gudang',
                  'Starlink dipasang sebagai jalur kedua di router dual-WAN, sehingga koneksi berpindah otomatis saat jalur utama terganggu.',
                  [('Router dual-WAN', 'Router Mikrotik dengan dua jalur internet: koneksi pindah otomatis saat salah satu jalur putus.'),
                   ('Kit Enterprise untuk lokasi tetap', 'Kabel 50 m dan bisa langsung disambung ke router atau jaringan kantor sendiri.'),
                   ('CCTV tetap merekam', 'Starlink dan CCTV bisa dipasang sekaligus; rekaman disimpan di NVR lokal sehingga tetap aman saat koneksi terganggu.')],
                  note='Sejak 2021 kami menangani pengadaan dan instalasi jaringan di Kota Balikpapan dan kawasan IKN. Untuk pekerjaan jaringan dan perangkat kantor, '
                       'lihat [jasa instalasi jaringan Balikpapan](/jasa-instalasi-jaringan-balikpapan), [rak server Balikpapan](/rak-server-balikpapan), '
                       'dan [jasa pasang CCTV Balikpapan](/jasa-pasang-cctv-balikpapan).',
                  sec_id='failover'),
        text_sec('Starlink di kapal pendukung dan tugboat',
                 ['Untuk kapal pendukung dan tugboat di Teluk Balikpapan, kit yang biasanya kami sarankan adalah Starlink Performance (Gen 2): dipasang permanen dengan '
                  'wedge mount, kabel 25 m, dan ethernet 5 m. Titik dudukan, jalur kabel, dan sumber daya di kapal kami cek dulu sebelum memasang. '
                  'Lihat juga [Starlink kapal dan tongkang](/starlink-kapal-tongkang).']),
    ],
    dos_head='Yang termasuk jasa pasang Starlink di Balikpapan',
    steps_head='Cara pesan jasa pasang Starlink di Balikpapan',
    office_extra='Dari kantor pusat ini tim pemasang juga melayani Penajam Paser Utara, IKN Nusantara, Paser, dan daerah lain di Kalimantan Timur sesuai jadwal.',
    faq=[('Kalau bukan mitra resmi Starlink, apa peran Altora di Balikpapan?',
          'Kami pemasang dan integrator: menyiapkan kit, survei titik, memasang dudukan dan grounding, lalu menyambungkan Starlink ke router dan jaringan kantor Anda. '
          'Altora bukan mitra resmi Starlink; Starlink adalah merek dagang SpaceX.'),
         ('Bagaimana Starlink dipasang di tugboat atau kapal pendukung?',
          'Untuk instalasi permanen kami sarankan kit Performance (Gen 2) dengan wedge mount, kabel 25 m, dan ethernet 5 m. Titik dudukan, jalur kabel, dan sumber daya '
          'kami cek di kapal sebelum memasang, lalu Wi-Fi diatur dan koneksi diuji.'),
         ('Apakah CCTV kantor tetap merekam saat internet terganggu?',
          'Bisa diatur begitu. Starlink dan CCTV dapat dipasang sekaligus, dengan rekaman disimpan di NVR lokal sehingga tetap aman saat koneksi terganggu.'),
         ('Apa saja yang menentukan biaya pasang Starlink di kantor Balikpapan?',
          'Tipe kit, dudukan, panjang kabel, kebutuhan Wi-Fi dan daya, serta perlu tidaknya router failover dual-WAN. Kami tidak memasang daftar harga; '
          'setelah lokasi dan kebutuhan jelas, penawaran tertulis kami kirim lewat chat.'),
         ('Di mana jasa instalasi Starlink di Balikpapan?',
          f"Di kantor pusat Altora Indonesia, {with_city(_OFC['balikpapan-utara'])}. Dari kantor ini teknisi kami datang ke lokasi Anda untuk survei dan pemasangan; "
          f'jadwalnya kami sepakati lewat WhatsApp atau telepon {PHONE_DISPLAY}.'),
         ('Apakah gudang atau kantor proyek di Penajam Paser Utara dan IKN juga dilayani dari Balikpapan?',
          'Ya. Penajam Paser Utara, IKN Nusantara, dan Paser kami layani dari kantor pusat di Balikpapan Utara. Jadwal survei dan pemasangan kami sepakati lewat WhatsApp.'),
         ('Dokumen apa yang disiapkan untuk pengadaan kantor atau instansi?',
          'Penawaran tertulis, kontrak, invoice, dan berita acara serah terima. Untuk skema pengadaan tertentu, kami bahas dulu persyaratannya bersama tim Anda.')],
    links=[('/jasa-pembuatan-aplikasi-balikpapan', 'Jasa pembuatan aplikasi Balikpapan'), ('/jasa-pembuatan-website-balikpapan', 'Jasa pembuatan website Balikpapan'),
           ('/area-layanan', 'Area layanan')],   # tautan tahap 2a Balikpapan ada di catatan section failover
)

# Langkah ke-5 untuk halaman Starlink di atas (setelah 'Pemasangan & uji' bawaan generator).
STARLINK_STEP_HANDOVER = ('Serah terima & perawatan', 'Pelatihan singkat dan berita acara serah terima. Setelahnya, perawatan bisa lewat kunjungan berkala atau kontrak dengan SLA.')
