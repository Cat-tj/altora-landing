"""Isi khas kota grup LUAR untuk Tahap 2c (16 Des 2026). Sumber fakta kota: lihat SUMBER. Klaim tentang Altora: lihat CATATAN_KLAIM.

Grup LUAR = kota di luar Kalimantan Timur yang halamannya diindeks: banjarmasin, palangka-raya, barito-utara, pontianak, tarakan
(Kalimantan lain, layanan jarak jauh) dan bekasi (cabang Altora). Halaman per kota: software-house, aplikasi, website, seo.

Aturan yang dipegang di seluruh teks:
- Di luar Kaltim tidak ada kantor, tim, atau kunjungan rutin. Pengerjaan jarak jauh dari kantor pusat Balikpapan; pertemuan langsung
  hanya "bisa dijadwalkan bila diperlukan" (build_area.py:43). Bekasi punya cabang untuk seluruh Jabodetabek: diskusi, demo, dan
  pelatihan tatap muka di lokasi klien, diatur lewat WhatsApp; kantor cabang tidak menerima kunjungan tamu; pengembangan oleh tim inti
  di Kaltim (keputusan pemilik 16 Des 2026).
- Perangkat di luar Kaltim (keputusan pemilik 16 Des 2026): perangkat selain kit Starlink bisa dikirim, pemasangan di lokasi dibahas
  per proyek, kit Starlink khusus Kalimantan Timur (rujukan: /pengadaan, scripts/build_pengadaan.py).
- Proyek Kaltim hanya contoh jenis pekerjaan, dengan nama klien dan lokasi aslinya; tidak pernah disiratkan dikerjakan di kota ini.
- Jam meeting online 09.00-22.00 WITA (build_meeting.py:13/49/61); WIB = WITA - 1 jam (Keppres 41/1987, lihat SUMBER).
- FAQ dipilih supaya tidak mengulang topik FAQ bawaan halaman yang sama (build_local.py:504-507/528-530, build_area.py:128-165/238).
- Teks bagian boleh memuat <a href="/..."> ke URL yang ada di sitemap.xml; lead dan FAQ teks biasa (FAQ juga masuk JSON-LD).
"""

KOTA = {
    # ─────────────────────────────────────────────────────────────────────────────────────────────
    'pontianak': dict(
        fakta=[
            ('Pontianak adalah ibu kota Provinsi Kalimantan Barat sekaligus pusat pemerintahan dan perekonomiannya; kota ini berawal sebagai '
             'pelabuhan perdagangan.',
             'https://id.wikipedia.org/wiki/Kota_Pontianak'),
            ('Pontianak dilalui garis khatulistiwa dan terletak di delta Sungai Kapuas, di titik temu dengan Sungai Landak.',
             'https://id.wikipedia.org/wiki/Kota_Pontianak'),
            ('Kalimantan Barat masuk wilayah Waktu Indonesia Barat (WIB) sejak 1 Januari 1988, sedangkan Kalimantan Timur memakai WITA.',
             'https://peraturan.bpk.go.id/Download/54711/KEPPRES%20NO%2041%20TH%201987.pdf'),
        ],
        halaman={
            'software-house': dict(
                lead='Software house untuk Pontianak yang bekerja dari jarak jauh: Altora berkantor pusat di Balikpapan, tidak punya kantor di '
                     'Kalimantan Barat, dan mengerjakan aplikasi serta website untuk klien di sini lewat video call, demo berkala, dan serah terima online.',
                bagian=[
                    ('Selisih satu jam antara Pontianak dan Balikpapan',
                     'Pontianak memakai WIB, sedangkan kantor pusat kami di Balikpapan memakai WITA yang satu jam lebih awal. Slot meeting online '
                     'kami tersedia Senin–Jumat pukul 09.00–22.00 WITA, artinya 08.00–21.00 di Pontianak, di luar akhir pekan dan tanggal merah. '
                     'Setiap sesi berlangsung 60 menit, dan link meeting dikirim setelah jadwal disetujui. Selisih ini kecil, tetapi tetap kami '
                     'sepakati di awal proyek: jam demo, jam dukungan yang berlaku, dan jalur kontak saat ada kendala. Jadwal bisa dipilih di '
                     '<a href="/jadwal-meeting">halaman jadwal meeting</a> atau diatur lewat WhatsApp.'),
                    ('Yang bisa diperiksa sebelum memilih vendor dari luar Kalbar',
                     'Karena kami tidak berkantor di Pontianak, keputusan Anda sebaiknya bersandar pada hal yang bisa diperiksa dari jauh. Minta '
                     'demo dari sistem yang paling dekat dengan kebutuhan Anda; kami menunjukkannya tanpa menampilkan data klien. Lihat sistem yang '
                     'sudah dipakai, misalnya <a href="/portofolio/hris-mobile-payroll">HRIS mobile untuk Bukit Baiduri Energi</a> di Kalimantan Timur. '
                     'Tanyakan siapa satu kontak yang bertanggung jawab atas proyek dan bagaimana keputusan rapat dicatat. Kepemilikan kode sumber, '
                     'data, dan akses server kami tulis di kontrak sebelum pekerjaan dimulai. Daftar pertanyaan lengkapnya ada di panduan '
                     '<a href="/blog/cara-memilih-software-house-samarinda-balikpapan">cara memilih software house</a>.'),
                    ('Kebutuhan di ibu kota Kalimantan Barat',
                     'Sebagai ibu kota provinsi, Pontianak menjadi pusat pemerintahan Kalimantan Barat, dan kota ini tumbuh dari pelabuhan dagang '
                     'di delta Sungai Kapuas. Kebutuhan yang umum di sini ada tiga: website resmi dan aplikasi layanan untuk instansi, sistem '
                     'penjualan dan stok antar cabang untuk usaha dagang, serta laporan kebun dan absensi pekerja untuk perkebunan. Ketiganya bisa '
                     'dimulai dari satu bagian yang mendesak, lalu diperluas setelah dipakai. Contoh kebutuhan sejenis ada di halaman '
                     '<a href="/industri/pemerintahan">instansi pemerintah</a> dan <a href="/industri/korporasi">perusahaan</a>.'),
                ],
                faq=[
                    ('Bagaimana kontrak dan serah terima berjalan kalau Altora tidak punya kantor di Kalimantan Barat?',
                     'Penawaran, kontrak, invoice, dan berita acara serah terima kami siapkan sesuai kebutuhan administrasi perusahaan atau instansi '
                     'Anda. Serah terima, pelatihan pengguna, dan dukungan berjalan online, sedangkan pertemuan langsung bisa dijadwalkan bila memang diperlukan.'),
                    ('Apakah Altora bisa sekalian memasang CCTV atau jaringan kantor kami di Pontianak?',
                     'Pemasangan di lokasi kami bahas per proyek. Perangkatnya, seperti kamera CCTV dan perangkat jaringan, bisa kami kirim ke '
                     'Pontianak; yang khusus Kalimantan Timur hanya kit Starlink. Software, aplikasi, website, dan SEO untuk Pontianak kami kerjakan '
                     'dari jarak jauh.'),
                    ('Bisakah aplikasi, website, dan SEO untuk usaha kami di Pontianak ditangani dalam satu proyek?',
                     'Bisa. Ketiganya dikerjakan tim yang sama, dengan satu kontak yang bertanggung jawab di pihak kami. Pengerjaannya bisa bertahap, '
                     'misalnya website lebih dulu, lalu aplikasi internal, dan SEO berjalan setelah website tayang, dengan jadwal tiap tahap tertulis di penawaran.'),
                ],
            ),
            'aplikasi': dict(
                lead='Jasa pembuatan aplikasi untuk perusahaan dan instansi di Pontianak: aplikasi web dan Android untuk penjualan antar cabang, laporan '
                     'kebun, dan layanan publik, dibuat mengikuti proses kerja Anda dan dikerjakan jarak jauh dari Balikpapan.',
                bagian=[
                    ('Laporan kebun yang tetap bisa diisi tanpa sinyal',
                     'Bila petugas kebun bekerja di blok yang sinyalnya putus-sambung, aplikasi Android dapat dirancang menyimpan data di HP lebih '
                     'dulu, lalu mengirimnya ke server begitu terhubung. Setiap laporan membawa foto bukti, titik lokasi, dan jam pengisian, sehingga '
                     'kantor di Pontianak menerima data yang bisa diperiksa, bukan rekap ulang dari kertas. Absensi GPS pekerja bisa digabung di '
                     'aplikasi yang sama, dan rekapnya diekspor ke Excel atau PDF untuk pimpinan. Kami pelajari dulu siapa mengisi apa di lapangan '
                     'sebelum layar dirancang, supaya formulirnya tidak lebih panjang dari yang benar-benar dipakai.'),
                    ('Penjualan dan stok untuk usaha dagang dengan cabang',
                     'Untuk distributor yang gudangnya di Pontianak dan cabangnya di kabupaten lain, masalah yang sering muncul adalah stok di sistem '
                     'tidak cocok dengan barang di rak, dan laporan cabang datang terlambat. Aplikasi web bisa mencatat stok per lokasi, pesanan '
                     'cabang, dan surat jalan, dengan hak akses per peran sehingga cabang hanya mengubah datanya sendiri. Bila alur Anda umum, '
                     '<a href="/aplikasi-toko">Altora Store</a> sudah mencakup stok, PO pembeli, invoice, dan surat jalan; kami bantu menilai '
                     'apakah itu cukup sebelum Anda memutuskan membuat yang baru.'),
                ],
                faq=[
                    ('Bagaimana tim kami di Pontianak mencoba aplikasi sebelum dipakai penuh?',
                     'Setiap tahap kami pasang di server uji dan tunjukkan dalam demo online, lalu tim Anda mencobanya dari browser atau HP dan '
                     'memberi masukan untuk tahap berikutnya. Untuk sistem yang lebih besar, kami sarankan pilot 2–4 minggu dengan indikator yang '
                     'jelas sebelum diperluas.'),
                    ('Siapa yang mengurus rilis aplikasi Android perusahaan kami ke Google Play?',
                     'Kami mendampingi proses rilis ke Google Play, juga App Store bila dibutuhkan. Sebelum dirilis, aplikasi diuji di perangkat dan '
                     'dicoba di lapangan oleh sebagian pengguna di Pontianak, supaya kendala di HP yang benar-benar dipakai tim Anda ketahuan lebih dulu.'),
                    ('Apakah aplikasi kebun bisa merekap hasil per blok dan per mandor?',
                     'Bisa dirancang begitu. Setiap isian membawa blok, nama petugas, dan tanggal, sehingga rekap per blok atau per mandor tersedia di '
                     'kantor tanpa menyalin ulang. Struktur datanya kami sepakati bersama tim kebun sebelum layar dibuat.'),
                ],
            ),
            'website': dict(
                lead='Jasa pembuatan website di Pontianak untuk instansi, usaha dagang, dan lembaga: website resmi, company profile, dan landing page '
                     'dengan CMS, dikerjakan jarak jauh dan diserahkan bersama pelatihan pengelola isi secara online.',
                bagian=[
                    ('Website resmi untuk instansi di ibu kota provinsi',
                     'Sebagai pusat pemerintahan Kalimantan Barat, Pontianak menjadi tempat banyak kantor instansi yang membutuhkan website resmi: '
                     'berita, layanan publik, dan dokumen yang mudah dicari warga. Bila penulisnya banyak, isi bisa melewati alur tulis, tinjau, lalu '
                     'terbitkan di CMS, seperti pada <a href="/portofolio/website-feb-unmul">website Fakultas Ekonomi dan Bisnis Universitas Mulawarman</a> '
                     'di Samarinda. Untuk pengadaan instansi, penawaran, kontrak, invoice, dan berita acara serah terima kami siapkan; skema '
                     'pengadaan tertentu kami bahas dulu persyaratannya bersama tim Anda.'),
                    ('Company profile untuk usaha dagang dan jasa',
                     'Calon pembeli ingin cepat tahu apa yang Anda jual, wilayah mana yang dilayani, dan bagaimana menghubungi Anda. Kami susun satu '
                     'halaman untuk setiap lini usaha, bukti kerja yang asli, dan satu tombol utama ke WhatsApp. Usaha yang mengirim barang dari '
                     'Pontianak ke kabupaten lain di Kalimantan Barat sebaiknya menulis wilayah pengirimannya dengan jelas, karena itulah yang '
                     'ditanyakan pembeli. Panduannya ada di <a href="/blog/website-company-profile-prospek">website company profile yang mendatangkan prospek</a>.'),
                    ('Dari bahan isi sampai tayang',
                     'Teks, logo, dan foto dikirim lewat chat atau email. Struktur halaman dan desain kami tunjukkan di server uji, lalu masukan dibahas '
                     'lewat video call pada jam yang disepakati dalam WIB, dan setiap masukan dicatat tertulis supaya tidak ada yang terlewat. Setelah '
                     'website tayang, pengelola isi dilatih online, website didaftarkan ke Google, serta domain dan SSL kami bantu urus. Perawatan '
                     'berkala sesudahnya berjalan sesuai kesepakatan.'),
                ],
                faq=[
                    ('Apakah website instansi di Pontianak bisa memuat halaman informasi publik dan dokumen unduhan?',
                     'Bisa. Halaman informasi publik dapat disusun per kategori, dan setiap dokumen diberi judul yang jelas supaya mudah ditemukan warga. '
                     'Dokumen baru diunggah sendiri oleh pengelola isi lewat CMS setelah dilatih.'),
                    ('Bisakah website mengarahkan pembeli ke toko marketplace yang sudah kami punya?',
                     'Bisa. Tautan ke toko marketplace dan nomor WhatsApp ditaruh di halaman produk dan kontak, sehingga pembeli memilih jalur yang biasa '
                     'mereka pakai. Website tetap menjadi tempat resmi yang menjelaskan usaha Anda di Pontianak dan wilayah pengirimannya.'),
                    ('Bagaimana website instansi kami dijaga setelah tayang?',
                     'Lewat perawatan berkala yang cakupannya ditulis di kontrak, termasuk pembaruan, backup, dan SSL yang tetap aktif. Akun pengelola '
                     'dibatasi sesuai peran, sehingga hanya orang yang ditunjuk instansi Anda di Pontianak yang bisa menerbitkan isi.'),
                ],
            ),
            'seo': dict(
                lead='Jasa SEO di Pontianak untuk usaha, lembaga, dan instansi yang ingin ditemukan warga Kalimantan Barat di Google: audit website, '
                     'riset kata kunci, perbaikan on-page, dan Profil Google Bisnis, dikerjakan jarak jauh dengan laporan berkala.',
                bagian=[
                    ('Kota, provinsi, atau nama kabupaten?',
                     'Calon pelanggan bisa mengetik Pontianak, Kalbar, atau nama kabupaten tempat mereka tinggal. Riset kata kunci memutuskan halaman '
                     'mana yang menargetkan kota dan mana yang menargetkan provinsi, berdasarkan istilah yang benar-benar dipakai pelanggan Anda. '
                     'Usaha yang melayani Pontianak dan kabupaten sekitarnya butuh halaman per wilayah yang isinya memang berbeda: layanan, waktu '
                     'pengiriman, atau kontak di tiap tempat. Menyalin satu halaman lalu menukar nama kotanya tidak menambah nilai bagi pembaca, '
                     'dan Google cenderung mengabaikan halaman semacam itu.'),
                    ('Profil Google Bisnis untuk pencarian di sekitar Anda',
                     'Pencarian seperti bengkel terdekat atau toko bangunan Pontianak sering dijawab Google lewat peta. Kami rapikan Profil Google '
                     'Bisnis Anda: kategori, jam buka, foto asli, serta nama, alamat, dan nomor telepon yang identik dengan yang tertulis di website. '
                     'Usaha yang mendatangi pelanggan tanpa membuka toko bisa memakai area layanan dan menyembunyikan alamatnya. Perbaikan di website '
                     'dan di profil kami kerjakan berurutan sesuai prioritas hasil audit.'),
                ],
                faq=[
                    ('Perlukah kami memberikan kata sandi akun Google agar Profil Google Bisnis usaha kami di Pontianak dikelola?',
                     'Tidak perlu. Pemilik profil cukup menambahkan kami sebagai pengelola lewat menu pengguna di Profil Google Bisnis. Akses itu bisa '
                     'dicabut kapan saja oleh pemilik, tanpa mengganti kata sandi akun Google Anda.'),
                    ('Apakah SEO bisa dimulai sebelum website baru usaha kami di Pontianak selesai?',
                     'Sebagian bisa. Profil Google Bisnis bisa dirapikan lebih dulu, dan hasil riset kata kunci dipakai sebagai dasar susunan halaman '
                     'website baru. Perbaikan on-page dikerjakan setelah halamannya ada, sehingga website tidak perlu dirombak lagi setelah tayang.'),
                    ('Bagaimana kami menilai apakah SEO di Pontianak berjalan?',
                     'Dari laporan berkala: pantauan peringkat untuk kata kunci yang disepakati, jumlah kunjungan, dan ringkasan tindakan berikutnya '
                     'dengan bahasa yang mudah dipahami. Setiap perubahan yang dikerjakan di website dan profil juga tercatat, sehingga perkembangan '
                     'bisa dikaitkan dengan pekerjaannya.'),
                ],
            ),
        },
    ),

    # ─────────────────────────────────────────────────────────────────────────────────────────────
    'palangka-raya': dict(
        fakta=[
            ('Palangka Raya adalah ibu kota Provinsi Kalimantan Tengah; pembangunan kotanya dimulai pada 1957.',
             'https://id.wikipedia.org/wiki/Kota_Palangka_Raya'),
            ('Kota ini dibelah Sungai Kahayan dan tercatat sebagai kota dengan wilayah terluas di Indonesia; sebagian wilayahnya masih berupa '
             'hutan, termasuk hutan lindung.',
             'https://id.wikipedia.org/wiki/Kota_Palangka_Raya'),
            ('Nama kota ditulis Palangka Raya, tetapi bentuk Palangkaraya juga dipakai, termasuk pada domain situs pemerintah kotanya.',
             'https://palangkaraya.go.id/'),
            ('Kalimantan Tengah masuk wilayah WIB sejak 1 Januari 1988, satu jam di belakang WITA yang dipakai Kalimantan Timur.',
             'https://peraturan.bpk.go.id/Download/54711/KEPPRES%20NO%2041%20TH%201987.pdf'),
        ],
        halaman={
            'software-house': dict(
                lead='Software house untuk Palangka Raya, dikerjakan jarak jauh dari kantor pusat kami di Balikpapan. Di provinsi yang sama, kami '
                     'membuat portal peta tematik dan dashboard pendidikan untuk Diskominfosandi Kabupaten Barito Utara.',
                bagian=[
                    ('Pengalaman dengan pemerintah daerah di Kalimantan Tengah',
                     'Sebagai ibu kota provinsi, Palangka Raya menjadi tempat banyak kantor instansi Kalimantan Tengah. Proyek instansi menuntut '
                     'dokumen yang tertib: penawaran, kontrak, invoice, dan berita acara serah terima kami siapkan sesuai kebutuhan administrasi, '
                     'dan skema pengadaan tertentu kami bahas dulu bersama tim Anda. Contoh pekerjaan kami di provinsi ini ada di Barito Utara: '
                     '<a href="/portofolio/pompy-batara">POMPy BATARA</a> (portal peta tematik) dan '
                     '<a href="/portofolio/dashboard-geospasial-dapodik">dashboard geospasial DAPODIK</a>, keduanya untuk Diskominfosandi. Kliennya ada di '
                     'Muara Teweh, bukan di Palangka Raya.'),
                    ('Satu jam lebih lambat dari Balikpapan',
                     'Sejak 1988 Kalimantan Tengah memakai WIB, sementara kantor kami memakai WITA. Rapat pukul 10.00 di Palangka Raya berarti pukul '
                     '11.00 di Balikpapan. Meeting online dengan tim kami bisa dipesan Senin sampai Jumat hingga pukul 22.00 WITA, atau 21.00 WIB, '
                     'dengan durasi 60 menit per sesi. Selain jam rapat, kami sepakati sejak awal jam dukungan yang berlaku dan jalur kontak bila '
                     'ada kendala. Satu kontak di tim kami bertanggung jawab atas proyek Anda, dan keputusan setiap rapat dicatat.'),
                ],
                faq=[
                    ('Apakah Altora pernah mengerjakan proyek untuk pemerintah daerah di Kalimantan Tengah?',
                     'Pernah, untuk Diskominfosandi Kabupaten Barito Utara: dashboard geospasial yang memetakan sekolah dari data DAPODIK dan '
                     'POMPy BATARA. Kliennya berada di Muara Teweh, dan pekerjaannya kami tangani dari kantor kami di Kalimantan Timur.'),
                    ('Bagaimana kampus di Palangka Raya bisa menilai hasil kerja Altora tanpa datang ke kantor kami?',
                     'Mulai dari sistem yang bisa dibuka publik, seperti website Fakultas Ekonomi dan Bisnis serta Fakultas Farmasi Universitas '
                     'Mulawarman. Ringkasan proyek lain ada di halaman portofolio kami, dan demo bisa diatur dari sistem yang paling dekat dengan kebutuhan kampus Anda.'),
                    ('Apa yang terjadi bila staf yang memegang proyek di dinas kami berganti?',
                     'Proyek tetap bisa dilanjutkan karena keputusan dan catatan rapat tersimpan, dokumentasi diserahkan saat serah terima, dan '
                     'kepemilikan kode sumber serta data tertulis di kontrak. Staf pengganti bisa dilatih secara online sesuai kesepakatan dukungan.'),
                ],
            ),
            'aplikasi': dict(
                lead='Jasa pembuatan aplikasi di Palangka Raya untuk dinas, kampus, dan usaha perkebunan: aplikasi web dan Android yang tetap bisa '
                     'dipakai di lokasi bersinyal lemah, dikerjakan jarak jauh dengan demo berkala di server uji.',
                bagian=[
                    ('Aplikasi lapangan untuk kota dengan wilayah terluas',
                     'Palangka Raya tercatat sebagai kota dengan wilayah terluas di Indonesia, dan sebagian wilayahnya masih berupa hutan. Petugas '
                     'dinas, penyuluh, atau pengawas kebun yang bekerja jauh dari pusat kota butuh aplikasi yang tidak berhenti saat sinyal hilang. '
                     'Dengan mode offline, isian, foto, dan titik lokasi tersimpan di perangkat petugas dan baru terkirim ketika sinyal kembali. '
                     'Di kantor, aplikasi web menampilkan data yang masuk untuk diverifikasi, disetujui, dan direkap otomatis ke Excel atau PDF.'),
                    ('Data per wilayah di atas peta',
                     'Untuk Diskominfosandi Kabupaten Barito Utara, kami memetakan sekolah dari data DAPODIK sehingga sebaran sekolah dan jumlah siswa '
                     'bisa dibaca per wilayah sebagai bahan perencanaan. Cara yang sama bisa dipakai instansi di Palangka Raya untuk data layanan per '
                     'kecamatan atau kelurahan: dari mana data diambil, siapa yang memperbaruinya, dan bagaimana pimpinan membacanya. Lihat '
                     '<a href="/portofolio/dashboard-geospasial-dapodik">dashboard geospasial DAPODIK</a> dan contoh kebutuhan '
                     '<a href="/industri/pemerintahan">instansi pemerintah</a>.'),
                ],
                faq=[
                    ('Dinas kami sudah memakai aplikasi lama. Apakah harus mulai dari nol?',
                     'Tidak. Kami cek dulu sistem yang berjalan, lalu memutuskan bersama tim Anda: diperbaiki, dikembangkan, atau dihubungkan ke aplikasi '
                     'baru lewat integrasi data. Dengan begitu petugas di Palangka Raya tidak mengetik ulang data yang sama di dua tempat.'),
                    ('Petugas kami lebih sering memakai HP Android. Perlukah aplikasi web juga?',
                     'Biasanya keduanya saling melengkapi: aplikasi Android untuk mencatat di lapangan, aplikasi web untuk verifikasi, approval, dan '
                     'laporan di kantor. Kombinasinya kami sarankan setelah memetakan siapa memakai apa dan dari mana data berasal.'),
                    ('Bisakah satu bidang di dinas kami memakai aplikasi lebih dulu sebelum bidang lain?',
                     'Bisa. Pekerjaan kami bagi menjadi tahap kecil yang bisa dicoba lebih awal. Satu bidang bisa menjadi tempat uji coba selama '
                     '2–4 minggu dengan ukuran keberhasilan yang disepakati, lalu aplikasi diperluas ke bidang lain setelah hasilnya dinilai bersama.'),
                ],
            ),
            'website': dict(
                lead='Jasa pembuatan website di Palangka Raya untuk dinas, kampus, sekolah, dan usaha: website resmi, company profile, dan '
                     'halaman pendaftaran yang isinya dikelola lewat CMS, dibuat dari Balikpapan sampai pengelola isi Anda terlatih.',
                bagian=[
                    ('Website kampus dan sekolah dengan banyak penulis',
                     'Di kampus dan sekolah, berita dan pengumuman biasanya datang dari banyak bagian: fakultas, program studi, dan bagian akademik. '
                     'Agar tetap rapi, setiap tulisan bisa diperiksa editor lebih dulu sebelum tayang. Alur editorial semacam ini ada di '
                     '<a href="/portofolio/website-feb-unmul">website FEB Universitas Mulawarman</a>, sedangkan '
                     '<a href="/portofolio/website-farmasi-unmul">website Fakultas Farmasi</a> di kampus yang sama diperbarui sendiri oleh tim '
                     'fakultas. Untuk penerimaan siswa atau mahasiswa baru, landing page terpisah membuat informasi pendaftaran mudah ditemukan.'),
                    ('Website dinas: dokumen dan layanan yang mudah dicari',
                     'Warga membuka website dinas untuk mencari persyaratan layanan, jadwal, atau dokumen, lebih dulu daripada profil pimpinan. Menu '
                     'kami susun berdasarkan layanan, setiap dokumen diberi judul yang jelas, dan halaman dirancang nyaman dibuka dari HP. Website '
                     'didaftarkan ke Google dengan judul, deskripsi, data terstruktur, dan sitemap yang rapi.'),
                ],
                faq=[
                    ('Bisakah berita dari setiap fakultas ditinjau dulu sebelum tayang di website kampus?',
                     'Bisa. CMS dapat diatur supaya penulis di tiap fakultas menyimpan tulisannya sebagai draf, lalu editor yang ditunjuk kampus '
                     'memeriksa dan menerbitkannya. Penulis dan editor dilatih secara online saat serah terima.'),
                    ('Siapa yang memegang akses hosting setelah website dinas kami selesai?',
                     'Kepemilikan dan akses server dituliskan di kontrak sebelum pekerjaan dimulai, jadi instansi Anda tahu persis apa yang diterima di '
                     'akhir proyek. Domain dan SSL kami bantu urus, lalu perawatan berkala berjalan sesuai kesepakatan.'),
                    ('Bisakah website dinas di Palangka Raya terhubung ke aplikasi layanan yang sudah ada?',
                     'Bisa. Cara sederhananya, website menautkan warga ke aplikasi tersebut dari halaman layanan terkait. Bila aplikasinya menyediakan '
                     'API, data tertentu seperti status layanan bisa ditampilkan langsung di website. Caranya kami putuskan setelah memeriksa sistemnya.'),
                ],
            ),
            'seo': dict(
                lead='Jasa SEO di Palangka Raya untuk usaha, kampus, dan instansi di Kalimantan Tengah: audit teknis, riset kata kunci, perbaikan '
                     'on-page, dan SEO lokal supaya halaman Anda muncul saat warga mencari layanan yang Anda berikan.',
                bagian=[
                    ('Palangka Raya atau Palangkaraya?',
                     'Nama kota ini muncul dalam dua bentuk: Palangka Raya sebagai ejaan resmi, dan Palangkaraya yang juga banyak dipakai, termasuk '
                     'pada alamat situs pemerintah kotanya. Riset kata kunci memeriksa bentuk mana yang lebih sering diketik calon pengunjung Anda '
                     'dan bagaimana hasil pencarian untuk keduanya. Isi utama tetap memakai ejaan resmi, sementara bentuk lain muncul wajar di tempat '
                     'yang relevan, tanpa mengulang kata kunci secara berlebihan.'),
                    ('Konten yang menjawab pertanyaan warga dan calon mahasiswa',
                     'Untuk kampus, pertanyaan yang penting biasanya soal program studi dan persyaratan pendaftaran; untuk dinas, persyaratan layanan '
                     'dan lokasi kantor. Kami pastikan setiap pertanyaan itu punya halaman yang jelas, dengan judul dan deskripsi yang memakai istilah '
                     'pencari, data terstruktur, serta tautan dari halaman yang sering dikunjungi. Perkembangannya kami pantau lewat laporan berkala '
                     'yang mudah dipahami. Lihat juga cakupan <a href="/services/seo">layanan SEO</a> kami.'),
                ],
                faq=[
                    ('Apakah SEO untuk website kampus di Palangka Raya berbeda dengan SEO untuk usaha?',
                     'Tujuannya berbeda. Website kampus perlu ditemukan saat calon mahasiswa mencari program studi dan informasi pendaftaran, sedangkan '
                     'usaha mengejar pencarian yang berujung permintaan penawaran atau kunjungan. Struktur halaman, pilihan kata kunci, dan isi laporan '
                     'kami sesuaikan dengan tujuan itu.'),
                    ('Apakah perbaikan SEO akan mengubah tampilan website instansi kami?',
                     'Tidak selalu. Banyak perbaikan terjadi di judul, deskripsi, heading, tautan internal, data terstruktur, dan kecepatan, tanpa '
                     'mengubah desain. Bila struktur menu perlu diubah, alasannya kami sampaikan dulu dan perubahan baru dikerjakan setelah disetujui tim Anda.'),
                    ('Bisakah SEO dikerjakan bila website kami dikelola tim TI internal di Palangka Raya?',
                     'Bisa. Hasil audit kami serahkan sebagai daftar perbaikan berurutan, lalu dikerjakan bersama: sebagian oleh kami lewat akses yang '
                     'diberikan, sebagian oleh tim TI Anda. Laporan berkala menunjukkan perbaikan mana yang sudah berjalan dan perkembangannya.'),
                ],
            ),
        },
    ),

    # ─────────────────────────────────────────────────────────────────────────────────────────────
    'barito-utara': dict(
        fakta=[
            ('Barito Utara adalah kabupaten di Provinsi Kalimantan Tengah dengan ibu kota Muara Teweh, terbagi dalam sembilan kecamatan.',
             'https://baritoutarakab.go.id/profil/selayang-pandang'),
            ('Wilayahnya berada di bagian hulu Daerah Aliran Sungai Barito; sungai berperan penting bagi kehidupan, perdagangan, dan transportasi.',
             'https://baritoutarakab.go.id/profil/selayang-pandang'),
            ('Kegiatan ekonominya antara lain kehutanan, pertambangan batu bara, serta perkebunan kelapa sawit dan karet.',
             'https://id.wikipedia.org/wiki/Kabupaten_Barito_Utara'),
            ('Seperti seluruh Kalimantan Tengah, Barito Utara memakai WIB, satu jam di belakang WITA.',
             'https://peraturan.bpk.go.id/Download/54711/KEPPRES%20NO%2041%20TH%201987.pdf'),
        ],
        halaman={
            'software-house': dict(
                lead='Software house untuk Barito Utara dengan proyek nyata di kabupaten ini: untuk Diskominfosandi Kabupaten Barito Utara kami membuat '
                     'dashboard geospasial DAPODIK dan portal peta tematik POMPy BATARA, dikerjakan dari kantor kami di Kalimantan Timur.',
                bagian=[
                    ('Dua proyek untuk Diskominfosandi Barito Utara',
                     'Kami membuat <a href="/portofolio/dashboard-geospasial-dapodik">dashboard geospasial DAPODIK</a> yang memetakan sekolah '
                     'dari data DAPODIK, sehingga sebaran sekolah, jumlah siswa, dan indikator lain bisa dibaca per wilayah sebagai bahan perencanaan '
                     'pendidikan. Kami juga membuat <a href="/portofolio/pompy-batara">POMPy BATARA</a>, portal peta tematik yang mengintegrasikan '
                     'data spasial dan tematik dari berbagai perangkat daerah dan terbuka untuk publik. Menurut pemberitaan ANTARA, Kabupaten Barito '
                     'Utara meraih Digital Innovation Award 2026 melalui POMPy BATARA.'),
                    ('Cara kerja dari Kalimantan Timur untuk Muara Teweh',
                     'Kami tidak punya kantor di Barito Utara. Kebutuhan dibahas lewat video call, hasil setiap tahap ditunjukkan di server uji, dan '
                     'keputusan rapat dicatat supaya tim di dinas tidak bergantung pada ingatan satu orang. Muara Teweh memakai WIB, satu jam di '
                     'belakang WITA di kantor kami, jadi jam demo dan jam dukungan yang berlaku kami sepakati sejak awal. Serah terima, pelatihan, dan '
                     'dukungan berjalan online; pertemuan langsung bisa dijadwalkan bila diperlukan.'),
                    ('Di luar pemerintah kabupaten',
                     'Selain perangkat daerah, Barito Utara punya kegiatan kehutanan, tambang batu bara, dan perkebunan kelapa sawit serta karet. Untuk '
                     'perusahaan di sektor ini kami mengerjakan bagian software: aplikasi pelaporan lapangan, absensi, dan dashboard yang dapat '
                     'dirancang tetap berjalan saat sinyal lemah. Untuk operasional tambang, <a href="/aplikasi-pertambangan">Altora FieldOps</a> sudah '
                     'memuat Permit to Work, JSA, dan pencatatan insiden. Perangkat seperti CCTV, GPS tracker, atau perangkat jaringan bisa '
                     'kami kirim ke Barito Utara, sedangkan pemasangan di lokasi kami bahas per proyek; kit Starlink tetap khusus Kalimantan Timur. '
                     'Daftar perangkatnya ada di <a href="/pengadaan">halaman pengadaan</a>.'),
                ],
                faq=[
                    ('Apakah POMPy BATARA dan dashboard DAPODIK Barito Utara dibuat oleh Altora?',
                     'Ya. Keduanya dikerjakan tim Altora untuk Diskominfosandi Kabupaten Barito Utara. Ringkasan tiap proyek ada di halaman portofolio '
                     'kami, termasuk tautan pemberitaan ANTARA tentang Digital Innovation Award 2026 yang diraih Kabupaten Barito Utara melalui POMPy BATARA.'),
                    ('Bisakah perangkat daerah lain di Barito Utara bekerja sama dengan cara yang sama?',
                     'Bisa. Skema pengadaan kami bahas dulu bersama tim Anda, lalu penawaran, kontrak, invoice, dan berita acara serah terima kami '
                     'siapkan. Pengerjaan berjalan jarak jauh dengan demo berkala, dan pertemuan langsung di Muara Teweh bisa dijadwalkan bila diperlukan.'),
                    ('Apakah Altora hanya menerima proyek pemerintah di Barito Utara?',
                     'Tidak. Selain perangkat daerah, kami membuat software untuk perusahaan, sekolah, dan usaha, misalnya aplikasi laporan lapangan '
                     'untuk kehutanan, tambang, atau perkebunan, serta website untuk usaha di Muara Teweh. Semuanya dikerjakan dari jarak jauh.'),
                ],
            ),
            'aplikasi': dict(
                lead='Jasa pembuatan aplikasi di Barito Utara untuk perangkat daerah, sekolah, dan perusahaan di hulu Sungai Barito: dashboard berbasis '
                     'peta, aplikasi pelaporan lapangan, dan sistem layanan yang dibangun dari data dan alur kerja Anda.',
                bagian=[
                    ('Data sembilan kecamatan dalam satu peta',
                     'Barito Utara terbagi dalam sembilan kecamatan, dan perencanaan daerah sering perlu membandingkan kondisi antarwilayah. Dashboard '
                     'geospasial DAPODIK yang kami buat untuk Diskominfosandi membaca sebaran sekolah dan jumlah siswa per wilayah. Data '
                     'bidang lain, seperti kesehatan atau infrastruktur, bisa disusun dengan cara yang sama lalu ditampilkan sebagai lapisan peta, '
                     'seperti portal <a href="/portofolio/pompy-batara">POMPy BATARA</a> yang menyatukan data dari berbagai perangkat daerah.'),
                    ('Aplikasi lapangan di hulu Barito',
                     'Sungai masih menjadi jalur penting bagi kehidupan dan transportasi di Barito Utara. Bila petugas atau pekerja mencatat di lokasi '
                     'yang jauh dari jaringan seluler, laporan tidak perlu ditunda: aplikasi menyimpannya lebih dulu dan mengirimkannya saat petugas '
                     'kembali ke area bersinyal. Di kantor, data itu masuk ke dashboard dan bisa diekspor ke Excel atau PDF. Bagi perusahaan tambang '
                     'dan perkebunan, alur yang sama bisa dipakai untuk laporan harian, absensi, dan pemeriksaan unit.'),
                ],
                faq=[
                    ('Bisakah data dari beberapa dinas di Barito Utara digabung dalam satu dashboard?',
                     'Bisa. POMPy BATARA adalah contohnya: portal ini mengintegrasikan data spasial dan tematik dari berbagai perangkat daerah Kabupaten '
                     'Barito Utara. Sebelum digabung, sumber, format, dan pemilik tiap data perlu dipetakan bersama dinas terkait.'),
                    ('Apakah aplikasi untuk sekolah di Barito Utara bisa memakai data DAPODIK yang sudah ada?',
                     'Dashboard geospasial yang kami buat untuk Diskominfosandi memang dibangun dari data DAPODIK. Untuk kebutuhan baru, kami '
                     'pelajari dulu data yang tersedia, siapa pemakainya, dan laporan apa yang diperlukan sebelum menentukan bentuk aplikasinya.'),
                    ('Bagaimana data kecamatan diperbarui supaya dashboard daerah tidak usang?',
                     'Setiap data perlu pemilik dan jadwal pembaruan yang jelas. Karena setiap perubahan tercatat, dashboard bisa menunjukkan kapan data '
                     'terakhir diperbarui dan oleh siapa. Pembagian tugas antara dinas dan kecamatan di Barito Utara kami sepakati sebelum dashboard dipakai.'),
                ],
            ),
            'website': dict(
                lead='Jasa pembuatan website di Barito Utara untuk perangkat daerah, sekolah, dan usaha di Muara Teweh: website resmi, portal informasi '
                     'publik, dan company profile yang isinya bisa diperbarui sendiri, dikerjakan jarak jauh dengan demo di server uji.',
                bagian=[
                    ('Informasi pembangunan yang bisa dibuka warga',
                     '<a href="/portofolio/pompy-batara">POMPy BATARA</a>, portal yang kami kerjakan untuk Diskominfosandi Kabupaten Barito Utara, '
                     'membuka informasi pembangunan dan membantu membaca data lapangan dalam konteks wilayah. Website resmi perangkat daerah bisa '
                     'melengkapi portal semacam ini: berita, layanan, dan dokumen ditulis di website, lalu ditautkan ke data di portal. Isi website '
                     'resmi dikelola lewat CMS dan bisa melewati alur tulis, tinjau, lalu terbitkan bila penulisnya banyak.'),
                    ('Website untuk sekolah dan usaha di Muara Teweh',
                     'Sekolah butuh tempat resmi untuk pengumuman, jadwal, dan informasi pendaftaran; usaha angkutan sungai, kontraktor, dan toko '
                     'butuh company profile yang menjelaskan layanan dan kontak. Isinya dikelola sendiri lewat CMS setelah pelatihan online. Halaman '
                     'dirancang ringan agar cepat dibuka di HP, dan alamat serta nomor kontak ditulis sama dengan Profil Google Bisnis supaya usaha '
                     'Anda mudah ditemukan saat orang mencari Muara Teweh.'),
                ],
                faq=[
                    ('Apa beda website resmi dinas dengan portal data seperti POMPy BATARA?',
                     'Website resmi memuat profil, berita, layanan, dan dokumen dinas. Portal data seperti POMPy BATARA menyajikan data spasial dan '
                     'tematik dari berbagai perangkat daerah dalam lapisan peta. Keduanya bisa saling menaut, sehingga warga bisa berpindah dari berita '
                     'ke data yang mendasarinya.'),
                    ('Halaman apa saja yang dibutuhkan website resmi perangkat daerah di Barito Utara?',
                     'Tergantung layanan yang dimiliki. Umumnya profil, berita, satu halaman untuk setiap layanan, dokumen, dan kontak. Daftar halaman '
                     'kami susun mulai dari layanan yang sering ditanyakan warga, lalu halaman lain ditambah bertahap.'),
                    ('Apakah website bisa tetap ringan dibuka dengan koneksi seluler yang lambat?',
                     'Bisa. Gambar dan skrip dioptimalkan, tampilan dirancang untuk layar HP lebih dulu, dan halaman tidak memuat elemen yang tidak '
                     'perlu. Untuk portal yang memuat peta, data yang berat sebaiknya dimuat bertahap sesuai area yang dibuka pengguna.'),
                ],
            ),
            'seo': dict(
                lead='Jasa SEO di Barito Utara untuk dinas, sekolah, dan usaha yang ingin ditemukan saat orang mencari Muara Teweh atau Barito Utara di '
                     'Google: audit website, perbaikan halaman, data terstruktur, dan Profil Google Bisnis, dikerjakan jarak jauh.',
                bagian=[
                    ('Muara Teweh, Barito Utara, atau Barut',
                     'Orang mencari dengan nama yang berbeda: nama kabupaten, nama ibu kotanya, atau singkatan Barut. Riset kata kunci memeriksa bentuk '
                     'mana yang dipakai calon pengunjung Anda, lalu judul, deskripsi, dan isi halaman disusun memakai istilah itu secara wajar. Untuk '
                     'usaha dengan tempat fisik di Muara Teweh, Profil Google Bisnis yang lengkap dan terverifikasi sama pentingnya dengan website, '
                     'karena pencarian di sekitar lokasi sering dijawab lewat peta.'),
                    ('Informasi pemerintah daerah yang mudah ditemukan',
                     'Halaman layanan dinas bisa sulit ditemukan bila judulnya memakai istilah internal, bukan kata yang diketik warga. Kami rapikan '
                     'judul dan ringkasan di awal halaman, beri nama yang jelas pada dokumen, tambahkan tautan antarhalaman, dan pastikan sitemap '
                     'terdaftar di Google. Urutan pengerjaannya ditentukan dari hasil audit, dimulai dari layanan yang paling banyak dicari warga. '
                     'Contoh kebutuhan lain ada di halaman <a href="/industri/pemerintahan">website dan aplikasi untuk instansi pemerintah</a>.'),
                ],
                faq=[
                    ('Kenapa usaha kami di Muara Teweh belum muncul di Google Maps?',
                     'Biasanya karena Profil Google Bisnis belum dibuat, belum diverifikasi, kategorinya kurang tepat, atau datanya berbeda dengan yang '
                     'tertulis di website. Kami periksa semua itu, lalu merapikannya bersama Anda.'),
                    ('Perlukah setiap kantor dinas di Barito Utara punya Profil Google Bisnis sendiri?',
                     'Kantor yang menerima warga di alamat sendiri dengan jam layanan sendiri sebaiknya punya profil masing-masing, supaya lokasi dan '
                     'jamnya tampil benar di peta. Data tiap profil kami samakan dengan halaman kontak di website resmi.'),
                    ('Dokumen dinas kami berupa hasil pindaian PDF. Apakah tetap bisa ditemukan di Google?',
                     'Bisa, tetapi terbatas, karena teks di dalam gambar pindaian sulit dibaca mesin pencari. Dokumen penting sebaiknya punya versi PDF '
                     'berteks atau ringkasan di halaman web, dengan judul yang jelas dan tautan dari halaman layanan terkait.'),
                ],
            ),
        },
    ),

    # ─────────────────────────────────────────────────────────────────────────────────────────────
    'banjarmasin': dict(
        fakta=[
            ('Banjarmasin terletak di tepi timur Sungai Barito dan dibelah Sungai Martapura; kota ini dijuluki Kota Seribu Sungai, dan sungainya '
             'berperan dalam perdagangan, transportasi, perikanan, dan pariwisata.',
             'https://id.wikipedia.org/wiki/Kota_Banjarmasin'),
            ('Banjarmasin menjadi ibu kota Kalimantan Selatan pada 1956–2022; menurut Pasal 4 UU Nomor 8 Tahun 2022, ibu kota provinsi kini '
             'berkedudukan di Kota Banjarbaru.',
             'https://peraturan.bpk.go.id/Details/202556/uu-no-8-tahun-2022'),
            ('Kalimantan Selatan memakai WITA, sama dengan Kalimantan Timur.',
             'https://peraturan.bpk.go.id/Download/54711/KEPPRES%20NO%2041%20TH%201987.pdf'),
        ],
        halaman={
            'software-house': dict(
                lead='Software house untuk Banjarmasin yang bekerja dari kantor pusat Altora di Balikpapan. Kedua kota memakai WITA, jadi rapat, demo '
                     'di server uji, dan dukungan berjalan pada jam yang sama tanpa perlu menghitung selisih waktu.',
                bagian=[
                    ('Jam kerja yang sama, tanpa kantor di kota yang sama',
                     'Kami tidak punya kantor di Kalimantan Selatan, tetapi jam di Banjarmasin dan Balikpapan sama. Slot meeting online tersedia '
                     'Senin–Jumat pukul 09.00–22.00 WITA, 60 menit per sesi, dan bisa dipilih di <a href="/jadwal-meeting">halaman jadwal meeting</a>. '
                     'Serah terima dan pelatihan berjalan online; pertemuan langsung bisa dijadwalkan bila diperlukan.'),
                    ('Usaha yang hidup dari sungai dan perdagangan',
                     'Di Kota Seribu Sungai, sungai berperan dalam perdagangan dan transportasi. Kebutuhan yang umum di Banjarmasin datang dari usaha '
                     'angkutan sungai dan darat, pedagang dan distributor, serta instansi. Untuk armada, kami bisa membaca data GPS tracker yang sudah '
                     'terpasang ke dashboard rute dan laporan, seperti pada '
                     '<a href="/portofolio/optimasi-rute-armada">monitoring rute armada untuk operator logistik di Balikpapan</a>. Bila unit '
                     'belum punya GPS tracker, perangkatnya bisa kami kirim ke Banjarmasin, dan pemasangan di unit kami bahas per proyek. Hanya kit '
                     'Starlink yang kami layani khusus di Kalimantan Timur.'),
                ],
                faq=[
                    ('Apakah ada selisih waktu antara Banjarmasin dan kantor Altora?',
                     'Tidak ada. Kalimantan Selatan dan Kalimantan Timur sama-sama memakai WITA, sehingga jadwal rapat, demo, dan jam dukungan yang '
                     'tertulis di rencana kerja berlaku sama untuk kedua pihak.'),
                    ('Ibu kota Kalimantan Selatan kini di Banjarbaru. Apakah instansi provinsi tetap bisa dilayani?',
                     'Bisa. Untuk software, website, dan SEO, kami melayani klien di Banjarmasin, Banjarbaru, dan kota lain di Kalimantan Selatan '
                     'secara jarak jauh. Dokumen yang dibutuhkan instansi, dari penawaran sampai berita acara serah terima, kami siapkan.'),
                    ('Apa yang perlu disiapkan usaha di Banjarmasin sebelum video call pertama dengan Altora?',
                     'Cukup gambaran masalah dan alur kerja saat ini, contoh formulir atau laporan yang dipakai, serta siapa saja pemakainya. Dari situ '
                     'kami bantu memetakan kebutuhan, lalu mengirim penawaran tertulis setelah ruang lingkupnya jelas.'),
                ],
            ),
            'aplikasi': dict(
                lead='Jasa pembuatan aplikasi di Banjarmasin untuk usaha angkutan, perdagangan, dan instansi: aplikasi web dan Android untuk armada, '
                     'stok, dan laporan, dikerjakan jarak jauh dengan demo berkala di server uji.',
                bagian=[
                    ('Armada sungai dan darat dalam satu laporan',
                     'Di Banjarmasin, barang berpindah lewat sungai maupun jalan darat. Aplikasi bisa menyatukan data perjalanan dari GPS tracker yang '
                     'sudah terpasang dengan laporan yang diisi kru atau sopir dari HP: muatan, jam berangkat dan tiba, serta kendala di jalan. '
                     'Pimpinan melihat riwayat perjalanan, rute, dan waktu berhenti dalam satu dashboard, lengkap dengan rekap yang bisa diekspor ke '
                     'Excel atau PDF. Bila armada Anda melayani tambang, baca juga '
                     '<a href="/blog/fleet-management-logistik-tambang">fleet management logistik tambang</a>.'),
                    ('Stok dan penjualan untuk pedagang dan distributor',
                     'Perdagangan di kota ini sejak lama bergantung pada sungai. Untuk toko grosir dan distributor, aplikasi mencatat stok per gudang, '
                     'pesanan pelanggan, invoice, dan surat jalan, sehingga barang yang dijanjikan ke pembeli sesuai dengan yang ada di gudang. Bila '
                     'alurnya umum, aplikasi jadi seperti <a href="/aplikasi-toko">Altora Store</a> bisa menjadi titik awal, termasuk untuk piutang '
                     'dan laporan laba; yang dibuat khusus hanya bagian yang benar-benar berbeda.'),
                ],
                faq=[
                    ('Bisakah posisi kapal atau truk kami di Banjarmasin dibaca dari GPS tracker yang sudah terpasang?',
                     'Bisa, bila perangkatnya menyediakan akses data. Posisi dibaca ke dashboard untuk riwayat perjalanan, rute, dan waktu berhenti. '
                     'Bila butuh GPS tracker baru, perangkatnya bisa kami kirim ke Kalimantan Selatan; pemasangan di unit kami bahas per proyek.'),
                    ('Bisakah bukti terima barang dicatat dari HP sopir atau kru kapal?',
                     'Bisa dirancang begitu. Sopir atau kru memotret barang yang diterima, penerima menandatangani di layar HP, lalu data terkirim ke '
                     'kantor di Banjarmasin beserta waktu dan titik lokasinya. Admin tidak perlu lagi menunggu lembar surat jalan kembali.'),
                    ('Apakah aplikasi bisa dipakai kru kapal saat sinyal hilang-timbul di sungai?',
                     'Bisa dirancang begitu. Isian kru disimpan di HP saat sinyal hilang dan dikirim ke server begitu terhubung, jadi laporan perjalanan '
                     'tetap lengkap. Kami pelajari dulu di bagian rute mana sinyal biasanya lemah sebelum alur pengisian dirancang.'),
                ],
            ),
            'website': dict(
                lead='Jasa pembuatan website di Banjarmasin untuk perusahaan angkutan, pedagang, usaha wisata, dan instansi: company profile, landing '
                     'page, dan website resmi dengan CMS yang bisa Anda perbarui sendiri.',
                bagian=[
                    ('Company profile untuk perusahaan angkutan dan perdagangan',
                     'Calon klien perusahaan angkutan ingin tahu rute atau wilayah kerja, jenis armada, dan bukti pekerjaan sebelum menghubungi. Kami '
                     'susun satu halaman untuk setiap lini jasa, foto armada dan pekerjaan yang asli, serta kontak yang jelas dengan satu tombol utama '
                     'ke WhatsApp. Untuk pedagang dan distributor, katalog produk dan wilayah pengiriman lebih dulu dicari pembeli daripada sejarah '
                     'perusahaan. Panduan lengkapnya ada di <a href="/blog/website-company-profile-prospek">website company profile yang mendatangkan prospek</a>.'),
                    ('Landing page untuk wisata dan kuliner di kota sungai',
                     'Sungai di Banjarmasin juga menjadi daya tarik wisata. Bagi usaha wisata dan kuliner, landing page yang cepat dibuka di HP perlu '
                     'langsung menampilkan lokasi, jam buka, menu atau paket, dan tombol WhatsApp. Foto harus asli dan ringan, dan alamat ditulis sama '
                     'dengan Profil Google Bisnis supaya pengunjung tidak bingung saat membuka peta. Bila menu atau paket berganti, halaman itu bisa '
                     'diubah sendiri lewat CMS tanpa menunggu developer.'),
                ],
                faq=[
                    ('Apa yang perlu disiapkan perusahaan angkutan di Banjarmasin sebelum website dibuat?',
                     'Daftar layanan dan wilayah kerja, foto armada dan pekerjaan yang asli, legalitas yang ingin ditampilkan, serta nomor kontak yang '
                     'aktif. Bahan yang lengkap sejak awal membuat struktur halaman bisa langsung disusun dari isi yang sebenarnya.'),
                    ('Bisakah website dan Profil Google Bisnis kami ditangani satu tim?',
                     'Bisa. Pembuatan website dan SEO lokal, termasuk Profil Google Bisnis, kami kerjakan bersama, sehingga nama, alamat, dan telepon '
                     'di keduanya sama persis dan calon pelanggan di Banjarmasin menemukan informasi yang sama di mana pun mereka mencari.'),
                    ('Apakah usaha wisata di Banjarmasin perlu halaman terpisah untuk setiap paket?',
                     'Biasanya perlu bila isi dan jadwal tiap paket berbeda. Halaman per paket memudahkan pengunjung membandingkan, gampang dibagikan '
                     'lewat chat, dan berpeluang muncul untuk pencarian yang lebih spesifik daripada satu halaman berisi semua paket.'),
                ],
            ),
            'seo': dict(
                lead='Jasa SEO di Banjarmasin untuk usaha dan instansi di Kalimantan Selatan: riset kata kunci, SEO on-page, Profil Google Bisnis, dan '
                     'laporan berkala, dimulai dari audit website dan dikerjakan jarak jauh dari Balikpapan.',
                bagian=[
                    ('Banjarmasin, Banjarbaru, atau Kalsel?',
                     'Sejak 2022 ibu kota Kalimantan Selatan berkedudukan di Banjarbaru, sementara usaha Anda mungkin melayani pelanggan di kedua '
                     'kota. Calon pelanggan bisa mengetik nama kota, nama provinsi, atau singkatan Kalsel. Riset kata kunci menentukan istilah mana yang '
                     'ditargetkan tiap halaman, berdasarkan kata yang benar-benar dipakai pelanggan Anda, bukan tebakan. Nama kawasan dan sebutan '
                     'layanan yang dipakai sehari-hari juga ikut diperiksa. Hasilnya menjadi dasar judul, deskripsi, dan susunan halaman layanan.'),
                    ('Ulasan asli di Profil Google Bisnis',
                     'Ulasan pelanggan ikut membentuk kesan pertama saat usaha Anda muncul di peta. Cara yang wajar adalah meminta ulasan setelah '
                     'transaksi selesai lewat tautan langsung ke profil, lalu membalas setiap ulasan dengan sopan, termasuk yang berisi keluhan. Ulasan '
                     'palsu atau berbayar melanggar aturan Google dan bisa membuat profil ditangguhkan. Saat merapikan Profil Google Bisnis Anda, kami '
                     'juga memeriksa kategori, jam buka, dan foto, lalu menyamakan datanya dengan website.'),
                ],
                faq=[
                    ('Usaha kami melayani Banjarmasin dan Banjarbaru. Perlukah dua halaman di website?',
                     'Perlu bila layanan, alamat, atau informasi untuk tiap kota memang berbeda. Isi tiap halaman disusun dari fakta nyata di kota itu, '
                     'misalnya area pengantaran, jam layanan, atau kontak cabang. Halaman yang hanya berganti nama kota berisiko dianggap tipis oleh Google.'),
                    ('Dari halaman mana perbaikan SEO website usaha kami di Banjarmasin dimulai?',
                     'Dari hasil audit. Biasanya halaman layanan dan kontak didahulukan karena paling dekat dengan permintaan pelanggan, lalu masalah '
                     'teknis yang menghambat seluruh website, baru kemudian artikel atau panduan baru.'),
                    ('Bolehkah nama kota ditambahkan ke nama usaha kami di Google Maps?',
                     'Sebaiknya tidak. Nama di Profil Google Bisnis harus sama dengan nama usaha di papan nama dan dokumen. Menambahkan kata kunci '
                     'seperti nama kota melanggar pedoman Google dan bisa membuat profil ditangguhkan. Lokasi sudah terbaca dari alamat Anda.'),
                ],
            ),
        },
    ),

    # ─────────────────────────────────────────────────────────────────────────────────────────────
    'tarakan': dict(
        fakta=[
            ('Tarakan adalah kota di Provinsi Kalimantan Utara yang terletak di Pulau Tarakan dan menjadi kota terbesar di provinsi itu.',
             'https://id.wikipedia.org/wiki/Kota_Tarakan'),
            ('Provinsi Kalimantan Utara dibentuk dengan UU Nomor 20 Tahun 2012, dengan ibu kota di Tanjung Selor.',
             'https://peraturan.bpk.go.id/Details/39108/uu-no-20-tahun-2012'),
            ('Tarakan dijuluki Kota Minyak; sumber minyak di pulau ini ditemukan pada 1896.',
             'https://id.wikipedia.org/wiki/Kota_Tarakan'),
            ('Tarakan dilayani Bandar Udara Internasional Juwata dan empat pelabuhan utama, dan memakai WITA.',
             'https://id.wikipedia.org/wiki/Kota_Tarakan'),
        ],
        halaman={
            'software-house': dict(
                lead='Software house untuk perusahaan dan instansi di Tarakan, kota terbesar di Kalimantan Utara. Altora mengerjakan aplikasi, '
                     'website, dan SEO dari kantor pusat di Balikpapan: kebutuhan dibahas lewat video call dan hasil tiap tahap dicoba di server uji.',
                bagian=[
                    ('Satu sistem untuk kantor di beberapa kota Kaltara',
                     'Bila organisasi Anda punya kantor di Tarakan, di Tanjung Selor sebagai ibu kota provinsi, dan di kabupaten lain seperti Nunukan, '
                     'pengajuan yang menunggu tanda tangan fisik mudah tertahan. Tarakan berada di pulau, jadi perjalanan antarkantor berlangsung '
                     'lewat laut atau udara. Aplikasi web dengan approval berjenjang dan hak akses per peran membuat pengajuan, persetujuan, dan '
                     'laporan berjalan di satu sistem dari kantor mana pun. Lihat juga layanan <a href="/services/software-custom">software custom</a> kami.'),
                    ('Yang perlu ditanyakan saat mencari software house di Tarakan',
                     'Kami tidak punya kantor di Kalimantan Utara, jadi wajar bila Anda menguji kami dari jauh. Tanyakan contoh sistem yang sudah '
                     'dipakai, siapa penanggung jawab proyek, bagaimana progres ditunjukkan, dan siapa pemilik kode sumber serta data. Pastikan juga '
                     'jalur dukungan setelah aplikasi dipakai: lewat WhatsApp, tiket support, atau akses jarak jauh, dan pada jam berapa. Tarakan dan '
                     'Balikpapan sama-sama memakai WITA, jadi jam yang disepakati berlaku sama di kedua kota. Bahan pertimbangan lain ada di '
                     '<a href="/blog/vendor-aplikasi-lokal-atau-luar-kaltim">vendor aplikasi lokal atau dari luar Kaltim</a>.'),
                ],
                faq=[
                    ('Tarakan dulu bagian dari Kalimantan Timur. Apakah layanan perangkat Altora menjangkaunya?',
                     'Sebagian. Sejak 2012 Tarakan masuk Provinsi Kalimantan Utara, sehingga kit Starlink, yang kami layani khusus di Kalimantan Timur, '
                     'tidak tersedia di sana. Perangkat lain seperti CCTV, jaringan, dan GPS tracker bisa kami kirim ke Tarakan, dan pemasangan di '
                     'lokasi kami bahas per proyek. Software, aplikasi, website, dan SEO untuk Tarakan, Tanjung Selor, dan Nunukan kami tangani '
                     'secara jarak jauh.'),
                    ('Siapa yang menjadi penghubung bila banyak pihak di perusahaan kami di Tarakan memberi masukan?',
                     'Di pihak kami ada satu kontak yang bertanggung jawab atas proyek Anda. Kami sarankan perusahaan Anda juga menunjuk satu orang yang '
                     'mengumpulkan masukan dan menyetujui keputusan, lalu hasil setiap rapat dicatat supaya semua pihak membaca keputusan yang sama.'),
                    ('Apakah instansi di Kalimantan Utara bisa memakai jasa Altora?',
                     'Bisa. Skema pengadaan kami bahas dulu persyaratannya, lalu administrasinya kami siapkan sampai berita acara serah terima. Contoh '
                     'pekerjaan kami untuk pemerintah daerah di luar Kalimantan Timur adalah POMPy BATARA untuk Diskominfosandi Kabupaten Barito Utara.'),
                ],
            ),
            'aplikasi': dict(
                lead='Jasa pembuatan aplikasi di Tarakan untuk perusahaan migas, kontraktor, distributor, dan instansi di Kalimantan Utara: sistem '
                     'stok, laporan lapangan, dan approval berbasis web dan Android, dikerjakan jarak jauh dari Balikpapan.',
                bagian=[
                    ('Stok di kota pulau',
                     'Barang untuk Tarakan datang lewat pelabuhan atau Bandara Juwata, sehingga waktu tunggu pengiriman ikut menentukan kapan harus '
                     'memesan ulang. Aplikasi stok dapat dirancang memisahkan barang yang sudah dipesan, masih dalam pengiriman, dan sudah diterima, '
                     'lalu mengingatkan saat stok mendekati batas minimum. Untuk perusahaan yang juga butuh pembelian, akuntansi, dan pajak dalam satu '
                     'sistem, ada <a href="/aplikasi-erp">Altora ERP</a>; bila alurnya khusus, bagian yang berbeda kami buat sendiri.'),
                    ('Laporan lapangan untuk migas dan kontraktor',
                     'Tarakan dijuluki Kota Minyak, dan sumber minyak di pulau ini ditemukan pada 1896. Bagi perusahaan migas dan kontraktornya, '
                     '<a href="/aplikasi-pertambangan">Altora FieldOps</a> sudah memuat Permit to Work, JSA, pencatatan insiden, CAPA, serta sertifikasi '
                     'dan MCU kru. Bila alur Anda berbeda, kami buat aplikasi lapangan khusus yang tetap bisa merekam laporan, foto, dan tanda tangan '
                     'saat sinyal lemah, lalu menyinkronkannya ke kantor. Persetujuan dari pengawas pun bisa diberikan dari HP, tanpa menunggu kertas kembali ke kantor.'),
                ],
                faq=[
                    ('Apakah satu aplikasi bisa dipakai kantor di Tarakan dan cabang di Tanjung Selor atau Nunukan?',
                     'Bisa. Aplikasi web dibuka dari browser di kantor mana pun, dan setiap cabang hanya melihat serta mengubah data sesuai haknya. '
                     'Untuk lokasi dengan koneksi tidak stabil, aplikasi Android dapat menyimpan isian lebih dulu lalu mengirimnya saat terhubung.'),
                    ('Bisakah petugas gudang di Tarakan mencatat stok langsung dari HP?',
                     'Bisa. Penerimaan barang, pengeluaran, dan stok opname dapat dicatat dari HP lewat browser atau aplikasi Android, dengan foto bukti '
                     'bila diperlukan. Data langsung masuk ke sistem yang sama dengan yang dibaca kantor.'),
                    ('Bisakah aplikasi mencatat berapa lama barang dari luar pulau sampai di Tarakan?',
                     'Bisa dirancang begitu. Tanggal pesan, jalur kirim lewat kapal atau pesawat, dan tanggal terima dicatat di setiap pembelian, '
                     'sehingga waktu tunggu per pemasok terlihat di laporan. Angka itu membantu menentukan stok minimum yang masuk akal.'),
                ],
            ),
            'website': dict(
                lead='Jasa pembuatan website di Tarakan untuk usaha, kontraktor, dan instansi di Kalimantan Utara: company profile, website resmi, dan '
                     'landing page dengan CMS, disusun supaya mudah ditemukan warga maupun pendatang yang mencari layanan di Tarakan.',
                bagian=[
                    ('Website untuk mitra dan pendatang dari luar pulau',
                     'Bandara Internasional Juwata dan empat pelabuhan utama menghubungkan Tarakan dengan kota lain. Calon mitra dan pendatang dari luar '
                     'pulau umumnya mengenal usaha Anda lebih dulu lewat Google. Penginapan, rental kendaraan, kontraktor, dan pemasok perlu website '
                     'yang langsung menjawab: layanan apa, di mana lokasinya, dan bagaimana memesan. Halaman kontak bisa memuat peta dari Google Maps '
                     'dan petunjuk singkat dari titik yang dikenal pendatang, seperti bandara atau pelabuhan.'),
                    ('Company profile kontraktor dan pemasok industri',
                     'Perusahaan yang melayani industri migas dan proyek di Kalimantan Utara dinilai dari bukti kerja dan kelengkapan administrasinya. '
                     'Kami susun halaman per lini jasa, daftar proyek dengan jenis pekerjaan, lokasi umum, dan tahun, serta legalitas yang ingin Anda '
                     'tampilkan. Website dilengkapi CMS sehingga proyek baru bisa ditambahkan sendiri. Contoh website yang kami kerjakan ada di '
                     '<a href="/portofolio/website-farmasi-unmul">website Fakultas Farmasi Universitas Mulawarman</a>.'),
                ],
                faq=[
                    ('Bisakah website kontraktor kami menampilkan proyek tanpa membuka data klien?',
                     'Bisa. Proyek bisa ditampilkan dengan jenis pekerjaan, lokasi umum, tahun, dan foto yang sudah disetujui, tanpa nilai kontrak atau '
                     'data yang dirahasiakan klien. Pilihannya kita tentukan bersama sebelum isi ditulis.'),
                    ('Foto apa yang sebaiknya dipakai di website kontraktor di Tarakan?',
                     'Foto asli dari lokasi pekerjaan, peralatan yang benar-benar dimiliki, dan tim saat bekerja dengan izin mereka. Hindari foto stok, '
                     'karena calon klien industri biasanya ingin bukti yang bisa diperiksa, bukan gambar yang bisa ditemukan di situs lain.'),
                    ('Apakah website kami perlu menyebut Kalimantan Utara atau cukup Tarakan?',
                     'Sebut keduanya secara wajar: Tarakan untuk pencarian lokal, Kalimantan Utara untuk calon klien yang mencari penyedia di tingkat '
                     'provinsi. Halaman yang menjangkau Tanjung Selor atau Nunukan sebaiknya menjelaskan layanan Anda di sana secara nyata.'),
                ],
            ),
            'seo': dict(
                lead='Jasa SEO di Tarakan bagi usaha dan instansi yang melayani Kalimantan Utara: riset kata kunci, perbaikan halaman, dan Profil '
                     'Google Bisnis yang membuat bisnis Anda muncul saat warga maupun pendatang mencari di Google.',
                bagian=[
                    ('Dua jenis pencari: warga dan pendatang',
                     'Pencarian warga Tarakan bisa berbeda dengan pencarian pendatang. Warga mencari dari peta dengan kata seperti terdekat, sementara '
                     'pendatang lebih mungkin mengetik nama kota, misalnya hotel Tarakan atau rental mobil Tarakan. Profil Google Bisnis yang rapi '
                     'menjawab yang pertama; halaman layanan yang menyebut Tarakan dan menjelaskan cara mencapai lokasi Anda menjawab yang kedua. Riset '
                     'kata kunci menentukan porsi keduanya untuk usaha Anda.'),
                    ('SEO untuk pemasok industri migas',
                     'Pemasok dan kontraktor yang kliennya perusahaan besar jarang bersaing di kata kunci populer. Calon pembelinya biasanya mengetik '
                     'nama jasa, peralatan, atau standar tertentu, digabung dengan nama daerah. Jumlah pencarinya kecil, tetapi niatnya jelas. Halaman '
                     'layanan yang menjelaskan lingkup pekerjaan, area layanan, bukti kerja, dan kontak lebih berguna daripada artikel umum yang ramai '
                     'dibaca tetapi jarang berujung permintaan. Cakupan pekerjaannya ada di <a href="/services/seo">layanan SEO</a>.'),
                ],
                faq=[
                    ('Usaha kami di Tarakan sudah aktif di Instagram. Masih perlukah website?',
                     'Instagram baik untuk menunjukkan kegiatan, tetapi jarang muncul saat orang mencari layanan di Google. Website dan Profil Google '
                     'Bisnis membuat usaha Anda ditemukan oleh pendatang yang belum mengikuti akun Anda. Ketiganya bisa saling menaut.'),
                    ('Perlukah usaha di Tarakan menulis artikel setiap minggu supaya peringkat naik?',
                     'Tidak harus. Isi yang menjawab pertanyaan calon pelanggan lebih penting daripada jumlah artikel. Kami mulai dari halaman layanan '
                     'yang paling dekat dengan permintaan, lalu menambah panduan bila riset kata kunci menunjukkan ada pertanyaan yang belum terjawab.'),
                    ('Bagaimana mengetahui kata yang dipakai pelanggan saat mencari usaha seperti kami di Tarakan?',
                     'Lewat riset kata kunci: kami periksa istilah yang muncul di hasil Google, data pencarian website Anda bila sudah tersedia, dan '
                     'pertanyaan yang sering diterima tim Anda lewat chat. Gabungan ketiganya lebih dekat dengan kenyataan daripada tebakan.'),
                ],
            ),
        },
    ),

    # ─────────────────────────────────────────────────────────────────────────────────────────────
    'bekasi': dict(
        fakta=[
            ('Kota Bekasi berada di Provinsi Jawa Barat, di sisi timur DKI Jakarta, dan merupakan bagian dari kawasan metropolitan Jakarta Raya.',
             'https://id.wikipedia.org/wiki/Kota_Bekasi'),
            ('Kota Bekasi terbagi dalam 12 kecamatan; Kaliabang Tengah adalah kelurahan di Kecamatan Bekasi Utara, dan lokasi industri kota ini '
             'ada di kawasan Rawa Lumbu dan Medan Satria.',
             'https://id.wikipedia.org/wiki/Kota_Bekasi'),
            ('Kota Bekasi berkembang menjadi tempat tinggal kaum urban; ekonominya ditunjang kegiatan perdagangan, perhotelan, dan restoran '
             '(bagian Ekonomi).',
             'https://id.wikipedia.org/wiki/Kota_Bekasi'),
            ('Kabupaten Bekasi adalah daerah yang berbeda dengan ibu kota di Kecamatan Cikarang Pusat; sektor industri pengolahan menyerap tenaga '
             'kerja terbanyak di sana.',
             'https://id.wikipedia.org/wiki/Kabupaten_Bekasi'),
            ('Jawa Barat memakai WIB, satu jam di belakang WITA yang dipakai Kalimantan Timur.',
             'https://peraturan.bpk.go.id/Download/54711/KEPPRES%20NO%2041%20TH%201987.pdf'),
        ],
        halaman={
            'software-house': dict(
                lead='Software house Bekasi dengan cabang di Kaliabang Tengah, Bekasi Utara, yang melayani klien di seluruh Jabodetabek. Diskusi '
                     'kebutuhan, demo, dan pelatihan pengguna kami lakukan tatap muka di lokasi Anda, dengan jadwal yang diatur lewat WhatsApp.',
                bagian=[
                    ('Pembagian kerja dalam proyek Anda',
                     'Cabang Bekasi menangani diskusi kebutuhan, demo, dan pelatihan pengguna untuk klien di Jakarta, Bogor, Depok, Tangerang, dan '
                     'Bekasi. Pertemuannya kami adakan di lokasi Anda, karena kantor cabang tidak menerima kunjungan tamu. Analisis, desain, dan '
                     'pengembangan ditangani tim inti Altora di Kalimantan Timur. Jadwal pertemuan kami atur lewat WhatsApp.'),
                    ('Kota Bekasi dan Kabupaten Bekasi',
                     'Cabang kami berada di Kota Bekasi, kota penyangga di sisi timur Jakarta yang berkembang sebagai tempat tinggal warga urban, dengan '
                     'kawasan industri di Rawa Lumbu dan Medan Satria serta kegiatan perdagangan, perhotelan, dan restoran. Kabupaten Bekasi, dengan ibu '
                     'kota di Cikarang Pusat, adalah wilayah berbeda tempat industri pengolahan menyerap tenaga kerja terbanyak. Kebutuhannya pun '
                     'beragam: website dan aplikasi pemesanan untuk klinik, sekolah, dan usaha jasa, serta absensi shift, stok, dan laporan produksi di '
                     'kawasan industri. Kedua wilayah kami layani dari cabang yang sama. Lihat juga '
                     '<a href="/industri/korporasi">aplikasi, website, dan SEO untuk perusahaan</a>.'),
                ],
                faq=[
                    ('Apakah jadwal meeting online Altora memakai WIB?',
                     'Jadwal di halaman meeting kami tertulis dalam WITA. Untuk Bekasi, kurangi satu jam: slot 09.00–22.00 WITA sama dengan 08.00–21.00 '
                     'WIB, Senin sampai Jumat di luar tanggal merah. Pertemuan tatap muka di lokasi Anda kami atur lewat WhatsApp.'),
                    ('Apakah perusahaan di Cikarang juga dilayani cabang Bekasi?',
                     'Ya, untuk software, aplikasi, website, dan SEO. Cikarang Pusat adalah ibu kota Kabupaten Bekasi, wilayah yang berbeda dari Kota '
                     'Bekasi tempat cabang kami. Diskusi dan pelatihan bisa dijadwalkan di lokasi Anda. Perangkat seperti CCTV dan jaringan juga bisa '
                     'kami kirim ke Cikarang; pemasangannya kami bahas per proyek, sedangkan kit Starlink khusus Kalimantan Timur.'),
                    ('Apakah klien di Bekasi ditangani tim yang sama dengan proyek Altora lainnya?',
                     'Ya. Klien di Bekasi ditangani tim in-house yang sama yang mengerjakan proyek kami lainnya, dengan kontrak tertulis, invoice, dan '
                     'berita acara serah terima yang sama.'),
                ],
            ),
            'aplikasi': dict(
                lead='Jasa pembuatan aplikasi di Bekasi untuk pabrik, distributor, klinik, dan usaha jasa: aplikasi web dan Android untuk absensi shift, '
                     'stok, produksi, dan pemesanan, dibahas langsung di lokasi Anda.',
                bagian=[
                    ('Absensi dan jadwal untuk karyawan shift',
                     'Di Kabupaten Bekasi, industri pengolahan menyerap tenaga kerja terbanyak. Pabrik yang bekerja dalam beberapa shift butuh absensi '
                     'yang bisa memakai GPS di HP atau mengambil data dari mesin absensi yang sudah ada, lalu merekap kehadiran per shift sebagai dasar '
                     'cuti dan perhitungan gaji. Bagian HR tidak perlu lagi menyalin data dari spreadsheet. Contoh alur yang mirip adalah '
                     '<a href="/portofolio/hris-mobile-payroll">HRIS mobile yang kami buat untuk Bukit Baiduri Energi</a> di Kalimantan Timur.'),
                    ('Stok, pesanan, dan pengiriman untuk distributor',
                     'Bagi distributor yang melayani toko di Bekasi dan kota sekitarnya, pesanan, stok gudang, dan surat jalan perlu tersambung supaya '
                     'barang yang dikirim sesuai yang tercatat. Untuk alur yang umum, <a href="/aplikasi-toko">Altora Store</a> sudah mencakup stok FIFO, '
                     'PO pembeli, invoice, surat jalan, dan piutang. Bagian yang khas, seperti produksi pesanan, dibuat khusus lalu disambungkan ke '
                     'sistem yang sudah berjalan. Pilihan di antara keduanya kami bahas bersama sebelum pengembangan dimulai, berdasarkan alur yang '
                     'benar-benar berjalan di gudang Anda.'),
                ],
                faq=[
                    ('Apakah karyawan pabrik bisa melihat slip gaji dari HP?',
                     'Bisa, bila aplikasi dirancang dengan akses karyawan. Pada HRIS mobile untuk Bukit Baiduri Energi, karyawan membuka jadwal, '
                     'pengumuman, dan slip gaji dari aplikasi HP. Alur serupa bisa disesuaikan dengan aturan shift di pabrik Anda di Bekasi.'),
                    ('Apakah demo aplikasi bisa dilakukan di kantor kami di Kabupaten Bekasi?',
                     'Bisa. Demo dan pelatihan pengguna kami jadwalkan di lokasi Anda lewat WhatsApp; kantor cabang kami di Bekasi Utara tidak menerima '
                     'kunjungan. Di antara pertemuan, hasil setiap tahap tetap bisa dicoba lewat server uji dari browser atau HP.'),
                    ('Bagaimana data produksi harian dicatat bila operator jarang memegang komputer?',
                     'Lewat formulir singkat di HP atau tablet di area kerja, dengan pilihan yang sudah disiapkan agar pengisian cepat. Rekap per shift '
                     'masuk ke dashboard kantor dan bisa diekspor ke Excel atau PDF untuk rapat produksi di pabrik Anda di Bekasi.'),
                ],
            ),
            'website': dict(
                lead='Jasa pembuatan website di Bekasi untuk UMKM, klinik, sekolah, dan perusahaan: company profile dan landing page dengan CMS untuk '
                     'calon pelanggan yang membandingkan banyak pilihan di Google, dibahas langsung di tempat usaha Anda.',
                bagian=[
                    ('Bersaing dengan penyedia dari seluruh Jabodetabek',
                     'Bekasi adalah bagian dari kawasan metropolitan Jakarta, jadi usaha Anda bersaing dengan penyedia dari Jakarta dan kota '
                     'sekitarnya di halaman hasil yang sama. Website perlu menjawab cepat: layanan apa, wilayah mana yang dilayani, bukti kerja yang '
                     'asli, dan cara menghubungi. Kami buat satu halaman untuk setiap layanan utama, karena halaman yang spesifik lebih mudah ditemukan '
                     'dan lebih meyakinkan daripada satu halaman yang memuat semuanya.'),
                    ('Website untuk klinik, sekolah, dan usaha di permukiman',
                     'Sebagai kota penyangga, Bekasi berkembang menjadi tempat tinggal banyak warga urban, sehingga klinik, sekolah, bengkel, dan usaha '
                     'jasa melayani pelanggan dari lingkungan sekitar. Pengunjung mencari jadwal, lokasi, dan kontak dari HP, jadi informasi itu kami '
                     'letakkan di bagian atas, dan alamatnya disamakan dengan Profil Google Bisnis. Bila Anda butuh pendaftaran atau antrian online, '
                     'itu termasuk aplikasi; lihat <a href="/jasa-pembuatan-aplikasi-bekasi">jasa pembuatan aplikasi Bekasi</a>.'),
                ],
                faq=[
                    ('Apakah website company profile cocok untuk usaha rumahan di Bekasi?',
                     'Cocok bila pelanggan perlu tahu layanan, area, dan kontak sebelum memesan. Usaha rumahan tidak wajib menampilkan alamat lengkap; '
                     'cukup area layanan dan nomor WhatsApp. Beberapa halaman yang ringkas sudah cukup untuk mulai, lalu ditambah sesuai kebutuhan.'),
                    ('Website klinik kami perlu pendaftaran pasien online. Apakah termasuk pembuatan website?',
                     'Website menampilkan informasi, jadwal, dan kontak. Pendaftaran dan antrian yang menyimpan data pasien termasuk aplikasi, karena '
                     'butuh login, hak akses, dan perlindungan data. Keduanya bisa dikerjakan bersama; contohnya sistem antrian dan pendaftaran yang kami buat untuk klinik dan rumah sakit swasta di Samarinda.'),
                    ('Apakah website untuk usaha di Bekasi sudah termasuk SEO?',
                     'Fondasi SEO sudah termasuk: judul, deskripsi, data terstruktur, sitemap, dan halaman yang menyebut lokasi Anda, lalu website '
                     'didaftarkan ke Google. Riset kata kunci lanjutan, Profil Google Bisnis, dan laporan berkala bisa diteruskan sebagai layanan SEO.'),
                ],
            ),
            'seo': dict(
                lead='Jasa SEO di Bekasi untuk usaha yang bersaing dengan penyedia dari Jakarta dan kota sekitar: audit teknis, riset kata kunci per '
                     'kecamatan, perbaikan on-page, dan Profil Google Bisnis, dengan pembahasan hasil secara tatap muka di kantor Anda bila diperlukan.',
                bagian=[
                    ('Kata kunci per kecamatan, bukan hanya Bekasi',
                     'Kota Bekasi terbagi dalam dua belas kecamatan, dan pencari bisa menambahkan nama wilayahnya, seperti Bekasi Utara atau Bekasi '
                     'Timur, atau Cikarang untuk wilayah kabupaten. Riset kata kunci memeriksa kombinasi mana yang benar-benar dipakai pelanggan Anda. '
                     'Halaman untuk tiap wilayah hanya dibuat bila isinya nyata: layanan yang tersedia di sana, waktu tempuh, atau contoh pekerjaan '
                     'di wilayah itu. Sisanya cukup dijelaskan sebagai area layanan.'),
                    ('SEO untuk pemasok kawasan industri',
                     'Bagi usaha yang menjual jasa atau barang ke pabrik di Kabupaten Bekasi, calon pembelinya adalah bagian pengadaan yang mencari '
                     'dengan istilah teknis. Riset kata kunci memeriksa istilah itu satu per satu, lalu halaman layanan disusun dengan spesifikasi, '
                     'standar, area layanan, dan cara meminta penawaran. Hasilnya kami laporkan berkala dan bisa dibahas bersama di kantor Anda. '
                     'Lihat cakupan <a href="/services/seo">layanan SEO</a> kami.'),
                ],
                faq=[
                    ('Bisakah usaha di Bekasi Utara muncul saat orang di Bekasi Timur mencari layanan yang sama?',
                     'Lewat peta, jangkauannya terbatas karena Google mempertimbangkan jarak pencari ke lokasi usaha. Lewat halaman website yang '
                     'menjelaskan layanan Anda di Bekasi Timur secara nyata, peluangnya lebih besar. Keduanya saling melengkapi.'),
                    ('Bisakah SEO untuk beberapa cabang usaha kami di Bekasi dan Cikarang dikerjakan sekaligus?',
                     'Bisa. Setiap cabang punya Profil Google Bisnis sendiri dengan alamat dan jam masing-masing, dan website punya halaman per cabang '
                     'yang mengarah ke profil itu. Laporan berkala menunjukkan perkembangan tiap cabang secara terpisah.'),
                    ('Apakah Profil Google Bisnis kami harus memakai alamat Kota Bekasi atau Kabupaten Bekasi?',
                     'Pakai alamat tempat usaha Anda benar-benar berada, sesuai dokumen dan papan nama. Bila Anda melayani kedua wilayah, tambahkan area '
                     'layanan, lalu jelaskan cakupannya di website dengan alamat yang ditulis sama persis.'),
                ],
            ),
        },
    ),
}


SUMBER = {
    'pontianak': ['https://id.wikipedia.org/wiki/Kota_Pontianak',
                  'https://peraturan.bpk.go.id/Download/54711/KEPPRES%20NO%2041%20TH%201987.pdf'],
    'palangka-raya': ['https://id.wikipedia.org/wiki/Kota_Palangka_Raya', 'https://palangkaraya.go.id/',
                      'https://peraturan.bpk.go.id/Download/54711/KEPPRES%20NO%2041%20TH%201987.pdf'],
    'barito-utara': ['https://baritoutarakab.go.id/profil/selayang-pandang', 'https://id.wikipedia.org/wiki/Kabupaten_Barito_Utara',
                     'https://peraturan.bpk.go.id/Download/54711/KEPPRES%20NO%2041%20TH%201987.pdf'],
    'banjarmasin': ['https://id.wikipedia.org/wiki/Kota_Banjarmasin', 'https://peraturan.bpk.go.id/Details/202556/uu-no-8-tahun-2022',
                    'https://peraturan.bpk.go.id/Download/54711/KEPPRES%20NO%2041%20TH%201987.pdf'],
    'tarakan': ['https://id.wikipedia.org/wiki/Kota_Tarakan', 'https://peraturan.bpk.go.id/Details/39108/uu-no-20-tahun-2012',
                'https://id.wikipedia.org/wiki/Kalimantan_Utara'],
    'bekasi': ['https://id.wikipedia.org/wiki/Kota_Bekasi', 'https://id.wikipedia.org/wiki/Kabupaten_Bekasi',
               'https://peraturan.bpk.go.id/Download/54711/KEPPRES%20NO%2041%20TH%201987.pdf'],
}


# (potongan klaim tentang Altora, sumbernya di repo; nomor baris di HEAD a804d454)
CATATAN_KLAIM = [
    ('dikerjakan jarak jauh dari kantor pusat di Balikpapan; video call, demo berkala di server uji, serah terima, pelatihan, dan dukungan '
     'online; pertemuan langsung bisa dijadwalkan bila diperlukan', 'scripts/build_area.py:43 (di HEAD a804d454)'),
    ('tidak punya kantor di kota-kota Kalimantan di luar Kaltim; kantor pusat Balikpapan, cabang Samarinda dan Bekasi',
     'scripts/build_local.py:504; scripts/site_data.py:9-20 (di HEAD a804d454)'),
    ('cabang Bekasi di Kaliabang Tengah, Kec. Bekasi Utara; melayani software, aplikasi, website, dan SEO untuk klien di Bekasi dan '
     'sekitarnya; diskusi kebutuhan dan pelatihan pengguna bisa langsung', 'scripts/site_data.py:16-20; scripts/build_area.py:46-47 (di HEAD a804d454)'),
    ('cabang Bekasi melayani seluruh Jabodetabek (Jakarta, Bogor, Depok, Tangerang, Bekasi); pertemuan tatap muka di lokasi klien, diatur '
     'lewat WhatsApp; kantor cabang Bekasi tidak menerima kunjungan tamu', 'keputusan pemilik 16 Des 2026 (menggantikan klaim pertemuan di kantor '
     'cabang, scripts/build_local.py:529 di HEAD a804d454)'),
    ('analisis, desain, dan pengembangan ditangani tim inti Altora di Kalimantan Timur; klien Bekasi ditangani tim in-house yang sama '
     '(13 ahli in-house)', 'scripts/build_local.py:524; scripts/site_data.py:31 (di HEAD a804d454)'),
    ('di luar Kalimantan Timur perangkat selain kit Starlink bisa dikirim; pemasangan di lokasi dibahas per proyek; kit Starlink khusus '
     'Kalimantan Timur', 'keputusan pemilik 16 Des 2026; scripts/build_pengadaan.py (halaman /pengadaan)'),
    ('jenis perangkat yang dipasang Altora (jaringan, CCTV, server rack, GPS tracker, kit Starlink)', 'scripts/site_data.py:218 (di HEAD a804d454)'),
    ('pengembangan software bisa jarak jauh untuk seluruh Indonesia', 'scripts/site_data.py:223 (di HEAD a804d454)'),
    ('slot meeting online Senin–Jumat 09.00–22.00 WITA, 60 menit per sesi; akhir pekan dan tanggal merah tidak tersedia; link meeting '
     'dikirim setelah jadwal disetujui; tatap muka lewat formulir khusus Balikpapan dan Samarinda; jam lain diatur lewat WhatsApp',
     'scripts/build_meeting.py:13-14, 47-52, 61, 76-77, 103-110 (di HEAD a804d454)'),
    ('Kaltim WITA, satu jam lebih awal dari WIB; jam dukungan dan jalur kontak perlu disepakati',
     'content/blog/vendor-aplikasi-lokal-atau-luar-kaltim.md:48 (di HEAD a804d454)'),
    ('pelatihan dan dukungan dijadwalkan menyesuaikan zona waktu klien', 'scripts/build_local.py:501 (di HEAD a804d454)'),
    ('progres ditunjukkan di server uji setiap tahap, keputusan tercatat; catatan rapat dan satu kontak yang bertanggung jawab',
     'scripts/build_local.py:500, 506 (di HEAD a804d454)'),
    ('pelatihan online; kendala lewat WhatsApp, tiket support, dan akses jarak jauh', 'scripts/build_local.py:507 (di HEAD a804d454)'),
    ('WhatsApp dibalas di jam kerja', 'scripts/build_local.py:314 (di HEAD a804d454)'),
    ('demo dari sistem yang paling dekat dengan kebutuhan, tanpa menampilkan data klien',
     'content/blog/contoh-aplikasi-instansi-perusahaan-kaltim.md:77-79 (di HEAD a804d454)'),
    ('penawaran, kontrak, invoice, dan berita acara serah terima untuk instansi; skema pengadaan tertentu dibahas dulu',
     'scripts/site_data.py:220-221 (di HEAD a804d454)'),
    ('kepemilikan kode sumber, data, dan akses server ditulis di kontrak sebelum proyek dimulai', 'scripts/site_data.py:215-216 (di HEAD a804d454)'),
    ('ceritakan masalah dan alur kerja; kami bantu memetakan kebutuhan lalu mengirim penawaran tertulis setelah ruang lingkup jelas',
     'scripts/site_data.py:206-208 (di HEAD a804d454)'),
    ('proyek dipecah menjadi tahap kecil yang bisa dicoba lebih awal; jadwal tiap tahap tertulis di penawaran',
     'scripts/site_data.py:212-214 (di HEAD a804d454)'),
    ('setiap pekerjaan memakai kontrak tertulis, invoice, dan berita acara serah terima', 'scripts/build_about.py:67 (di HEAD a804d454)'),
    ('dokumentasi dan kode sumber sesuai kontrak; sistem tetap bisa dirawat walau ada pergantian orang; cakupan pemeliharaan, pembaruan, '
     'dan backup ditulis di kontrak', 'scripts/build_local.py:61, 70, 143 (di HEAD a804d454)'),
    ('pilot 2–4 minggu dengan indikator yang jelas sebelum diperluas', 'scripts/build_local.py:65-67 (di HEAD a804d454)'),
    ('kami pelajari apa yang dicatat tim di lokasi dan di bagian mana sinyalnya lemah sebelum layar dirancang',
     'scripts/kota_utama_data.py:175 (di HEAD a804d454)'),
    ('aplikasi HP: Android & iOS, check-in lokasi, foto bukti, tanda tangan, notifikasi, mode offline (data disimpan di HP lalu dikirim '
     'saat sinyal kembali); uji perangkat dan uji coba lapangan; pendampingan rilis ke Google Play dan App Store',
     'scripts/build_services.py:118-123 (di HEAD a804d454)'),
    ('absensi GPS dari HP; integrasi ke aplikasi lama, mesin absensi, atau sistem lain', 'scripts/build_area.py:140, 144 (di HEAD a804d454)'),
    ('approval berjenjang; workflow persetujuan; peran dan hak akses; integrasi akuntansi/API; rekap bisa diekspor ke Excel atau PDF; '
     'jejak perubahan tercatat dan data dicadangkan', 'scripts/build_services.py:54, 60, 63, 111 (di HEAD a804d454)'),
    ('perangkat pelacak yang sudah dimiliki klien bisa diintegrasikan; riwayat rute, kecepatan, dan waktu berhenti',
     'scripts/build_services.py:157, 160 (di HEAD a804d454)'),
    ('website: company profile, website instansi (berita, layanan publik, dokumen), landing page, CMS, domain/SSL/perawatan berkala',
     'scripts/build_area.py:122-127 (di HEAD a804d454)'),
    ('alur editorial tulis, tinjau, terbitkan di CMS (FEB Unmul); website Farmasi diperbarui sendiri oleh tim fakultas',
     'scripts/portofolio_data.py:198-209; scripts/kota_utama_data.py:227, 251 (di HEAD a804d454)'),
    ('fondasi SEO (judul, deskripsi, data terstruktur, sitemap, halaman yang menyebut lokasi); website didaftarkan ke Google; pengelola '
     'isi dilatih; domain dan SSL dibantu', 'scripts/kota_utama_data.py:237, 241-242 (di HEAD a804d454)'),
    ('satu halaman per lini jasa, bukti kerja nyata (bukan foto stok), satu tombol utama', 'scripts/kota_utama_data.py:285-286, 306 (di HEAD a804d454)'),
    ('SEO: audit, riset kata kunci, on-page (judul, deskripsi, heading, tautan internal, data terstruktur), SEO lokal (Profil Google '
     'Bisnis, halaman per area, nama-alamat-telepon), kecepatan (gambar dan skrip dioptimalkan), konten, laporan berkala dengan ringkasan '
     'tindakan berikutnya, prioritas perbaikan, tidak menjanjikan peringkat', 'scripts/build_services.py:90-104; scripts/build_area.py:155-163 (di HEAD a804d454)'),
    ('POMPy BATARA: portal peta tematik yang mengintegrasikan data spasial dan tematik dari berbagai perangkat daerah, terbuka untuk publik, '
     'membuka informasi pembangunan; Diskominfosandi Kab. Barito Utara; Kabupaten Barito Utara meraih Digital Innovation Award 2026 '
     'melalui POMPy BATARA (sumber ANTARA di portofolio)', 'scripts/portofolio_data.py:158-165 (di HEAD a804d454)'),
    ('dashboard geospasial DAPODIK: sebaran sekolah, jumlah siswa, indikator per wilayah/kecamatan untuk perencanaan pendidikan; '
     'Diskominfosandi Kab. Barito Utara', 'scripts/portofolio_data.py:166-173 (di HEAD a804d454)'),
    ('proyek untuk klien di Barito Utara dikerjakan dari kantor kami di Kalimantan Timur (Balikpapan dan Samarinda)',
     'scripts/build_local.py:495 (di HEAD a804d454)'),
    ('HRIS mobile untuk Bukit Baiduri Energi (2024): absensi, cuti, payroll, slip gaji; jadwal dan pengumuman di HP; gaji dari data kehadiran',
     'scripts/portofolio_data.py:174-181 (di HEAD a804d454)'),
    ('monitoring rute armada untuk operator logistik di Balikpapan (2024): data GPS armada dibaca untuk memantau rute',
     'scripts/portofolio_data.py:126-133 (di HEAD a804d454)'),
    ('sistem antrian dan pendaftaran untuk klinik dan RS swasta di Samarinda (2024)', 'scripts/portofolio_data.py:182-188 (di HEAD a804d454)'),
    ('website FEB Unmul (2024) dan website Fakultas Farmasi Unmul (2023)', 'scripts/portofolio_data.py:198-211 (di HEAD a804d454)'),
    ('Altora FieldOps: Permit to Work, JSA, insiden, CAPA, aset berat, sertifikasi dan MCU kru', 'scripts/build_app_seo.py:64 (di HEAD a804d454)'),
    ('Altora Store: stok FIFO, nomor PO pembeli, invoice dan surat jalan, piutang, utang, laporan laba', 'scripts/build_app_seo.py:43 (di HEAD a804d454)'),
    ('Altora ERP: penjualan, pembelian, stok, akuntansi, dan pajak', 'scripts/build_app_seo.py:22-24 (di HEAD a804d454)'),
]
