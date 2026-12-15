"""Isi khas kota grup KALTIM-B untuk Tahap 2c (16 Des 2026). Sumber fakta kota: lihat SUMBER. Klaim tentang Altora: lihat CATATAN_KLAIM."""

# Kota: kutai-barat, mahakam-ulu, berau (dilayani dari cabang Samarinda) dan paser (dilayani dari kantor pusat Balikpapan),
# sesuai regions.REGIONS[...]['office']. Tidak ada proyek Altora di keempat kabupaten ini di portofolio_data.py; proyek yang
# disebut hanya contoh jenis pekerjaan di Kalimantan Timur atau di tempat aslinya, ditulis sesuai sumbernya.
# Teks berupa HTML aman: satu-satunya tag adalah <a href="/..."> ke alamat yang ada di sitemap.xml; FAQ tanpa tag.

KOTA = {
  'kutai-barat': dict(
    fakta=[
      ('Kutai Barat beribu kota di Sendawar dan terbentuk dari pemekaran Kabupaten Kutai (UU Nomor 47 Tahun 1999); pada 2013 sebagian wilayahnya '
       'dimekarkan menjadi Kabupaten Mahakam Ulu (UU Nomor 2 Tahun 2013).',
       'https://id.wikipedia.org/wiki/Kabupaten_Kutai_Barat'),
      ('Di Kutai Barat, desa disebut kampung; Melak dan Barong Tongkok termasuk kecamatannya.',
       'https://id.wikipedia.org/wiki/Kabupaten_Kutai_Barat'),
      ('Data BPS yang dikutip RRI (Januari 2026) menempatkan pertambangan dan penggalian sebagai penyumbang terbesar PDRB Kutai Barat, '
       'disusul pertanian, kehutanan, dan perikanan; pemberitaan yang sama memakai sebutan singkat Kubar.',
       'https://rri.co.id/sendawar/investasi/2116113/ketergantungan-sektor-tambang-dinilai-hambat-transformasi-ekonomi-kubar'),
    ],
    halaman={
      'software-house': dict(
        lead='Altora adalah software house yang melayani kontraktor tambang, perkebunan, instansi, dan pemerintahan kampung di Kutai Barat dari cabang Samarinda. '
             'Aplikasi, website, dan dashboard kami susun mengikuti cara kerja di Sendawar maupun di lokasi kerja yang jauh dari kantor.',
        bagian=[
          ('Sistem yang dicari perusahaan dan instansi di Kutai Barat',
           'Menurut data BPS, pertambangan dan penggalian masih menjadi penyumbang terbesar ekonomi Kutai Barat, disusul pertanian, kehutanan, '
           'dan perikanan. Kebutuhan sistemnya mengikuti pola itu. Kontraktor dan pemasok tambang umumnya perlu laporan produksi, status unit, '
           'dan approval pembelian yang bisa dipantau manajemen. Perkebunan dan kelompok tani perlu catatan panen dan kegiatan kebun yang rapi. '
           'Dinas kabupaten dan pemerintahan kampung perlu administrasi dan layanan warga yang tidak lagi bergantung pada berkas kertas. '
           'Contoh sistem untuk sektor ini ada di halaman <a href="/industri/pertambangan">kebutuhan sistem sektor pertambangan</a>.'),
          ('Dikerjakan dari Samarinda, bertemu di Sendawar sesuai jadwal',
           'Kutai Barat kami layani dari cabang Samarinda di Palaran. Sebagian besar pekerjaan berjalan jarak jauh: '
           'rapat kebutuhan dan demo per tahap lewat video call, pertanyaan harian lewat WhatsApp. Untuk menggali alur kerja di awal dan melatih '
           'pengguna menjelang aplikasi dipakai, tim kami datang ke Sendawar atau ke lokasi Anda sesuai jadwal yang disepakati. Pengguna di '
           'kampung atau site yang tidak bisa hadir saat kunjungan dilatih lewat video call. Pertimbangan memilih vendor kami tulis di '
           '<a href="/blog/vendor-aplikasi-lokal-atau-luar-kaltim">artikel tentang vendor lokal dan vendor dari luar daerah</a>.'),
        ],
        faq=[
          ('Pengguna kami tersebar di Sendawar dan beberapa kampung. Bagaimana pelatihannya?',
           'Pelatihan tatap muka kami jadwalkan saat tim datang ke Sendawar atau ke lokasi Anda. Pengguna di kampung yang tidak bisa hadir '
           'dilatih lewat video call, dan dokumentasi aplikasi kami serahkan supaya bisa dibuka lagi saat ada pengguna baru.'),
          ('Kami bukan perusahaan tambang. Apakah Altora juga membuat sistem untuk kebun, dinas, atau usaha di Kutai Barat?',
           'Ya. Selain untuk tambang, kami membuat aplikasi dan website untuk perkebunan, instansi pemerintah, pendidikan, dan usaha. '
           'Pemerintahan kampung juga bisa kami layani. Caranya sama di semua proyek: alur kerja dipetakan dulu bersama calon pengguna, baru '
           'aplikasinya dibuat.'),
          ('Siapa yang mengerjakan proyek untuk klien di Kutai Barat?',
           'Tim in-house Altora yang terdiri dari 13 ahli. Orang yang menggali kebutuhan, merancang, membangun, melatih pengguna, dan memberi '
           'dukungan berada dalam satu tim, dengan satu penanggung jawab yang mendampingi proyek Anda dari awal sampai serah terima.'),
        ],
      ),
      'aplikasi': dict(
        lead='Jasa pembuatan aplikasi di Kutai Barat untuk tim yang bekerja jauh dari kantor: di site tambang, di kebun, dan di kampung. '
             'Catatan lapangan diisi di HP meski sinyal hilang, lalu masuk ke sistem kantor begitu tersambung.',
        bagian=[
          ('Alur lapangan yang umum di Kutai Barat',
           'Di site tambang, aplikasi dipakai untuk laporan per shift, pemeriksaan harian unit, dan pengajuan suku cadang yang perlu disetujui '
           'atasan. Di kebun, petugas mencatat panen, perawatan, dan temuan di blok lengkap dengan foto dan titik lokasi. Di pemerintahan kampung, '
           'aplikasi membantu merekap kegiatan dan pelayanan warga sebelum dilaporkan ke kecamatan atau kabupaten. Setiap alur kami petakan '
           'bersama penggunanya: siapa yang mengisi, siapa yang menyetujui, dan laporan apa yang dibaca pimpinan.'),
          ('Tetap mencatat saat sinyal hilang',
           'Aplikasi HP yang kami buat bisa menyimpan data di perangkat saat tidak ada sinyal, lalu mengirimnya ke dashboard web begitu koneksi '
           'kembali, misalnya saat petugas tiba di mess atau di kantor. Untuk data yang harus terbaca terus dari lahan luas, sensor bisa mengirim '
           'lewat jaringan LoRa tanpa sinyal seluler, seperti <a href="/portofolio/iot-monitoring-lahan-sawit">pemantau cuaca dan kelembapan lahan</a> '
           'yang kami buat untuk perkebunan sawit di Kalimantan Timur. Teknologi yang dipakai kami tentukan setelah melihat kondisi lokasi Anda '
           'di Kutai Barat.'),
        ],
        faq=[
          ('Pengawas kami berpindah antara beberapa site di Kutai Barat. Apakah datanya tetap terpisah per site?',
           'Bisa diatur begitu. Setiap laporan menyimpan site, tanggal, dan pengisinya, dan hak akses dibuat per peran. Pengawas melihat site '
           'yang menjadi tugasnya, sedangkan kantor melihat rekap semua site dalam satu dashboard.'),
          ('Pekerja kebun kami di Kutai Barat banyak yang memakai HP Android lama. Apakah aplikasinya tetap jalan?',
           'Aplikasi kami uji di HP yang memang dipakai tim Anda, termasuk yang spesifikasinya rendah, sebelum dipakai penuh. Bila ada HP '
           'yang terlalu lama, batas minimal perangkat kami sampaikan sejak awal supaya tidak ada pengguna yang tertinggal di tengah jalan.'),
          ('Bisakah aplikasi laporan untuk pemerintahan kampung di Kutai Barat dibuat sederhana?',
           'Bisa. Tampilan dan isian disusun bersama perangkat kampung yang akan memakainya, lalu diuji coba sebelum dipakai penuh. Isian yang '
           'tidak perlu dibuang supaya laporan cepat selesai, dan pelatihan diberikan saat tim kami datang.'),
        ],
      ),
      'website': dict(
        lead='Jasa pembuatan website di Kutai Barat untuk kontraktor, pemasok, usaha, dinas, dan kampung: profil, layanan, berita, dan kontak yang ringan '
             'dibuka di HP dan bisa diperbarui sendiri oleh tim Anda.',
        bagian=[
          ('Siapa yang butuh website di Kutai Barat',
           'Pemasok dan kontraktor yang melayani perusahaan tambang perlu company profile yang menjelaskan bidang usaha, pengalaman, dan kontak, '
           'karena calon klien bisa memeriksa vendor lewat Google sebelum meminta penawaran. Usaha di Barong Tongkok dan Melak, seperti penginapan, '
           'rumah makan, atau bengkel, perlu halaman yang menampilkan lokasi dan jam buka. Dinas dan pemerintahan kampung perlu tempat resmi untuk '
           'pengumuman, layanan, dan dokumen publik. Panduan menyusunnya ada di artikel '
           '<a href="/blog/website-company-profile-prospek">website company profile yang menghasilkan prospek</a>.'),
          ('Dibuka dari HP di kampung, diperbarui dari kantor',
           'Bila pengunjung membuka website dari HP dengan sinyal terbatas, halaman yang berat bisa gagal termuat. Karena itu gambar dan skrip '
           'kami optimalkan supaya halaman tetap cepat di HP. Isi website dikelola lewat CMS, sehingga staf di Sendawar atau di kantor kampung '
           'bisa menambah berita dan foto kegiatan tanpa menunggu developer. Pelatihan pengelolaan konten kami berikan saat serah terima, '
           'di lokasi Anda atau lewat video call.'),
        ],
        faq=[
          ('Bisakah perangkat kampung di Kutai Barat mengisi website kampung sendiri?',
           'Bisa. Website kami lengkapi CMS, jadi perangkat kampung bisa menambah berita, pengumuman, dan foto kegiatan dari komputer atau HP. '
           'Kami melatih pengelolanya, dan akun bisa dibedakan antara penulis dan yang menyetujui terbit.'),
          ('Pemasok kami di Kutai Barat belum boleh menampilkan nama klien. Apa yang bisa ditampilkan di website?',
           'Hal yang bisa dibuktikan sendiri: bidang usaha, alat atau armada yang dimiliki, foto bengkel atau gudang, legalitas perusahaan, dan area '
           'kerja. Pengalaman bisa ditulis sebagai jenis pekerjaan tanpa menyebut nama klien, sampai ada izin untuk menampilkannya.'),
          ('Apakah lokasi usaha di Melak atau Barong Tongkok bisa ditampilkan di peta website?',
           'Bisa. Peta lokasi dipasang di halaman kontak dan disamakan dengan profil Google Bisnis usaha Anda, supaya nama, alamat, dan nomor telepon '
           'yang tampil di website dan di Google Maps sama.'),
        ],
      ),
      'seo': dict(
        lead='Lewat jasa SEO, usaha, pemasok, dan instansi di Kutai Barat bisa muncul di Google dan Google Maps saat orang mencari layanan di Sendawar, '
             'Melak, Barong Tongkok, atau dengan sebutan Kubar.',
        bagian=[
          ('Kubar, Sendawar, atau nama kecamatan',
           'Orang tidak selalu mengetik nama resmi kabupaten. Sebutan Kubar dipakai luas, termasuk di pemberitaan, dan pencari juga bisa langsung '
           'menyebut kecamatan seperti Melak atau Barong Tongkok. Riset kata kunci kami mulai dari bentuk-bentuk itu, lalu kami cek mana yang '
           'benar-benar dicari untuk layanan Anda. Hasilnya dipakai untuk judul, deskripsi, dan isi halaman, tanpa menjejalkan kata kunci yang '
           'membuat tulisan sulit dibaca.'),
          ('Pemasok tambang juga dicari lewat Google',
           'Pembeli jasa di Kutai Barat bukan hanya warga. Bagian pengadaan perusahaan tambang dan perkebunan bisa mencari rental alat, katering, '
           'bengkel, atau jasa angkutan sebelum menghubungi calon pemasok. Untuk usaha seperti ini, profil Google Bisnis yang lengkap, halaman '
           'layanan yang menyebut area kerja, serta nama, alamat, dan nomor telepon yang sama di semua tempat membantu calon klien menemukan dan '
           'memercayai usaha Anda. Perkembangannya kami laporkan berkala dengan bahasa yang mudah dipahami.'),
        ],
        faq=[
          ('Apakah ulasan pelanggan di Google Maps penting untuk usaha di Sendawar?',
           'Penting, karena ulasan ikut dibaca calon pelanggan sebelum datang atau menelepon. Mintalah ulasan dari pelanggan sungguhan setelah '
           'layanan selesai, lalu balas dengan sopan, termasuk ulasan yang berisi keluhan. Ulasan palsu melanggar kebijakan Google dan sebaiknya dihindari.'),
          ('Usaha kami melayani site tambang, bukan pembeli di toko. Apakah SEO tetap berguna?',
           'Berguna, karena calon klien perusahaan bisa memeriksa nama dan layanan Anda di Google sebelum meminta penawaran. Website yang jelas dan '
           'profil Google Bisnis yang lengkap menunjukkan usaha yang aktif dan mudah dihubungi.'),
          ('Bagaimana usaha di kampung tanpa nama jalan tampil di Google Maps?',
           'Pin lokasi bisa ditentukan langsung di peta, lalu alamat ditulis dengan nama kampung, kecamatan, dan Kabupaten Kutai Barat. Penulisannya '
           'perlu sama di profil Google Bisnis, website, dan media lain, supaya Google mengenalinya sebagai satu usaha.'),
        ],
      ),
      'starlink': dict(
        lead='Jasa pasang Starlink di Kutai Barat untuk kantor kampung, kantor kebun, mess, dan pos tambang yang jauh dari jaringan kabel. '
             'Tim kami berangkat dari cabang Samarinda untuk survei, memasang tiang dan grounding, lalu mengatur Wi-Fi di lokasi.',
        bagian=[
          ('Kantor kampung dan layanan warga',
           'Di kantor kampung, Starlink dipakai untuk mengirim laporan, mengurus administrasi daring, dan menyediakan Wi-Fi di balai saat ada '
           'kegiatan. Kit Standard dengan Router 3 atau Router Mini biasanya cukup untuk satu bangunan. Bila kantor dikelilingi pohon tinggi, '
           'antena dinaikkan dengan tiang atau dipindah ke titik yang pandangan langitnya terbuka, lalu kabel dirapikan ke dalam ruangan. '
           'Setelah terpasang, koneksi diuji bersama petugas kampung di lokasi.'),
          ('Kebun, mess, dan pos tambang',
           'Di kantor kebun dan pos tambang Kutai Barat, kondisi lapangan lebih berat. Starlink Performance (Gen 3) dibuat untuk angin kencang, '
           'panas, dan getaran, sedangkan kit Enterprise membawa kabel 50 meter yang dapat dihubungkan ke router milik Anda, '
           'berguna bila titik antena jauh dari ruangan. Untuk mess dengan beberapa bangunan, Wi-Fi disebar dengan mesh atau access point outdoor. '
           'Lokasi tanpa listrik PLN bisa memakai panel surya dan baterai, dengan kapasitas yang disesuaikan dengan pemakaian kit dan Wi-Fi.'),
        ],
        faq=[
          ('Kampung kami punya tiang atau menara bekas antena radio. Bisakah dipakai untuk Starlink?',
           'Bisa dipertimbangkan. Saat survei kami periksa kekuatan dan ketinggiannya, apakah aman dipanjat dan dipasangi dudukan, serta '
           'jarak kabel ke ruangan. Bila tidak layak, tiang baru dipasang di titik yang pandangan langitnya terbuka.'),
          ('Pos kebun kami di Kutai Barat sering kosong. Bagaimana antena dan router dijaga?',
           'Dudukan antena dikencangkan di tiang atau atap, kabel dirapikan sepanjang jalurnya, dan router ditempatkan di ruangan yang bisa '
           'dikunci. Bila lokasi perlu dipantau, CCTV bisa dipasang sekaligus dengan rekaman tersimpan di NVR setempat.'),
          ('Perangkat kampung kami belum pernah memakai Starlink. Apa yang diajarkan saat serah terima?',
           'Pelatihan singkat diberikan saat serah terima, misalnya cara melihat status koneksi, menyalakan ulang perangkat, dan memeriksa '
           'sambungan kabel. Serah terima dicatat dalam berita acara, dan pertanyaan sesudahnya bisa disampaikan lewat WhatsApp.'),
        ],
      ),
    },
  ),

  'mahakam-ulu': dict(
    fakta=[
      ('Mahakam Ulu dibentuk pada 2013 dari pemekaran Kabupaten Kutai Barat (UU Nomor 2 Tahun 2013), beribu kota Ujoh Bilang di Kecamatan Long Bagun, '
       'terletak di hulu Sungai Mahakam sebagai kabupaten paling barat di Kalimantan Timur, dan berbatasan dengan Malaysia di sekitar Kecamatan Long Apari.',
       'https://id.wikipedia.org/wiki/Kabupaten_Mahakam_Ulu'),
      ('Wilayahnya terdiri dari lima kecamatan (Laham, Long Apari, Long Bagun, Long Hubung, Long Pahangai) dan 50 kampung; penduduknya sebagian besar Dayak, '
       'antara lain Kenyah, Kayan, Bahau, dan Penihin, dengan tradisi tari Hudoq.',
       'https://id.wikipedia.org/wiki/Kabupaten_Mahakam_Ulu'),
      ('Sungai Mahakam menjadi penghubung Samarinda dengan kampung-kampung di pedalaman, termasuk Long Bagun; saat air dangkal, kapal hanya bisa menjangkau Long Iram.',
       'https://setkab.go.id/taksi-air-urat-nadi-yang-masih-berdenyut-di-mahakam/'),
      ('Pemberitaan memakai singkatan Mahulu untuk Kabupaten Mahakam Ulu.',
       'https://kaltim.antaranews.com/berita/54667/mahulu-terapkan-subsidi-ongkos-angkutan-sungai'),
    ],
    halaman={
      'software-house': dict(
        lead='Untuk pemerintah kabupaten, sekolah, puskesmas, dan usaha di Mahakam Ulu, software house Altora bekerja dari cabang Samarinda. Kami membuat aplikasi '
             'dan website yang ringan, mudah dipelajari, dan bisa dikembangkan bertahap dari Ujoh Bilang sampai kampung di perbatasan.',
        bagian=[
          ('Lima kecamatan, satu gambaran untuk pimpinan',
           'Mahakam Ulu terdiri dari lima kecamatan dan 50 kampung di sepanjang hulu Sungai Mahakam, sampai perbatasan Malaysia di Long Apari. '
           'Data dari tempat sejauh itu paling berguna bila terkumpul di satu sistem yang bisa dibaca dari Ujoh Bilang: rekap per kampung, '
           'per kecamatan, dan per dinas. Contoh pekerjaan sejenis yang pernah kami buat adalah '
           '<a href="/portofolio/dashboard-geospasial-dapodik">dashboard geospasial DAPODIK</a> untuk Diskominfosandi Kabupaten Barito Utara, '
           'yang memetakan sekolah dan indikatornya per wilayah.'),
          ('Kunjungan yang direncanakan, pekerjaan yang tidak berhenti',
           'Perjalanan dari Samarinda ke hulu Mahakam banyak memakai jalur sungai, dan saat air dangkal kapal hanya bisa sampai Long Iram. Karena itu '
           'kunjungan tim kami ke Ujoh Bilang atau kampung lain kami rencanakan untuk hal yang memang perlu tatap muka: menggali kebutuhan di awal '
           'dan melatih pengguna. Di antara kunjungan, pengembangan berjalan dari cabang Samarinda dengan demo per tahap lewat video call, dan '
           'pertanyaan pengguna dijawab lewat WhatsApp.'),
        ],
        faq=[
          ('Bagaimana jika kunjungan tim ke Ujoh Bilang harus diundur karena kondisi sungai?',
           'Pekerjaan tetap berjalan. Demo per tahap dan rapat dilakukan lewat video call, pertanyaan pengguna dijawab lewat WhatsApp, lalu jadwal '
           'kunjungan untuk pelatihan atau diskusi lanjutan kami sepakati ulang bersama Anda.'),
          ('Data di dinas kami di Mahakam Ulu masih tersebar di berkas dan spreadsheet. Dari mana mulainya?',
           'Biasanya dari satu jenis data yang paling sering diminta pimpinan, misalnya rekap per kampung. Format datanya disepakati dulu, lalu '
           'dinas lain menyusul dengan format yang sama. Urutan pekerjaan dan jadwal tiap tahap kami tulis di penawaran.'),
          ('Bagaimana kalau pegawai yang sudah dilatih dimutasi ke kecamatan lain di Mahakam Ulu?',
           'Dokumentasi aplikasi kami serahkan, dan pengguna pengganti bisa dilatih lewat video call sesuai kesepakatan dukungan. Kepemilikan kode '
           'sumber, data, dan akses server ditulis di kontrak, jadi aplikasi tetap bisa dirawat walau ada pergantian orang di dinas.'),
        ],
      ),
      'aplikasi': dict(
        lead='Jasa pembuatan aplikasi di Mahakam Ulu untuk layanan publik dan kerja lapangan: laporan dari kampung, pencatatan di sekolah dan '
             'puskesmas, sampai barang yang dikirim lewat sungai. Aplikasi tetap bisa diisi tanpa sinyal, lalu menyinkronkan data saat tersambung.',
        bagian=[
          ('Laporan dari 50 kampung tanpa membawa berkas',
           'Tanpa aplikasi, laporan dari kampung yang jauh bisa tertahan sampai ada orang yang berangkat ke Ujoh Bilang. Dengan aplikasi HP, '
           'petugas kampung, sekolah, atau puskesmas mengisi laporan di tempat, lengkap dengan foto bukti, lalu data terkirim begitu ada koneksi. '
           'Di Ujoh Bilang, dinas membaca rekapnya per kampung dan per kecamatan, dan bisa menyetujui atau mengembalikan laporan tanpa surat-menyurat '
           'bolak-balik. Hak akses dibuat per peran, sehingga tiap petugas hanya melihat bagiannya.'),
          ('Barang dan perjalanan di sepanjang sungai',
           'Sungai Mahakam adalah jalur penghubung antara Samarinda dan kampung di pedalaman, termasuk Long Bagun. Untuk barang yang dikirim ke '
           'kampung, aplikasi bisa mencatat apa yang dimuat, kapan berangkat, dan siapa yang menerima, dengan foto dan tanda tangan penerima di HP. '
           'Untuk komunikasi kapal, kami pernah memasang radio marine VHF bagi transportasi di <a href="/portofolio/fleet-radio-kapal">perairan Mahakam</a>, '
           'bersama GPS tracker untuk armada logistik tambang di Kalimantan Timur. Bila armada Anda memakai GPS tracker, posisinya bisa tampil di dashboard yang sama.'),
        ],
        faq=[
          ('Bisakah petugas puskesmas di kampung hulu mengisi laporan tanpa internet?',
           'Bisa. Laporan kegiatan, stok obat, dan foto bukti tetap tersimpan di HP walau tanpa sinyal, kemudian terkirim ke sistem dinas begitu HP '
           'tersambung. Petugas tidak perlu mengetik ulang laporan yang sama saat berada di Ujoh Bilang.'),
          ('Apakah aplikasi bisa mencatat serah terima barang yang dikirim ke kampung lewat sungai?',
           'Bisa. Pengirim mencatat muatan dan waktu berangkat, lalu penerima di kampung mengonfirmasi dengan foto dan tanda tangan di HP. Bila '
           'sinyal belum ada saat barang tiba, konfirmasi tersimpan dan terkirim kemudian.'),
          ('Bisakah laporan dari kampung di Mahakam Ulu dilengkapi titik lokasi?',
           'Bisa. Saat laporan dibuat, HP mencatat titik lokasi dan waktunya, lalu laporan bisa ditampilkan di peta per kampung. Ketelitian GPS bisa '
           'berkurang di bawah pepohonan rapat, jadi titik lokasi dipakai sebagai keterangan pendukung, bukan satu-satunya bukti.'),
        ],
      ),
      'website': dict(
        lead='Untuk dinas, kecamatan, kampung, dan usaha di Mahakam Ulu, jasa pembuatan website kami mencakup pengumuman, layanan, dokumen, serta profil daerah dan budayanya, '
             'dalam halaman yang cepat dibuka di HP dan mudah diperbarui dari Ujoh Bilang.',
        bagian=[
          ('Wajah resmi daerah di hulu Mahakam',
           'Bagi pegawai yang akan bertugas, keluarga di kota lain, atau calon pengunjung, website dinas dan kampung bisa menjadi gambaran pertama '
           'tentang Mahakam Ulu. Isinya perlu menjawab hal yang praktis: alamat dan jam layanan kantor, cara mengurus dokumen, pengumuman terbaru, '
           'dan kontak yang aktif. Profil budaya, seperti tradisi masyarakat Dayak Kenyah, Kayan, Bahau, dan Penihin serta tari Hudoq, layak '
           'mendapat halaman sendiri dengan foto yang tertata. Kebutuhan website instansi lainnya kami bahas di halaman '
           '<a href="/industri/pemerintahan">website dan aplikasi untuk pemerintahan</a>.'),
          ('Diperbarui dari Ujoh Bilang, dibaca dari mana saja',
           'Isi website dikelola lewat CMS, sehingga admin di Ujoh Bilang bisa menerbitkan berita dan pengumuman tanpa menunggu developer. '
           'Kontributor dari kecamatan bisa diberi akun untuk mengirim tulisan dan foto, lalu admin meninjaunya sebelum terbit. Foto kegiatan '
           'dan budaya biasanya berukuran besar, jadi gambar kami optimalkan agar halaman tetap cepat dibuka di HP. Pelatihan admin kami jadwalkan '
           'saat tim datang, dan pertanyaan sesudahnya dijawab lewat WhatsApp.'),
        ],
        faq=[
          ('Bisakah kontributor di kecamatan mengirim berita ke website kabupaten?',
           'Bisa. Setiap kontributor mendapat akun untuk menulis dan mengunggah foto, sedangkan admin di dinas meninjau dan menerbitkannya. '
           'Alur tulis, tinjau, lalu terbitkan ini menjaga isi tetap rapi walau penulisnya tersebar di lima kecamatan Mahakam Ulu.'),
          ('Video tari Hudoq sebaiknya disimpan di server website atau di tempat lain?',
           'Sebaiknya diunggah ke layanan video, lalu disematkan di halaman website. Dengan begitu server website tidak terbebani dan '
           'halaman tetap ringan. Foto kegiatan kami kompres dan sesuaikan ukurannya untuk layar HP.'),
          ('Bisakah warga di kampung Mahakam Ulu mengunduh formulir dan peraturan dari website dinas?',
           'Bisa. Formulir, peraturan, dan pengumuman diunggah sebagai dokumen yang bisa dicari dan diunduh, dikelompokkan per jenis dan tahun. '
           'Ukuran berkas sebaiknya dijaga kecil supaya tetap bisa diunduh dari HP dengan koneksi terbatas.'),
        ],
      ),
      'seo': dict(
        lead='Jasa SEO untuk instansi dan usaha di Mahakam Ulu, supaya informasi yang benar muncul di Google saat orang mencari Mahulu, Ujoh Bilang, '
             'Long Bagun, atau kampung tujuan mereka.',
        bagian=[
          ('Mahakam Ulu, Mahulu, dan nama kampung',
           'Nama daerah ini ditulis dengan beberapa cara. Selain nama resmi, pemberitaan memakai singkatan Mahulu, dan pencari bisa langsung mengetik '
           'nama kecamatan atau kampung, misalnya Long Bagun, Long Hubung, atau Long Pahangai. Riset kata kunci kami mencatat '
           'bentuk-bentuk itu, lalu menempatkan nama resmi di judul dan sebutan lain secara wajar di isi halaman. Penulisan nama tempat juga kami '
           'samakan di seluruh website supaya Google mengenali bahwa semuanya merujuk ke daerah yang sama.'),
          ('Kantor di Ujoh Bilang harus mudah ditemukan',
           'Pegawai baru, tamu dinas, atau warga dari kampung lain bisa mengandalkan Google Maps untuk menemukan kantor di Ujoh Bilang. Pin yang '
           'salah atau jam layanan yang usang membuat orang datang ke tempat yang keliru. SEO lokal memperbaiki hal dasar ini: profil Google Bisnis '
           'untuk tiap kantor, alamat dan nomor telepon yang sama dengan website, serta halaman layanan yang menjawab pertanyaan yang benar-benar '
           'diajukan warga.'),
        ],
        faq=[
          ('Website dinas di Mahakam Ulu bukan usaha. Apakah tetap perlu SEO?',
           'Perlu, karena warga dan pegawai mencari informasi layanan lewat Google, misalnya syarat mengurus dokumen atau jam buka kantor. SEO membantu '
           'halaman resmi dinas mudah ditemukan dan terbaca jelas, sehingga informasi yang benar tidak kalah oleh sumber lain yang belum tentu akurat.'),
          ('Lokasi kantor kami di Ujoh Bilang salah di Google Maps. Bisakah diperbaiki?',
           'Bisa. Kami bantu memeriksa profil Google Bisnis kantor Anda, memperbaiki pin, alamat, jam layanan, dan nomor telepon, lalu menyamakannya '
           'dengan website. Perubahan di Google Maps biasanya perlu waktu untuk ditinjau sebelum tampil.'),
          ('Apakah SEO bisa membantu memperkenalkan budaya dan wisata Mahakam Ulu?',
           'Bisa membantu, lewat halaman dan artikel yang menjawab pertanyaan orang, misalnya tentang tradisi tari Hudoq atau cara menuju kampung '
           'tertentu. Kami tidak menjanjikan peringkat, tetapi melaporkan perkembangan kunjungan dan kata kunci secara berkala.'),
        ],
      ),
      'starlink': dict(
        lead='Jasa pasang Starlink di Mahakam Ulu untuk kantor kampung, sekolah, puskesmas, dan pos lapangan di sepanjang hulu Mahakam. Tim kami '
             'dari cabang Samarinda menyusun rencana pemasangan dari titik lokasi dan foto yang Anda kirim, lalu datang untuk survei dan pemasangan.',
        bagian=[
          ('Kit yang ringkas untuk dibawa ke hulu',
           'Untuk pos lapangan dan pemakaian yang berpindah, Starlink Mini cocok karena ringkas, Wi-Fi-nya sudah terintegrasi di antena, dan dayanya '
           'DC sehingga bisa dari aki atau power bank. Starlink Mini X menambah Router Mini untuk jangkauan Wi-Fi yang lebih luas dan membawa pipe '
           'adapter, flat mount, serta kabel DC 15 meter. Untuk kantor yang tetap, kit Standard biasanya lebih sesuai. Tipe pastinya kami tentukan '
           'setelah melihat lokasi di Mahakam Ulu dan kebutuhan penggunanya.'),
          ('Sekolah, puskesmas, dan kantor kampung',
           'Di sekolah dan puskesmas, Wi-Fi perlu menjangkau ruang guru, ruang kelas, atau ruang layanan, bukan hanya satu titik. Kami pasang '
           'repeater, mesh, atau access point sesuai denah bangunan. Bila listrik PLN terbatas, pasokan dari panel surya dan baterai kami rancang '
           'sesuai jam pemakaian dan beban perangkat. Kantor yang sudah punya koneksi lain bisa menjadikan Starlink cadangan lewat router '
           'dual-WAN, supaya layanan tetap berjalan saat salah satu jalur terganggu.'),
        ],
        faq=[
          ('Beberapa kampung di Mahakam Ulu ingin memasang Starlink. Bisakah dikerjakan dalam satu perjalanan tim?',
           'Bisa dibicarakan. Bila beberapa kampung atau instansi di sepanjang sungai memasang dalam waktu berdekatan, urutan lokasi dan '
           'jadwalnya kami susun bersama Anda, termasuk perlengkapan untuk tiap titik. Kesepakatannya dilakukan lewat WhatsApp.'),
          ('Apa yang perlu disiapkan sekolah atau puskesmas sebelum tim pemasang datang?',
           'Kirim titik lokasi, foto bangunan, sumber listrik yang tersedia, dan ruangan yang perlu Wi-Fi lewat WhatsApp, lalu tunjuk satu '
           'penanggung jawab di lokasi. Dari data itu kami menentukan perlengkapan yang dibawa, supaya tidak ada yang kurang saat tim tiba.'),
          ('Siapa yang membantu bila koneksi bermasalah setelah tim kembali ke Samarinda?',
           'Kendala kami cek jarak jauh lebih dulu lewat WhatsApp. Bila masalahnya perlu ditangani langsung di Mahakam Ulu, kunjungan teknisi '
           'dijadwalkan bersama Anda, dengan memperhitungkan kondisi perjalanan ke lokasi.'),
        ],
      ),
    },
  ),

  'berau': dict(
    fakta=[
      ('Berau beribu kota di Tanjung Redeb; di utara dan barat berbatasan dengan Kalimantan Utara, di selatan dengan Kutai Timur, dan di timur dengan laut. '
       'Tanjung Redeb berbatasan dengan Gunung Tabur, Sambaliung, dan Teluk Bayur.',
       'https://id.wikipedia.org/wiki/Kabupaten_Berau'),
      ('Berau terdiri dari 13 kecamatan, termasuk kecamatan kepulauan Pulau Derawan dan Maratua.',
       'https://id.wikipedia.org/wiki/Kabupaten_Berau'),
      ('Kepulauan Derawan, antara lain Derawan, Maratua, Sangalaki, dan Kakaban, dikenal sebagai tujuan wisata selam, termasuk bagi wisatawan mancanegara; '
       'resort dan penginapan umumnya berada di tepi pantai.',
       'https://id.wikipedia.org/wiki/Kepulauan_Derawan'),
      ('Rencana Umum Penanaman Modal Kabupaten Berau 2023-2025 mencatat pertambangan dan penggalian, terutama batu bara, sebagai penyumbang terbesar '
       'ekonomi Berau, kelapa sawit sebagai tanaman perkebunan paling luas, serta pertanian dan pariwisata sebagai sektor andalan.',
       'https://dpmptsp.beraukab.go.id/profil/download/1722006255_a1b26f531fe1c8cd9a7e.pdf'),
    ],
    halaman={
      'software-house': dict(
        lead='Software house Altora melayani perusahaan tambang, perkebunan sawit, usaha pelabuhan, dan pariwisata di Berau dari cabang Samarinda. Dari Tanjung '
             'Redeb sampai Pulau Derawan dan Maratua, kami membuat aplikasi, website, dan SEO yang mengikuti cara kerja tiap sektor.',
        bagian=[
          ('Tambang, sawit, dan wisata dalam satu kabupaten',
           'Dokumen rencana penanaman modal Kabupaten Berau mencatat pertambangan, terutama batu bara, sebagai penyumbang terbesar ekonominya, '
           'kelapa sawit sebagai tanaman perkebunan paling luas, serta pertanian dan pariwisata sebagai sektor andalan. Kebutuhan sistemnya '
           'berbeda-beda. Tambang dan kontraktornya perlu laporan produksi, data armada, dan approval. Kebun sawit perlu pencatatan panen dan '
           'karyawan. Penginapan dan operator wisata di Kepulauan Derawan perlu website dan reservasi yang rapi. Masing-masing kami bangun sesuai '
           'alurnya, bukan memaksakan satu paket untuk semua.'),
          ('Dikerjakan dari Samarinda, bertemu di Tanjung Redeb',
           'Berau kami layani dari cabang Samarinda. Rapat kebutuhan, demo per tahap, dan dukungan lanjutan berjalan lewat video call dan WhatsApp, '
           'sehingga proyek tidak menunggu jadwal perjalanan. Untuk diskusi awal dan pelatihan pengguna, tim kami datang ke Tanjung Redeb atau '
           'ke lokasi kerja Anda sesuai jadwal yang disepakati. Untuk perangkat di lokasi, seperti jaringan, CCTV, dan '
           '<a href="/jual-starlink-berau">kit Starlink</a>, tim lapangan kami juga melayani Berau sebagai bagian dari wilayah Kalimantan Timur.'),
        ],
        faq=[
          ('Grup usaha kami punya site tambang dan penginapan di Berau. Bisakah ditangani satu vendor?',
           'Bisa. Aplikasi operasional untuk site, website dan SEO untuk penginapan, serta pengadaan dan pemasangan perangkat seperti jaringan dan '
           'Starlink dikerjakan tim Altora. Tiap kebutuhan tetap dirancang sesuai alurnya, dengan satu penanggung jawab untuk koordinasi.'),
          ('Usaha kami di Berau mulai merambah pariwisata. Website dulu atau aplikasi reservasi dulu?',
           'Biasanya website dulu, karena itu yang pertama dilihat calon tamu: informasi lengkap dan kontak WhatsApp yang aktif. Setelah itu '
           'reservasi, jadwal antar-jemput, dan laporan untuk pemilik bisa dibuat bertahap. Urutannya kami bahas bersama Anda saat '
           'konsultasi.'),
          ('Bisakah instansi di Berau dibuatkan peta informasi daerah, misalnya untuk wisata?',
           'Bisa. Contoh sejenis adalah POMPy BATARA, portal peta tematik yang kami buat untuk Diskominfosandi Kabupaten Barito Utara dan '
           'menyatukan data dari berbagai perangkat daerah. Untuk wisata, peta bisa memuat lokasi pulau, dermaga, dan fasilitas yang datanya dikelola dinas.'),
        ],
      ),
      'aplikasi': dict(
        lead='Jasa pembuatan aplikasi di Berau untuk operasional tambang dan hauling, kebun sawit, dermaga, serta penginapan di pulau. Aplikasi '
             'web dan HP disusun mengikuti alur kerja Anda, termasuk tim yang bekerja bergiliran shift dan jauh dari kantor di Tanjung Redeb.',
        bagian=[
          ('Site tambang, kebun, dan dermaga',
           'Di site tambang dan jalur hauling, aplikasi menggantikan laporan shift di kertas: produksi, status unit, kejadian, dan pengajuan yang '
           'menunggu persetujuan. Di kebun sawit, petugas mencatat panen dan perawatan per blok dari HP. Di dermaga, catatan muatan dan jadwal '
           'kapal atau tongkang bisa dibaca kantor tanpa menunggu rekap manual. Bila armada sudah memakai GPS, posisinya bisa ditampilkan di '
           'dashboard yang sama. Contoh alurnya ada di artikel '
           '<a href="/blog/fleet-management-logistik-tambang">fleet management untuk logistik dan tambang</a>.'),
          ('Penginapan dan operator wisata di kepulauan',
           'Bagi penginapan dan operator wisata di Derawan dan Maratua, aplikasi bisa menyatukan reservasi, jadwal kedatangan, daftar tamu per '
           'perahu, dan stok kebutuhan harian dalam satu tempat yang dibuka dari HP staf di pulau maupun di kantor. Bila sistem reservasi yang ada '
           'di pasaran sudah cukup, kami sampaikan apa adanya. Aplikasi khusus baru kami sarankan bila alurnya memang tidak tertampung di sistem jadi.'),
        ],
        faq=[
          ('Bisakah laporan shift dari site tambang di Berau langsung masuk ke dashboard kantor?',
           'Bisa. Pengawas mengisi laporan di HP, termasuk foto dan lokasi, lalu data terkirim ke dashboard begitu ada koneksi. Laporan yang perlu '
           'persetujuan diteruskan ke atasan lewat notifikasi, dan rekap harian tersusun tanpa diketik ulang.'),
          ('Penginapan kami di Maratua: perlu aplikasi khusus atau cukup sistem reservasi yang sudah ada?',
           'Kalau alurnya umum, sistem yang ada di pasaran mungkin sudah cukup, dan kami akan mengatakannya. Aplikasi khusus lebih tepat bila Anda '
           'perlu menggabungkan reservasi dengan antar-jemput perahu, stok, atau laporan ke pemilik yang tidak tersedia di sistem jadi.'),
          ('Armada hauling kami di Berau sudah memakai GPS tracker. Bisakah datanya masuk ke aplikasi baru?',
           'Biasanya bisa, tergantung perangkat dan akses datanya. Kami cek dulu merek perangkat dan cara datanya diambil, lalu posisi dan status '
           'unit ditampilkan bersama laporan operasional di satu dashboard.'),
        ],
      ),
      'website': dict(
        lead='Jasa pembuatan website di Berau untuk penginapan, operator selam dan trip, usaha di Tanjung Redeb, serta perusahaan dan instansi. '
             'Foto pulau dan laut tampil tajam, halaman tetap cepat di HP, dan calon tamu bisa langsung bertanya lewat WhatsApp.',
        bagian=[
          ('Website untuk wisata Derawan dan Maratua',
           'Kepulauan Derawan dikenal sebagai tujuan selam, termasuk bagi wisatawan mancanegara. Calon tamu umumnya merencanakan perjalanan dari '
           'jauh, jadi website penginapan atau operator trip perlu menjawab pertanyaan mereka lebih dulu: cara menuju pulau, pilihan kamar dan '
           'kegiatan, fasilitas, aturan menginap, dan kontak yang cepat membalas. Halaman yang jelas membantu tamu memutuskan lebih cepat, '
           'dan jadwal atau ketentuan khusus saat musim ramai bisa diumumkan di sana.'),
          ('Perusahaan dan instansi di Tanjung Redeb',
           'Di luar pariwisata, kontraktor tambang, pemasok, perusahaan perkebunan, dan usaha pelabuhan di Berau perlu company profile yang bisa '
           'diperiksa calon klien dan mitra. Instansi perlu website resmi untuk berita, layanan, dan dokumen. Semua website kami lengkapi CMS '
           'supaya isinya bisa diperbarui sendiri oleh staf di Tanjung Redeb, dan domain serta SSL kami bantu urus. Cakupan lengkapnya ada di halaman '
           '<a href="/services/website-seo">layanan website dan SEO</a>.'),
        ],
        faq=[
          ('Bagaimana website penginapan di Pulau Derawan bisa mengurangi pertanyaan berulang di WhatsApp?',
           'Tulis jawaban atas pertanyaan yang paling sering masuk: cara menuju pulau, foto kamar, fasilitas, aturan menginap, dan peta lokasi. '
           'Bila ada paket selam atau trip, jelaskan apa saja yang termasuk. Tombol WhatsApp tetap dipasang untuk pertanyaan yang belum terjawab.'),
          ('Bisakah tamu memesan langsung dari website penginapan kami di Berau?',
           'Bisa, dalam beberapa bentuk: formulir permintaan menginap, tombol WhatsApp yang membawa pesan berisi tanggal dan jumlah tamu, atau '
           'aplikasi reservasi yang dibuat khusus dan terhubung ke data kamar. Pilihannya kami sesuaikan dengan cara Anda mengelola kamar sekarang.'),
          ('Apakah foto bawah laut beresolusi tinggi membuat website lambat?',
           'Tidak bila ukurannya disiapkan dengan benar. Gambar kami optimalkan dan sesuaikan untuk layar HP, sehingga foto Derawan dan Maratua '
           'tetap tajam tetapi halaman cepat terbuka, termasuk bagi pengunjung dengan koneksi terbatas.'),
        ],
      ),
      'seo': dict(
        lead='Jasa SEO di Berau untuk penginapan, operator trip, toko, dan jasa supaya ditemukan di Google dan Google Maps saat orang mencari '
             'Derawan, Maratua, Tanjung Redeb, atau kecamatan di sekitarnya.',
        bagian=[
          ('Calon tamu mencari nama pulau',
           'Calon tamu bisa mengetik nama pulau atau kegiatannya, seperti Derawan, Maratua, Sangalaki, atau Kakaban, tanpa menyebut Berau sama '
           'sekali. Riset kata kunci kami memetakan bentuk pencarian itu, lalu menyusun halaman yang menjawab pertanyaan nyata: cara menuju pulau, '
           'pilihan kamar, dan kegiatan yang tersedia. Halaman per pulau dibuat bila Anda memang punya layanan atau informasi yang berbeda di tiap '
           'pulau, sehingga setiap halaman punya alasan untuk dikunjungi.'),
          ('Usaha di Tanjung Redeb dan sekitarnya di Google Maps',
           'Tanjung Redeb berbatasan langsung dengan Gunung Tabur, Sambaliung, dan Teluk Bayur. Usaha di kecamatan-kecamatan ini bisa dicari dengan '
           'nama Tanjung Redeb maupun nama kecamatannya. Untuk bengkel, katering, toko, atau jasa yang melayani warga dan pekerja tambang, profil '
           'Google Bisnis yang lengkap dan alamat yang ditulis sama di website dan di Google Maps membantu usaha Anda muncul di pencarian sekitar. '
           'Perkembangannya kami laporkan berkala.'),
        ],
        faq=[
          ('Bagaimana penginapan di Derawan bisa muncul saat orang mencari nama pulaunya saja?',
           'Sebut nama pulau secara wajar di judul, deskripsi, dan isi halaman, lalu tulis halaman yang menjawab pertanyaan calon tamu '
           'tentang pulau itu, seperti cara menuju ke sana dan kegiatan yang tersedia. Banyak penginapan bersaing di pencarian yang sama, '
           'jadi hasilnya bertahap.'),
          ('Usaha kami di Teluk Bayur sering ditulis berada di Tanjung Redeb. Alamat mana yang dipakai?',
           'Pakai alamat resmi sesuai lokasi usaha, lalu tulis sama persis di website, profil Google Bisnis, dan media lain. Bila Anda juga melayani '
           'Tanjung Redeb, sebutkan sebagai area layanan, bukan dengan mengubah alamat.'),
          ('Penginapan kami ada di pulau. Perlukah profil Google Bisnis?',
           'Perlu. Calon tamu sering membuka peta untuk melihat letak penginapan terhadap pantai atau dermaga. Pin yang tepat, foto asli, nomor '
           'WhatsApp, dan tautan ke website membantu mereka memilih. Tulis alamat lengkap sampai nama pulau dan kecamatannya di Kabupaten Berau.'),
        ],
      ),
      'starlink': dict(
        lead='Jasa pasang Starlink di Berau untuk penginapan di Derawan dan Maratua, kapal wisata dan kapal kerja, kantor kebun sawit, serta site '
             'tambang. Tim kami dari cabang Samarinda datang untuk survei, memasang dudukan dan grounding, lalu mengatur Wi-Fi untuk kamar tamu dan area kerja.',
        bagian=[
          ('Penginapan di Derawan dan Maratua',
           'Di penginapan pulau, Wi-Fi perlu menjangkau cottage dan teras yang letaknya terpisah, bukan hanya meja resepsionis. Saat survei kami '
           'mencari titik dengan pandangan langit terbuka, lalu menyebar sinyal dengan access point outdoor atau mesh ke setiap bangunan. Bila penginapan '
           'sudah punya koneksi lain, Starlink bisa dipasang sebagai jalur kedua dengan failover otomatis. Sumber listrik kami cek dulu, karena kit '
           'dan perangkat Wi-Fi perlu daya yang stabil sepanjang hari.'),
          ('Kapal, dermaga, dan site darat',
           'Untuk kapal wisata dan kapal kerja di Berau, Starlink Mini cocok bila kit sering dipindah karena dayanya DC dari aki, sedangkan Starlink '
           'Performance (Gen 2) dipasang permanen dengan wedge mount, kabel 25 meter, dan ethernet 5 meter. Di dermaga, kebun, dan site tambang, '
           'Performance (Gen 3) dibuat untuk angin kencang, panas, dan getaran, dan kit Enterprise dengan kabel 50 meter bisa disambung ke jaringan '
           'kantor. Panduan khusus kapal ada di halaman <a href="/starlink-kapal-tongkang">Starlink kapal dan tongkang</a>.'),
        ],
        faq=[
          ('Penginapan kami di tepi pantai Maratua sering diterpa angin laut. Bagaimana antena dipasang?',
           'Antena dipasang pada tiang atau atap yang kokoh dengan dudukan yang dikencangkan tahan angin, lalu dibumikan. Untuk titik yang '
           'sangat terbuka, Starlink Performance (Gen 3) yang dibuat untuk angin kencang bisa dipertimbangkan. Titik dan jenis dudukannya '
           'kami tentukan saat survei.'),
          ('Penginapan kami juga punya kapal antar-jemput tamu. Bisakah kapalnya ikut dipasangi Starlink?',
           'Bisa, dengan kit yang berbeda dari kit di penginapan. Bila kit kadang dilepas, Starlink Mini dengan daya DC dari aki kapal lebih '
           'praktis; untuk pemasangan permanen, Performance (Gen 2) dengan wedge mount. Keduanya bisa dimasukkan dalam satu penawaran '
           'tertulis.'),
          ('Dermaga kami di Berau ramai kapal dan alat berat. Di mana antena sebaiknya dipasang?',
           'Di titik yang pandangan langitnya terbuka tetapi jauh dari jalur alat berat dan bongkar muat, misalnya atap kantor dermaga atau '
           'tiang tersendiri. Bila titik itu jauh dari ruangan, kit Enterprise dengan kabel 50 meter bisa dipakai. Pilihan akhirnya kami '
           'tentukan saat survei.'),
        ],
      ),
    },
  ),

  'paser': dict(
    fakta=[
      ('Paser adalah kabupaten paling selatan di Kalimantan Timur; berbatasan dengan Kalimantan Selatan dan Kalimantan Tengah di selatan dan barat, '
       'Kutai Barat dan Penajam Paser Utara di utara, serta Selat Makassar di timur.',
       'https://id.wikipedia.org/wiki/Kabupaten_Paser'),
      ('Ibu kota Kabupaten Paser bernama Tana Paser; namanya diubah dari Tanah Grogot melalui Peraturan Pemerintah Nomor 7 Tahun 2013.',
       'https://peraturan.bpk.go.id/Details/5339/pp-no-7-tahun-2013'),
      ('Peraturan Daerah Kabupaten Paser Nomor 9 Tahun 2018 menyebut perkebunan kelapa sawit sebagai tanaman unggulan Kabupaten Paser dan mengatur '
       'tata niaga serta angkutan buah sawit, termasuk pencatatan hasil timbangan TBS tiap anggota oleh petugas kelembagaan pekebun.',
       'https://peraturan.bpk.go.id/Download/184491/9.%20TATA%20NIAGA%20DAN%20PEMBATASAN%20ANGKUTAN%20BUAH%20SAWIT.pdf'),
      ('Paser terdiri dari 10 kecamatan, antara lain Tanah Grogot, Long Ikis, Long Kali, Kuaro, Batu Sopang, dan Muara Komam.',
       'https://id.wikipedia.org/wiki/Kabupaten_Paser'),
    ],
    halaman={
      'software-house': dict(
        lead='Perkebunan sawit, pabrik, kontraktor tambang, dan instansi di Paser dilayani software house Altora dari kantor pusat di Balikpapan Utara. Kami '
             'membuat aplikasi, website, dan dashboard yang mengikuti alur kerja Anda, dari kantor di Tana Paser sampai kebun di kecamatan.',
        bagian=[
          ('Sistem di sekitar kebun sawit Paser',
           'Perda Kabupaten Paser Nomor 9 Tahun 2018 menyebut kelapa sawit sebagai tanaman unggulan daerah. Di sekitar kebun ada rantai kerja yang '
           'panjang: panen di blok, timbangan di loading ramp atau pabrik, angkutan, pembayaran ke pekebun, sampai penggajian karyawan. Semuanya bisa '
           'dicatat di satu sistem, bukan di buku dan spreadsheet yang terpisah. Untuk sisi karyawan, contoh pekerjaan kami adalah '
           '<a href="/portofolio/hris-mobile-payroll">HRIS mobile</a> yang kami buat untuk Bukit Baiduri Energi, tempat absensi, cuti, penggajian, dan slip gaji berjalan dalam satu alur. '
           'Kontraktor tambang dan instansi kabupaten kami layani dengan cara yang sama: alurnya dipetakan dulu, baru dibuat.'),
          ('Dari Balikpapan ke Tana Paser sesuai jadwal',
           'Paser kami layani dari kantor pusat Altora di Balikpapan Utara, kantor kami yang paling dekat. Pengembangan berjalan dari Balikpapan; '
           'demo tiap tahap dan dukungan dilakukan lewat video call dan WhatsApp. Untuk menggali kebutuhan dan melatih pengguna, tim kami datang ke Tana Paser, ke kantor '
           'kebun, atau ke lokasi Anda sesuai jadwal yang disepakati. Anda juga bisa berdiskusi di kantor pusat kami; kabari kami lewat WhatsApp '
           'sebelum datang.'),
        ],
        faq=[
          ('Kebun kami ada di Paser dan Kalimantan Selatan. Apakah perangkat di sisi Kalsel juga bisa dipasang Altora?',
           'Aplikasi web dan HP bisa dipakai di kebun mana pun, termasuk di Kalimantan Selatan. Pengadaan dan pemasangan perangkat oleh tim '
           'kami saat ini khusus Kalimantan Timur, jadi lokasi di Paser bisa kami pasang. Kit Starlink tidak kami layani di luar Kaltim; '
           'untuk perangkat lain di sisi Kalsel, pengiriman bisa dibahas, sedangkan pemasangannya kami bahas per proyek.'),
          ('Apakah aplikasi bisa memakai istilah kerja kebun kami di Paser, seperti afdeling, blok, dan TPH?',
           'Bisa. Nama menu, isian, dan laporan memakai istilah yang sudah dipakai tim Anda. Istilah ini kami catat saat menggali kebutuhan, '
           'supaya mandor dan krani tidak perlu belajar sebutan baru dan laporan tetap mudah dibaca kantor.'),
          ('Bisakah sistem untuk perkebunan di Paser diuji coba di satu afdeling dulu?',
           'Bisa, dan untuk sistem yang lebih besar memang itu saran kami. Selama 2–4 minggu, satu afdeling memakai aplikasi dengan ukuran '
           'keberhasilan yang disepakati, misalnya laporan panen terkirim tepat waktu. Hasilnya dipakai untuk menilai alur sebelum diperluas '
           'ke afdeling lain.'),
        ],
      ),
      'aplikasi': dict(
        lead='Jasa pembuatan aplikasi di Paser untuk alur kerja sawit dan tambang: catatan panen di blok, timbangan TBS, angkutan ke pabrik, '
             'pembayaran anggota koperasi, sampai absensi karyawan kebun. Data diisi di HP di lapangan dan tersusun menjadi laporan untuk kantor.',
        bagian=[
          ('Timbangan dan angkutan TBS yang tercatat',
           'Perda Kabupaten Paser Nomor 9 Tahun 2018 mengatur penimbangan TBS di pabrik atau loading ramp, dan meminta petugas kelembagaan pekebun '
           'mencatat hasil timbangan tiap anggota serta menyampaikan tembusannya ke perusahaan perkebunan. Alur seperti ini cocok dibantu aplikasi: '
           'berat per anggota dan per angkutan dicatat di HP, foto tiket timbang disimpan sebagai bukti, dan rekapnya bisa dibagikan ke anggota dan '
           'perusahaan. Aplikasi membantu pencatatan; ketentuan yang berlaku tetap mengikuti peraturan dan perjanjian Anda.'),
          ('Karyawan kebun, sensor lahan, dan armada',
           'Untuk karyawan kebun dan tambang di Paser, absensi bisa memakai lokasi GPS dari HP, dan data kehadirannya dipakai langsung untuk payroll. '
           'Pilihan metodenya kami bahas di <a href="/blog/absensi-gps-wajah-fingerprint">panduan absensi GPS, wajah, atau fingerprint</a>. '
           'Untuk kondisi lahan, data kelembapan tanah, suhu, dan kelembapan udara dari sensor bisa dibaca di HP petugas, seperti pemantau yang kami buat '
           'untuk perkebunan sawit di Kalimantan Timur. Armada pengangkut juga bisa dipantau posisinya bila memakai GPS tracker.'),
        ],
        faq=[
          ('Bisakah koperasi pekebun di Paser mencatat hasil timbangan per anggota lewat HP?',
           'Bisa. Petugas memilih nama anggota, mengisi berat dari tiket timbang, dan memotret tiketnya sebagai bukti. Data tersimpan di HP bila '
           'sinyal hilang, lalu terkirim ke sistem dan bisa direkap per anggota, per angkutan, atau per periode.'),
          ('Apakah aplikasi bisa menghitung hak tiap anggota koperasi pekebun setelah potongan?',
           'Bisa, mengikuti aturan potongan yang tertulis di perjanjian koperasi atau kelompok Anda. Aturannya kami petakan bersama pengurus, lalu '
           'hasil hitungan bisa diperiksa sebelum dibayarkan dan dicetak sebagai rincian untuk tiap anggota.'),
          ('Apakah karyawan kebun di Paser bisa absen dengan GPS dari afdeling?',
           'Bisa. Absensi mencatat lokasi dan waktu dari HP. Catatan di luar area kerja bisa diatur agar ditandai untuk diperiksa atasan, bukan '
           'langsung ditolak. Bila sinyal di afdeling lemah, data absen tersimpan dulu dan terkirim saat tersambung.'),
        ],
      ),
      'website': dict(
        lead='Jasa pembuatan website di Paser untuk perusahaan perkebunan dan tambang, pemasok, koperasi, usaha di Tana Paser, dan instansi kabupaten: '
             'profil yang jelas, layanan, berita, dan kontak, cepat dibuka di HP dan mudah diperbarui sendiri.',
        bagian=[
          ('Siapa yang butuh website di Paser',
           'Perusahaan perkebunan dan pabrik sawit perlu tempat resmi untuk profil, program kemitraan dengan pekebun, pengumuman, dan lowongan. '
           'Kontraktor dan pemasok yang melayani tambang dan kebun perlu company profile yang bisa diperiksa calon klien, termasuk dari Balikpapan '
           'atau Kalimantan Selatan. Koperasi dan kelompok pekebun bisa memakai website untuk informasi anggota. Usaha di Tana Paser dan kecamatan '
           'seperti Long Ikis atau Kuaro perlu halaman yang menampilkan lokasi, jam buka, dan WhatsApp.'),
          ('Diperbarui sendiri dari kantor di Tana Paser',
           'Website kami lengkapi CMS, sehingga staf di Tana Paser atau di kantor kebun bisa menambah pengumuman, berita, dan foto kegiatan tanpa '
           'menunggu developer. Halaman disusun cepat dibuka di HP, karena calon mitra dan pelamar kerja bisa membukanya dari mana saja. Domain dan '
           'SSL kami bantu urus, dan pelatihan pengelola kami berikan saat serah terima, di lokasi Anda atau di kantor pusat kami di Balikpapan Utara.'),
        ],
        faq=[
          ('Perusahaan sawit kami di Paser bermitra dengan banyak pekebun. Bagaimana website membantu komunikasi dengan mereka?',
           'Website bisa menjadi tempat resmi untuk profil perusahaan, wilayah kerja, program kemitraan dan cara menghubungi bagian yang '
           'menanganinya, serta pengumuman untuk mitra. Informasi yang sering ditanyakan pekebun sebaiknya ditulis jelas supaya tidak hanya '
           'beredar dari mulut ke mulut.'),
          ('Apakah website koperasi pekebun bisa menampilkan informasi khusus anggota?',
           'Bisa. Halaman umum terbuka untuk siapa saja, sedangkan informasi anggota diletakkan di bagian yang memerlukan login. Bila yang dibutuhkan '
           'sudah berupa pencatatan timbangan dan pembayaran, itu lebih tepat dibuat sebagai aplikasi.'),
          ('Usaha kami di Batu Sopang belum punya website. Apakah cukup memakai profil Google Bisnis saja?',
           'Untuk usaha kecil, profil Google Bisnis yang lengkap sudah membantu orang menemukan lokasi dan jam buka. Website menjadi penting bila Anda '
           'perlu menjelaskan layanan lebih rinci, menampilkan contoh pekerjaan, atau melayani klien perusahaan yang ingin memeriksa usaha Anda lebih dulu.'),
        ],
      ),
      'seo': dict(
        lead='Jasa SEO di Paser untuk usaha dan instansi supaya muncul di Google dan Google Maps, baik saat orang mengetik Tana Paser, Tanah Grogot, '
             'maupun nama kecamatan seperti Long Ikis, Kuaro, atau Batu Sopang.',
        bagian=[
          ('Tana Paser atau Tanah Grogot',
           'Sejak Peraturan Pemerintah Nomor 7 Tahun 2013, ibu kota Paser resmi bernama Tana Paser, menggantikan Tanah Grogot. Nama lama masih '
           'dipakai sebagai nama kecamatan, sehingga pencari bisa mengetik keduanya. Dalam riset kata kunci, kami cek bentuk mana yang dipakai untuk '
           'layanan Anda, lalu menulis nama resmi di alamat dan judul, dan menyebut nama lain secara wajar di isi halaman. Yang terpenting, alamat '
           'usaha di website, profil Google Bisnis, dan direktori lain ditulis sama persis.'),
          ('Usaha di kecamatan, bukan hanya di ibu kota',
           'Paser punya sepuluh kecamatan, termasuk Long Ikis, Long Kali, Kuaro, Batu Sopang, dan Muara Komam. Hasil Google Maps ditentukan oleh '
           'kecocokan, jarak, dan seberapa dikenal sebuah usaha, jadi profil Google Bisnis yang lengkap, kategori yang tepat, dan foto lokasi yang '
           'jelas ikut menentukan apakah usaha di kecamatan muncul. Halaman layanan di website menyebut area yang benar-benar Anda layani. '
           'Pekerjaan ini kami kerjakan dari kantor pusat di Balikpapan dan kami laporkan berkala.'),
        ],
        faq=[
          ('Alamat usaha kami di Google masih tertulis Tanah Grogot. Perlu diganti?',
           'Periksa dulu alamat di dokumen resmi usaha Anda. Bila usaha berada di Kecamatan Tanah Grogot, nama itu memang benar. Yang perlu dijaga '
           'adalah keseragaman: penulisan alamat di website, profil Google Bisnis, dan media lain harus sama supaya Google tidak menganggapnya usaha '
           'yang berbeda.'),
          ('Toko kami di Kuaro jarang muncul bila pencarinya berada di Tana Paser. Mengapa?',
           'Jarak antara pencari dan usaha ikut menentukan hasil Google Maps, bersama kecocokan dan seberapa dikenal usaha Anda. Jarak tidak bisa '
           'diubah, tetapi kelengkapan profil, kategori, foto, dan halaman website yang menjelaskan area layanan bisa diperbaiki. Hasilnya tidak bisa dijamin.'),
          ('Nama usaha kami mirip dengan usaha lain di Tana Paser. Bagaimana agar tidak tertukar di Google?',
           'Pakai nama resmi yang sama persis di semua tempat, lengkapi profil Google Bisnis dengan kategori, alamat, dan foto yang khas, lalu tautkan '
           'website ke profil itu. Jangan menambahkan kata kunci ke nama usaha, karena melanggar pedoman Google Bisnis.'),
        ],
      ),
      'starlink': dict(
        lead='Jasa pasang Starlink di Paser untuk kantor kebun, pos timbang dan loading ramp, pabrik sawit, mess karyawan, dan site tambang. Tim '
             'pemasang berangkat dari kantor pusat Altora di Balikpapan Utara untuk survei, memasang dudukan dan grounding, lalu menguji koneksi bersama Anda.',
        bagian=[
          ('Kantor kebun, pos timbang, dan mess',
           'Di kebun, koneksi dibutuhkan di beberapa titik: kantor kebun untuk laporan dan rapat online, pos timbang untuk mengirim data timbangan, '
           'dan mess untuk karyawan. Kit Enterprise, dengan kabel 50 meter yang dapat masuk ke jaringan kantor kebun, memberi keleluasaan memilih '
           'titik antena yang pandangan langitnya terbuka. Wi-Fi ke beberapa bangunan disebar dengan mesh atau access point outdoor, dan '
           'lokasi tanpa listrik PLN bisa memakai panel surya dan baterai.'),
          ('Pabrik dan kantor yang butuh jalur cadangan',
           'Untuk pabrik dan kantor di Paser yang sudah punya koneksi, Starlink bisa menjadi jalur cadangan: router dual-WAN memindahkan koneksi '
           'secara otomatis saat jalur utama terganggu. Bila CCTV ikut dipasang, rekamannya disimpan di NVR di lokasi, sehingga tidak bergantung pada '
           'internet. Untuk site tambang yang jauh dari kota, kit Performance (Gen 3) lebih sesuai karena dirancang untuk area terpencil dan kondisi ekstrem. Untuk aplikasi '
           'pencatatan timbangannya, lihat <a href="/jasa-pembuatan-aplikasi-paser">jasa pembuatan aplikasi Paser</a>.'),
        ],
        faq=[
          ('Bisakah Starlink dipasang di pos timbang atau loading ramp di Paser?',
           'Bisa. Bila pos timbang berupa bangunan kecil, antena dipasang di tiang atau atap dengan pandangan langit terbuka, lalu Wi-Fi diatur untuk '
           'komputer timbangan dan HP petugas. Sumber daya dan grounding kami cek saat survei.'),
          ('Apakah kit Starlink tahan dipasang di atap pabrik kelapa sawit?',
           'Untuk atap yang panas dan bergetar, kami menyarankan Starlink Performance (Gen 3), yang dibuat untuk panas, angin kencang, dan getaran. '
           'Dudukan, jalur kabel, dan grounding disesuaikan dengan struktur atap setelah survei.'),
          ('Bisakah Starlink dan aplikasi pencatatan timbangan dikerjakan dalam satu proyek?',
           'Bisa. Kit Starlink dan Wi-Fi di pos timbang dipasang tim lapangan kami, sedangkan aplikasi pencatatannya dibuat tim pengembang Altora. '
           'Keduanya bisa dimasukkan dalam satu penawaran tertulis dengan satu penanggung jawab.'),
        ],
      ),
    },
  ),
}

SUMBER = {
  'kutai-barat': [
    'https://id.wikipedia.org/wiki/Kabupaten_Kutai_Barat',
    'https://rri.co.id/sendawar/investasi/2116113/ketergantungan-sektor-tambang-dinilai-hambat-transformasi-ekonomi-kubar',
  ],
  'mahakam-ulu': [
    'https://id.wikipedia.org/wiki/Kabupaten_Mahakam_Ulu',
    'https://setkab.go.id/taksi-air-urat-nadi-yang-masih-berdenyut-di-mahakam/',
    'https://kaltim.antaranews.com/berita/54667/mahulu-terapkan-subsidi-ongkos-angkutan-sungai',
  ],
  'berau': [
    'https://id.wikipedia.org/wiki/Kabupaten_Berau',
    'https://id.wikipedia.org/wiki/Tanjung_Redeb,_Berau',
    'https://id.wikipedia.org/wiki/Kepulauan_Derawan',
    'https://dpmptsp.beraukab.go.id/profil/download/1722006255_a1b26f531fe1c8cd9a7e.pdf',
  ],
  'paser': [
    'https://id.wikipedia.org/wiki/Kabupaten_Paser',
    'https://peraturan.bpk.go.id/Details/5339/pp-no-7-tahun-2013',
    'https://peraturan.bpk.go.id/Download/184491/9.%20TATA%20NIAGA%20DAN%20PEMBATASAN%20ANGKUTAN%20BUAH%20SAWIT.pdf',
  ],
}

CATATAN_KLAIM = [
  ('Kutai Barat, Mahakam Ulu, dan Berau dilayani dari cabang Samarinda; Paser dari kantor pusat Balikpapan Utara', 'scripts/regions.py:25, 31, 37, 43 (di HEAD a804d454)'),
  ('Cabang Samarinda di Palaran; kantor pusat di Balikpapan Utara', 'scripts/site_data.py:12, 15; scripts/build_about.py:62 (di HEAD a804d454)'),
  ('Tim datang ke lokasi sesuai jadwal untuk diskusi kebutuhan dan pelatihan pengguna; pengerjaan dan dukungan lanjutan lewat video call dan WhatsApp', 'scripts/build_area.py:36 (di HEAD a804d454)'),
  ('Pengguna yang tidak bisa hadir dilatih lewat video call; pelatihan dan dukungan secara online', 'scripts/build_area.py:43 (di HEAD a804d454)'),
  ('Kabari kami lewat WhatsApp sebelum datang ke kantor pusat', 'scripts/build_local.py:197 (di HEAD a804d454)'),
  ('Tim in-house 13 ahli: analisis, desain, pengembangan, pelatihan, dan dukungan dalam satu tim', 'scripts/build_about.py:64 (di HEAD a804d454)'),
  ('Satu penanggung jawab dari awal sampai serah terima', 'scripts/build_about.py:34 (di HEAD a804d454)'),
  ('Alur kerja dipetakan/dipelajari dulu, baru dibuat', 'scripts/build_local.py:122; scripts/build_about.py:35 (di HEAD a804d454)'),
  ('Dokumentasi diserahkan; aplikasi tetap bisa dirawat walau ada pergantian orang', 'scripts/build_local.py:61, 143 (di HEAD a804d454)'),
  ('Kepemilikan kode sumber, data, dan akses server ditulis di kontrak', 'scripts/kota_utama_data.py:118 (di HEAD a804d454)'),
  ('Jadwal tiap tahap ditulis di penawaran', 'scripts/build_local.py:123 (di HEAD a804d454)'),
  ('Demo per tahap; uji coba bersama pengguna di lokasi kerja sebelum dipakai penuh (termasuk uji di HP pengguna)', 'scripts/build_local.py:192; scripts/kota_utama_data.py:113, 114, 178; scripts/build_services.py:121 (di HEAD a804d454)'),
  ('Pilot 2–4 minggu dengan indikator yang jelas sebelum diperluas', 'scripts/build_local.py:67 (di HEAD a804d454)'),
  ('Aplikasi HP: check-in lokasi, foto bukti, tanda tangan, notifikasi persetujuan, mode offline (data disimpan di HP lalu dikirim saat sinyal kembali), sinkron ke dasbor web, akses sesuai peran', 'scripts/build_services.py:120 (di HEAD a804d454)'),
  ('Approval/pengajuan dan persetujuan tanpa kertas', 'scripts/build_area.py:142; scripts/build_services.py:54 (di HEAD a804d454)'),
  ('Aplikasi yang sudah ada di pasaran mungkin cukup bila prosesnya umum; kami bantu menilai', 'scripts/build_area.py:145 (di HEAD a804d454)'),
  ('Website dengan CMS, pelatihan pengelola isi, bantuan domain dan SSL', 'scripts/kota_utama_data.py:221, 302; scripts/build_area.py:127 (di HEAD a804d454)'),
  ('Gambar dan skrip dioptimalkan agar halaman cepat dibuka di HP', 'scripts/build_services.py:97 (di HEAD a804d454)'),
  ('Alur editorial tulis, tinjau, lalu terbitkan', 'scripts/portofolio_data.py:203 (di HEAD a804d454)'),
  ('SEO: riset kata kunci, on-page (judul, deskripsi), SEO lokal (Profil Google Bisnis, konsistensi nama-alamat-telepon), laporan berkala peringkat dan kunjungan', 'scripts/build_area.py:156-160 (di HEAD a804d454)'),
  ('Kami tidak menjanjikan peringkat; hasil SEO bertahap', 'scripts/build_area.py:161 (di HEAD a804d454)'),
  ('Pemasangan Starlink: survei titik (pandangan langit, halangan, jalur kabel), dudukan tiang/atap/kapal tahan angin dan getaran, grounding anti-petir, Wi-Fi repeater/mesh/access point outdoor, failover dual-WAN, panel surya dan baterai', 'scripts/build_kaltim_hw.py:115-120 (di HEAD a804d454)'),
  ('Kirim titik lokasi dan kebutuhan lewat WhatsApp; penawaran tertulis; kit dipasang, dibumikan, lalu koneksi diuji bersama Anda', 'scripts/build_kaltim_hw.py:205, 207, 208 (di HEAD a804d454)'),
  ('Pelatihan singkat dan berita acara serah terima Starlink', 'scripts/kota_utama_data.py:422 (di HEAD a804d454)'),
  ('Kendala dicek jarak jauh lebih dulu; bila perlu teknisi dijadwalkan datang', 'scripts/build_local.py:481 (di HEAD a804d454)'),
  ('Router dual-WAN: koneksi pindah otomatis saat salah satu jalur putus', 'scripts/kota_utama_data.py:387; scripts/build_kaltim_hw.py:119 (di HEAD a804d454)'),
  ('Starlink dan CCTV dipasang sekaligus dengan perekaman lokal di NVR', 'scripts/build_kaltim_hw.py:98 (di HEAD a804d454)'),
  ('Router dan VLAN diatur sesuai kebutuhan', 'scripts/build_pengadaan.py:116 (di HEAD a804d454)'),
  ('Aktivasi dan pilihan langganan dibahas saat konsultasi; bukan mitra resmi Starlink (catatan sudah ada di template)', 'scripts/build_kaltim_hw.py:224 (di HEAD a804d454)'),
  ('Kit: V4 Standard (Router 3 atau Router Mini, kabel 15 m); Mini (Wi-Fi terintegrasi, daya DC dari aki/power bank); Mini X (Router Mini tambahan, pipe adapter, flat mount, kabel DC 15 m); Enterprise (kabel 50 m, router sendiri); Performance Gen 3 (area terpencil, angin kencang, panas, getaran); Performance Gen 2 (permanen, wedge mount, kabel 25 m + ethernet 5 m)', 'scripts/pengadaan_data.py:111-146 (di HEAD a804d454)'),
  ('Tim lapangan survei, memasang, dan merawat perangkat di seluruh Kalimantan Timur (termasuk pulau di Berau, keputusan pemilik 16 Des 2026)', 'scripts/build_local.py:317; scripts/build_kaltim_hw.py:227 (di HEAD a804d454)'),
  ('Pengadaan dan pemasangan perangkat (CCTV, Starlink) saat ini khusus Kalimantan Timur; kit Starlink tidak dikirim ke luar Kaltim; perangkat lain di luar Kaltim bisa dikirim, pemasangan dibahas per proyek', 'scripts/build_local.py:528; scripts/build_pengadaan.py:127, 261 (di HEAD a804d454)'),
  ('Altora menyediakan pengadaan dan pemasangan CCTV, jaringan, dan kit Starlink', 'scripts/build_about.py:100 (di HEAD a804d454)'),
  ('Contoh: radio marine VHF untuk transportasi perairan Mahakam dan GPS tracker armada logistik tambang di Kalimantan Timur', 'scripts/portofolio_data.py:58-63 (di HEAD a804d454)'),
  ('Contoh: pemantau cuaca dan kelembapan lahan untuk perkebunan sawit di Kaltim, sensor lewat LoRa tanpa sinyal seluler, tampil di HP petugas', 'scripts/portofolio_data.py:102-108 (di HEAD a804d454)'),
  ('Contoh: POMPy BATARA, portal peta tematik untuk Diskominfosandi Kab. Barito Utara yang menyatukan data berbagai perangkat daerah', 'scripts/portofolio_data.py:158-164 (di HEAD a804d454)'),
  ('Contoh: dashboard geospasial DAPODIK untuk Diskominfosandi Kab. Barito Utara, sekolah dan indikatornya per wilayah', 'scripts/portofolio_data.py:166-172 (di HEAD a804d454)'),
  ('Contoh: HRIS mobile untuk Bukit Baiduri Energi (absensi, cuti, payroll, slip gaji dalam satu alur; gaji dari data kehadiran)', 'scripts/portofolio_data.py:174-180 (di HEAD a804d454)'),
]
