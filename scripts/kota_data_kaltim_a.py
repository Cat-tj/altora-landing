"""Isi khas kota grup KALTIM-A untuk Tahap 2c (16 Des 2026). Sumber fakta kota: lihat SUMBER. Klaim tentang Altora: lihat CATATAN_KLAIM."""
# Kota: bontang, kutai-kartanegara, kutai-timur, ikn, penajam-paser-utara.
# Halaman: software-house, aplikasi, website, seo, starlink; cctv hanya bontang, kutai-kartanegara, ikn.
# Teks berupa HTML aman: tanpa karakter "&" mentah, tautan hanya <a href="/..."> ke URL yang ada di sitemap.xml.
# Kantor terdekat (regions.py): Bontang, Kutai Kartanegara, Kutai Timur -> cabang Samarinda; IKN, Penajam Paser Utara -> kantor pusat Balikpapan.

KOTA = {
  # ═══════════════════════════════════════════════════════════════════════════════════════════
  'bontang': dict(
    fakta=[
      ('Bontang adalah kota di Provinsi Kalimantan Timur dengan tiga kecamatan: Bontang Utara, Bontang Selatan, dan Bontang Barat.',
       'https://id.wikipedia.org/wiki/Kota_Bontang'),
      ('Bontang dikenal sebagai kota industri dan jasa, dengan kawasan industri gas alam dan pupuk.',
       'https://id.wikipedia.org/wiki/Kota_Bontang'),
      ('Bontang berbatasan dengan Kutai Timur di utara dan barat, Kutai Kartanegara di selatan, dan Selat Makassar di timur.',
       'https://id.wikipedia.org/wiki/Kota_Bontang'),
      ('Bontang Kuala adalah kelurahan di Kecamatan Bontang Utara, dan Pulau Beras Basah termasuk tujuan wisata Bontang.',
       'https://id.wikipedia.org/wiki/Kota_Bontang'),
    ],
    halaman={
      'software-house': dict(
        lead='Bontang adalah kota industri dan jasa di pesisir Selat Makassar. Altora melayani kebutuhan software house Bontang dari '
             'cabang Samarinda: software custom, aplikasi, website, dan SEO untuk kontraktor, vendor kawasan industri, sekolah, dan instansi.',
        bagian=[
          ('Sistem untuk vendor di sekitar kawasan industri',
           'Usaha jasa yang menjadi vendor atau subkontraktor di kawasan industri biasanya berurusan dengan laporan pekerjaan harian, '
           'timesheet, izin kerja, dan berkas yang harus lengkap sebelum tagihan diajukan. Kami membuat software custom yang mengikuti '
           'alur itu, dari pengisian di lokasi kerja sampai persetujuan di kantor. Untuk alur K3 di lingkungan migas dan tambang, seperti '
           'izin kerja, JSA, dan laporan insiden, tersedia <a href="/aplikasi-pertambangan">Altora FieldOps</a> yang bisa dipakai lebih '
           'dulu, lalu bagian yang khas proses Anda dibuat khusus.'),
          ('Tiga kecamatan, satu tim dari Samarinda',
           'Bontang hanya terdiri atas tiga kecamatan: Bontang Utara, Bontang Selatan, dan Bontang Barat. Kota ini kami layani dari '
           'cabang Samarinda. Diskusi kebutuhan dan pelatihan pengguna bisa dijadwalkan di kantor atau lokasi kerja Anda. '
           'Di antara kunjungan, analisis, demo per tahap, dan dukungan berjalan lewat video call '
           'dan WhatsApp, ditangani tim in-house yang sama dari awal sampai serah terima.'),
          ('Software dan perangkat dalam satu pekerjaan',
           'Di lingkungan industri, aplikasi sering perlu tersambung ke kamera, sensor, atau internet cadangan. Tim lapangan Altora '
           'memasang perangkat di seluruh Kalimantan Timur, termasuk <a href="/jasa-pasang-cctv-bontang">CCTV untuk perusahaan di '
           'Bontang</a> dan <a href="/jual-starlink-bontang">kit Starlink</a>. Contohnya, pada proyek '
           '<a href="/portofolio/iot-monitoring-gudang">pemantau ruang server dan gudang</a>, sensor suhu, kelembapan, kebocoran, dan '
           'asap mengirim peringatan ke WhatsApp penanggung jawab. Dengan begitu, data dari perangkat bisa masuk ke dashboard yang sama '
           'dengan laporan kerja tim Anda.'),
        ],
        faq=[
          ('Vendor kami di Bontang masih merekap timesheet dari kertas. Bisakah diganti dengan aplikasi?',
           'Bisa. Pekerja atau mandor mengisi jam kerja dan uraian pekerjaan dari HP, atasan menyetujui dari aplikasi, lalu rekapnya '
           'bisa diekspor ke Excel atau PDF untuk lampiran tagihan. Formatnya kami sesuaikan dengan yang diminta pemberi kerja Anda.'),
          ('Apakah diskusi kebutuhan bisa diadakan di kantor kami di Bontang?',
           'Bisa. Tim kami datang dari cabang Samarinda pada jadwal yang disepakati lewat WhatsApp, untuk diskusi kebutuhan, demo, '
           'dan pelatihan pengguna. Tahap pengerjaan di antara pertemuan berjalan lewat video call.'),
          ('Proses kami di Bontang sudah berjalan di Excel. Apakah semuanya harus diganti sekaligus?',
           'Tidak harus. Kami mulai dari alur yang paling sering bermasalah, misalnya pengajuan atau rekap laporan, lalu menambah '
           'bagian lain setelah tim terbiasa. Data lama di Excel bisa disambungkan atau dipindahkan ke sistem baru setelah formatnya kami periksa.'),
        ],
      ),
      'aplikasi': dict(
        lead='Jasa pembuatan aplikasi Bontang untuk vendor, kontraktor, sekolah, dan instansi: absensi shift, laporan pekerjaan '
             'berfoto, berita acara, dan stok gudang, dalam aplikasi web dan HP. Dibuat mengikuti alur kerja Anda oleh tim Altora dari '
             'cabang Samarinda.',
        bagian=[
          ('Absensi dan jadwal untuk pekerja shift',
           'Pekerjaan di lingkungan industri sering berjalan bergilir siang dan malam. Aplikasi HP bisa mencatat kehadiran dengan lokasi '
           'GPS dan foto, mengikuti jadwal shift yang diatur admin, lalu menghitung rekap jam kerja tanpa salin ulang. Bila perlu, data '
           'kehadiran dipakai langsung untuk penggajian, seperti alur pada <a href="/portofolio/hris-mobile-payroll">HRIS mobile untuk '
           'Bukit Baiduri Energi</a>: absensi, cuti, payroll, dan slip gaji dalam satu aplikasi.'),
          ('Berita acara dan laporan berfoto',
           'Bagi vendor dan kontraktor, bukti pekerjaan menentukan kapan tagihan bisa diajukan. Di aplikasi, laporan diisi dari lokasi '
           'dengan foto sebelum dan sesudah, catatan, dan tanda tangan pengawas di layar HP. Laporan yang disetujui tersusun menjadi '
           'dokumen PDF yang siap dilampirkan, dan riwayat persetujuannya tersimpan. Berkas tidak lagi tercecer di grup chat. Pengawas '
           'pemberi kerja bisa diberi akun sendiri untuk memeriksa laporan, sehingga persetujuan tidak menunggu dokumen fisik dikirim.'),
          ('Gudang, suku cadang, dan peminjaman alat',
           'Bila Anda menyimpan suku cadang, alat, atau material di gudang, aplikasi stok mencatat barang masuk, barang keluar, dan '
           'peminjaman alat per pekerjaan. Barang bisa dipindai dengan kode QR atau barcode dari kamera HP; perbedaan keduanya kami '
           'bahas di artikel <a href="/blog/barcode-vs-qr-code-kasir-gudang">barcode atau QR code untuk kasir dan gudang</a>. Kepala '
           'gudang melihat sisa stok dari HP, dan pimpinan menerima ringkasan tanpa rekap manual.'),
        ],
        faq=[
          ('Pekerja shift malam di Bontang sering lupa absen pulang. Bisakah aplikasi mengingatkan?',
           'Bisa. Aplikasi HP dapat mengirim notifikasi pengingat sesuai jadwal shift, dan admin melihat siapa yang belum mencatat '
           'pulang. Koreksi kehadiran diajukan dari aplikasi lalu disetujui atasan, sehingga setiap perubahan tercatat dengan nama dan waktunya.'),
          ('Bisakah tanda tangan pengawas di berita acara diambil langsung dari layar HP?',
           'Bisa. Pengawas menandatangani di layar setelah memeriksa foto dan catatan pekerjaan. Dokumen yang sudah ditandatangani '
           'tersimpan di server dan bisa diunduh sebagai PDF untuk lampiran tagihan atau arsip.'),
          ('Siapa yang melatih pengguna aplikasi di Bontang setelah serah terima?',
           'Tim yang membuat aplikasinya. Pelatihan bisa dijadwalkan di kantor Anda di Bontang dengan tim dari cabang Samarinda, lalu '
           'pertanyaan berikutnya dijawab lewat WhatsApp dan video call. Cakupan dukungan setelah aplikasi dipakai ditulis di kontrak.'),
        ],
      ),
      'website': dict(
        lead='Jasa pembuatan website Bontang untuk vendor dan kontraktor kawasan industri, sekolah, kelurahan, dan usaha wisata pesisir. '
             'Company profile dan website instansi yang cepat dibuka di HP, bisa diperbarui sendiri, dan dikerjakan tim Altora dari cabang Samarinda.',
        bagian=[
          ('Company profile yang dibaca calon pemberi kerja',
           'Website vendor sering dibuka calon pemberi kerja sebelum mereka menghubungi. Yang dicari: lingkup jasa yang jelas, wilayah '
           'kerja, dokumentasi pekerjaan asli, dan kontak yang mudah dihubungi. Untuk vendor di Bontang, kami menyusun halaman per lini '
           'jasa, galeri pekerjaan yang bisa ditambah sendiri lewat CMS, dan halaman kontak dengan peta kantor. Panduan lengkapnya ada '
           'di artikel <a href="/blog/website-company-profile-prospek">website company profile yang mendatangkan prospek</a>.'),
          ('Sekolah, kelurahan, dan usaha di pesisir',
           'Untuk sekolah dan kantor kelurahan, website memuat pengumuman, agenda, dan dokumen yang mudah dicari warga, dikelola '
           'operator lewat CMS tanpa menunggu developer. Usaha yang melayani pengunjung Bontang Kuala atau Pulau Beras Basah lebih '
           'butuh halaman ringkas: foto tempat, cara menuju lokasi, jam buka, dan tombol WhatsApp untuk pemesanan. Semua halaman '
           'disiapkan supaya ringan dibuka di HP dengan sinyal seluler, dan jam buka maupun foto bisa diubah sendiri saat musim ramai.'),
        ],
        faq=[
          ('Apa saja yang sebaiknya ada di website vendor kawasan industri Bontang?',
           'Lingkup jasa per halaman, wilayah kerja, dokumentasi pekerjaan asli, legalitas perusahaan yang ingin ditampilkan, dan kontak '
           'yang jelas. Hindari foto stok; foto pekerjaan dan tim Anda sendiri lebih meyakinkan.'),
          ('Usaha wisata kami di Bontang ingin menerima pesanan lewat WhatsApp. Apakah website bisa langsung mengarah ke sana?',
           'Bisa. Tombol WhatsApp dipasang di setiap halaman dengan pesan awal yang sudah terisi, misalnya nama layanan atau tanggal '
           'kunjungan. Website juga bisa menampilkan peta lokasi dan galeri foto yang Anda perbarui sendiri.'),
          ('Seberapa sering tim Altora perlu datang ke Bontang selama pembuatan website?',
           'Tidak sering. Bahan isi bisa dikirim lewat WhatsApp atau email, dan rancangan dibahas lewat video call. Pengelola isi kami latih '
           'di Bontang saat serah terima oleh tim dari cabang Samarinda, dan pertemuan untuk membahas kebutuhan di awal juga bisa dijadwalkan. '
           'Sesudahnya, dukungan berjalan lewat video call dan WhatsApp.'),
        ],
      ),
      'seo': dict(
        lead='Jasa SEO Bontang untuk usaha dan vendor yang ingin muncul saat orang mencari layanannya di Bontang Utara, Bontang '
             'Selatan, atau Bontang Barat. Kami audit website dan profil Google Bisnis Anda, lalu memperbaiki yang paling berdampak lebih dulu.',
        bagian=[
          ('Kota kecil, pencarian yang sangat lokal',
           'Di kota dengan tiga kecamatan, pencarian lokal sering berakhir di peta: orang mengetik nama layanan ditambah “Bontang” atau '
           '“dekat saya”, lalu memilih dari Google Maps. Karena itu titik lokasi, kategori usaha, jam buka, dan foto di profil Google '
           'Bisnis sama pentingnya dengan isi website. Kami cek apakah nama, alamat, dan nomor telepon Anda tertulis sama di website, '
           'profil Google, dan direktori lain, karena perbedaan kecil bisa membingungkan mesin pencari.'),
          ('Kata kunci untuk vendor dan jasa industri',
           'Untuk jasa industri, kata yang diketik calon pemberi kerja cenderung spesifik: nama pekerjaan atau alat, ditambah nama kota. '
           'Riset kata kunci menunjukkan istilah mana yang benar-benar dipakai, lalu setiap lini jasa mendapat halaman sendiri dengan '
           'judul, deskripsi, dan data terstruktur yang rapi. Bila website dibuat pihak lain, kami audit dulu dan menyampaikan daftar '
           'perbaikan beserta urutannya. Cakupan lengkapnya ada di <a href="/services/seo">layanan SEO</a>.'),
        ],
        faq=[
          ('Perlukah halaman terpisah untuk Bontang Utara, Bontang Selatan, dan Bontang Barat?',
           'Biasanya tidak perlu. Halaman per kecamatan dengan isi yang hampir sama berisiko dianggap tipis oleh Google. Lebih baik satu '
           'halaman per layanan yang menyebut wilayah kerja Anda dengan jelas, ditambah profil Google Bisnis yang titiknya tepat.'),
          ('Pin usaha kami di Google Maps bergeser ke kelurahan sebelah. Bagaimana memperbaikinya?',
           'Pemilik profil Google Bisnis bisa memindahkan pin ke titik yang benar, lalu perubahan itu biasanya diperiksa Google sebelum '
           'tampil. Setelah itu, alamat di website dan direktori lain kami samakan dengan titik yang baru, supaya calon pelanggan di '
           'Bontang tidak salah arah saat mencari tempat Anda.'),
          ('Apakah jasa SEO untuk usaha di Bontang bisa dikerjakan sepenuhnya jarak jauh?',
           'Bisa. Audit, riset kata kunci, dan perbaikan website dikerjakan dari kantor kami, lalu hasilnya dilaporkan lewat video call '
           'dengan bahasa yang mudah dipahami. Bila perlu foto lokasi atau wawancara untuk konten, kunjungan dari cabang Samarinda bisa dijadwalkan.'),
        ],
      ),
      'starlink': dict(
        lead='Jasa pasang Starlink Bontang untuk kantor vendor di sekitar kawasan industri, rumah dan usaha di pesisir, serta pos '
             'lapangan dan kapal. Tim Altora dari cabang Samarinda mensurvei titik, memasang dudukan dan grounding, lalu mengatur Wi-Fi '
             'sampai siap dipakai.',
        bagian=[
          ('Jalur internet kedua untuk kantor di kota industri',
           'Bagi kantor yang laporannya harus terkirim setiap hari, putusnya jalur internet utama bisa menghentikan pekerjaan. Starlink '
           'kami pasang sebagai jalur kedua di router dual-WAN, sehingga koneksi pindah otomatis saat jalur utama terganggu. Untuk '
           'gedung bertingkat atau ruang server yang jauh dari atap, kit Starlink Enterprise dengan kabel 50 meter memberi ruang untuk '
           'menarik kabel dengan rapi, lalu disambung ke router dan jaringan kantor yang sudah ada. Pekerjaan jaringan di dalam gedung '
           'bisa sekaligus kami kerjakan, seperti pada layanan <a href="/jasa-instalasi-jaringan-samarinda">instalasi jaringan dari '
           'cabang Samarinda</a>.'),
          ('Pesisir dan pulau di perairan Bontang',
           'Di pesisir dan pulau kecil, titik antena biasanya terbuka terhadap angin dan cuaca. Kami memasang dudukan yang tahan angin '
           'dan menghubungkan tiang ke grounding anti-petir. Untuk pos nelayan, perahu, atau titik yang listriknya terbatas, Starlink '
           'Mini cocok karena Wi-Fi sudah terintegrasi di antena dan dayanya DC, bisa dari aki. Bila tidak ada listrik sama sekali, '
           'panel surya dan baterai dihitung dari kebutuhan daya kit dan perangkat Wi-Fi.'),
        ],
        faq=[
          ('Ruang server kami di Bontang jauh dari atap. Kit Starlink mana yang kabelnya cukup panjang?',
           'Biasanya Starlink Enterprise, karena kabelnya 50 meter dan bisa disambung ke router atau jaringan Anda sendiri. Jalur kabel '
           'kami ukur saat survei. Bila jaraknya lebih jauh, sambungan diteruskan lewat jaringan kabel kantor sesuai hasil survei.'),
          ('Apa saja yang dicek saat survei pemasangan Starlink di Bontang?',
           'Pandangan antena ke langit beserta halangan pohon dan bangunan, titik dudukan, jalur kabel ke ruangan, sumber daya, dan '
           'ruangan yang perlu Wi-Fi. Dari hasil survei itu kami sarankan tipe kit dan menyusun penawaran tertulis.'),
          ('Apakah jasa pasang Starlink di Bontang termasuk pengaturan Wi-Fi untuk beberapa ruangan?',
           'Termasuk. Setelah antena terpasang, kami atur Wi-Fi dan, bila satu router tidak menjangkau, menambah repeater, mesh, atau '
           'access point supaya sinyal merata di ruangan yang dipakai. Koneksi diuji bersama Anda sebelum serah terima.'),
        ],
      ),
      'cctv': dict(
        lead='Jasa pasang CCTV Bontang untuk gudang vendor, kantor kontraktor, sekolah, dan perumahan karyawan: gerbang, pagar, dan '
             'halaman yang terpantau siang dan malam. Survei, pemasangan, dan perawatan dikerjakan tim Altora dari cabang Samarinda.',
        bagian=[
          ('Gerbang, pagar, dan jalan masuk di malam hari',
           'Di kompleks gudang dan perumahan, gerbang, pagar belakang, dan jalan masuk yang minim lampu perlu perhatian khusus. Untuk '
           'area seperti ini, kamera seri VIGI Aurora menghasilkan gambar berwarna di tempat yang sangat gelap tanpa lampu sorot. Kamera '
           'bullet menyorot jalur pagar yang panjang, sedangkan kamera turret dengan sirene dan lampu peringatan bisa menegur orang yang '
           'masuk di luar jam kerja lewat audio dua arah. Rekaman disimpan di NVR dan bisa dibuka dari HP.'),
          ('Satu tampilan untuk kantor Bontang dan lokasi lain',
           'Perusahaan yang punya kantor di Bontang sekaligus lokasi kerja di kabupaten sekitarnya bisa memantau semua kamera lewat VIGI '
           'VMS: banyak lokasi dalam satu tampilan, dengan hak akses bertingkat sehingga satpam, kepala gudang, dan manajemen melihat '
           'kamera yang menjadi tanggung jawabnya. Untuk ruang kendali, video decoder menampilkan puluhan kamera sekaligus di beberapa '
           'layar besar. Jenis kamera dan perekam lainnya ada di <a href="/services/cctv">layanan pasang CCTV</a>.'),
        ],
        faq=[
          ('Bisakah kamera di gerbang perumahan karyawan di Bontang membunyikan sirene saat ada orang masuk malam hari?',
           'Bisa, dengan kamera yang punya fitur active defense, misalnya seri turret VIGI: sirene dan lampu peringatan menyala saat '
           'kamera mendeteksi orang di area yang ditentukan. Area dan pengaturannya kami sesuaikan saat pemasangan.'),
          ('Perusahaan kami punya kantor di Bontang dan lokasi kerja di Kutai Timur. Bisakah semua kamera dilihat dari satu aplikasi?',
           'Bisa. VIGI VMS menampilkan banyak lokasi dalam satu tampilan, termasuk kamera dari beberapa NVR. Hak akses diatur bertingkat, '
           'misalnya satpam hanya melihat lokasinya sendiri, sedangkan manajemen melihat semua. Setiap lokasi tetap butuh koneksi '
           'internet untuk dipantau dari jauh.'),
          ('Kamera apa yang cocok untuk lobi kantor dan ruang tunggu di Bontang?',
           'Untuk ruang terbuka seperti lobi, kamera panoramic atau fisheye bisa menggantikan beberapa kamera biasa: satu kamera 360° '
           'dengan tampilan yang diluruskan. Untuk koridor dan ruangan berplafon rendah, kamera dome atau mini dome lebih rapi. Pilihan '
           'akhirnya kami tentukan saat survei.'),
        ],
      ),
    },
  ),

  # ═══════════════════════════════════════════════════════════════════════════════════════════
  'kutai-kartanegara': dict(
    fakta=[
      ('Kutai Kartanegara beribu kota di Tenggarong. Sungai Mahakam menjadi jalur transportasi utama, dan sebagian besar permukimannya berada di tepi Sungai Mahakam dan anak-anak sungainya.',
       'https://id.wikipedia.org/wiki/Kabupaten_Kutai_Kartanegara'),
      ('Pertambangan dan penggalian, yaitu migas dan batu bara, menjadi sektor terbesar dalam perekonomian Kutai Kartanegara.',
       'https://id.wikipedia.org/wiki/Kabupaten_Kutai_Kartanegara'),
      ('Delta Mahakam, kawasan penghasil minyak dan gas yang juga dikenal dengan tambaknya, berada di Kecamatan Muara Jawa, Samboja, Muara Badak, Sanga-Sanga, dan Anggana.',
       'https://id.wikipedia.org/wiki/Delta_Mahakam'),
      ('Kota Samarinda seluruhnya dikelilingi wilayah Kabupaten Kutai Kartanegara (enklave).',
       'https://id.wikipedia.org/wiki/Kota_Samarinda'),
    ],
    halaman={
      'software-house': dict(
        lead='Kutai Kartanegara mengelilingi Kota Samarinda, tempat cabang Altora berada. Dari sana, layanan software house Kutai '
             'Kartanegara menjangkau perusahaan dan instansi di Tenggarong, kecamatan di sepanjang Sungai Mahakam, sampai Delta Mahakam dengan software custom, aplikasi, '
             'website, dan SEO.',
        bagian=[
          ('Dari kecamatan pedalaman sampai Delta Mahakam',
           'Wilayah Kutai Kartanegara membentang dari kecamatan pedalaman seperti Tabang dan Kota Bangun sampai kecamatan di Delta '
           'Mahakam seperti Muara Badak dan Anggana. Organisasi yang berkantor di Tenggarong dengan unit di kecamatan jauh membutuhkan '
           'sistem yang menerima data dari banyak tempat dengan kondisi sinyal yang berbeda-beda. Kami merancang aplikasi yang menyimpan '
           'isian di HP saat sinyal hilang dan mengirimnya begitu terhubung, lalu dashboard di kantor pusat merangkum semuanya.'),
          ('Sektor yang membentuk kebutuhan sistem',
           'Migas dan batu bara menjadi sektor terbesar di Kutai Kartanegara, sehingga banyak organisasi di sini berurusan dengan '
           'pelaporan lapangan, izin kerja, dan K3. Untuk itu ada <a href="/aplikasi-pertambangan">Altora FieldOps</a>, dan bagian yang '
           'khas proses Anda bisa dibuat khusus. Pemerintah kabupaten, kecamatan, dan desa membutuhkan website resmi serta layanan yang '
           'mudah dipakai warga; lihat <a href="/industri/pemerintahan">website dan aplikasi untuk pemerintahan</a>. Usaha tambak dan '
           'perkebunan bisa memulai dari aplikasi pencatatan yang sederhana.'),
        ],
        faq=[
          ('Kantor kami di Tenggarong. Apakah tim Altora bisa datang untuk rapat kebutuhan?',
           'Bisa. Kutai Kartanegara kami layani dari cabang Samarinda di Palaran. Rapat kebutuhan, demo, dan pelatihan pengguna '
           'dijadwalkan bersama di kantor Anda; tahap pengerjaan di antaranya berjalan lewat video call dan WhatsApp.'),
          ('Sistem apa yang cocok untuk perusahaan jasa migas di Delta Mahakam?',
           'Umumnya aplikasi pelaporan lapangan, izin kerja dengan alur persetujuan, dan dashboard untuk kantor. Bila prosesnya mengikuti '
           'praktik HSE yang umum, Altora FieldOps bisa dipakai lebih dulu; bagian yang khas perusahaan Anda kami buat khusus setelah '
           'alurnya dipetakan.'),
          ('Apa untungnya memakai software house yang berkantor di Samarinda untuk perusahaan di Kutai Kartanegara?',
           'Samarinda berada di tengah wilayah Kutai Kartanegara, sehingga pertemuan langsung untuk diskusi dan pelatihan lebih mudah '
           'dijadwalkan. Satu tim in-house menangani analisis sampai dukungan, dan bila sistem butuh kamera, sensor, atau internet satelit, '
           'tim lapangan kami juga memasangnya.'),
        ],
      ),
      'aplikasi': dict(
        lead='Jasa pembuatan aplikasi Kutai Kartanegara untuk tim yang bekerja jauh dari kantor: lapangan migas di Delta Mahakam, site '
             'tambang, tambak, kebun, dan kantor kecamatan di tepi Mahakam. Aplikasi HP dan web yang tetap mencatat saat sinyal hilang.',
        bagian=[
          ('Isian yang tidak hilang walau sinyal putus di perjalanan',
           'Petugas yang berpindah lewat sungai atau jalan tambang bisa kehilangan sinyal di tengah pekerjaan. Aplikasi kami menyimpan '
           'isian, foto, dan lokasi GPS di HP lebih dulu, lalu mengirimnya ke server saat sinyal kembali. Setiap catatan membawa waktu '
           'pengisian aslinya, sehingga laporan di kantor Tenggarong tetap urut walau datanya masuk belakangan. Formulir dibuat ringkas '
           'dengan pilihan siap tekan, supaya cepat diisi di lokasi.'),
          ('Izin kerja dan K3 di site migas dan tambang',
           'Izin kerja yang berpindah dari meja ke meja memperlambat pekerjaan di lapangan. Di aplikasi, pengajuan izin, JSA, dan '
           'laporan insiden mengikuti alur persetujuan yang tercatat nama dan waktunya. Altora FieldOps sudah memuat alur Permit to Work, '
           'JSA, insiden, dan CAPA untuk tambang dan migas; lihat <a href="/aplikasi-pertambangan">aplikasi operasional lapangan</a>. '
           'Bila alur perusahaan Anda berbeda, bagian itu kami buat khusus dan disambungkan ke dashboard yang sama.'),
          ('Pencatatan tambak di kawasan delta',
           'Untuk tambak, pencatatan harian bisa dimulai dari hal sederhana: kondisi tiap petak, pemberian pakan, panen, dan foto. '
           'Pemilik melihat riwayat setiap petak dari HP, dan rekap panen per periode tersusun tanpa buku catatan yang berpindah tangan. '
           'Bila tambak dikelola beberapa penjaga, hak akses diatur per orang dan setiap isian tercatat atas nama pengisinya. Saat jumlah '
           'tambak bertambah, petak baru cukup ditambahkan admin tanpa mengubah aplikasi.'),
        ],
        faq=[
          ('Petugas kami sering berada di perahu tanpa sinyal. Apakah data yang diisi di HP tetap tersimpan?',
           'Tetap tersimpan di HP sampai terkirim. Isian, foto, dan lokasi disimpan di perangkat, lalu dikirim otomatis ke server begitu '
           'ada sinyal. Petugas bisa melihat mana yang sudah terkirim dan mana yang masih menunggu.'),
          ('Bisakah aplikasi izin kerja dipakai pemberi kerja dan kontraktornya sekaligus?',
           'Bisa. Hak akses diatur per peran, sehingga kontraktor mengajukan izin dan laporan, sementara HSE dan pengawas pemberi kerja '
           'memeriksa dan menyetujui. Setiap orang hanya melihat dan mengubah bagian yang menjadi tugasnya.'),
          ('Pemilik tambak di Kutai Kartanegara jarang ke lokasi. Bisakah kondisi petak dipantau dari HP?',
           'Bisa. Penjaga mengisi kondisi petak, pemberian pakan, dan foto dari HP, lalu pemilik membaca ringkasannya dari aplikasi. '
           'Bila isian terlambat, aplikasi bisa mengirim pengingat ke penjaga yang bertugas.'),
        ],
      ),
      'website': dict(
        lead='Jasa pembuatan website Kutai Kartanegara untuk kantor desa dan kecamatan, BUMDes, sekolah, dan usaha di Tenggarong '
             'maupun sepanjang Mahakam. Website yang ringan dibuka dengan sinyal seluler, mudah diisi operator, dan dikerjakan tim Altora '
             'dari cabang Samarinda.',
        bagian=[
          ('Website desa dan kecamatan yang diisi operator sendiri',
           'Bila operator website juga mengurus pekerjaan lain, CMS-nya harus sederhana: menulis berita kegiatan, mengunggah pengumuman, '
           'dan menambah dokumen tanpa menunggu developer. Kami latih operatornya saat serah terima. Susunan menunya mengikuti pertanyaan '
           'warga: layanan, persyaratan, jadwal, dan kontak. Gambar dioptimalkan supaya halaman tetap cepat dibuka dari kecamatan yang '
           'sinyalnya terbatas. Untuk desa wisata atau BUMDes, halaman potensi dan produk desa bisa ditambahkan dengan foto asli dan '
           'kontak pengelolanya.'),
          ('Portal informasi untuk pemerintah kabupaten',
           'Untuk perangkat daerah, website bisa berkembang menjadi portal yang menyatukan data dari beberapa dinas. Contoh pekerjaan kami '
           'di tingkat kabupaten adalah <a href="/portofolio/pompy-batara">POMPy BATARA</a>, portal peta tematik untuk Diskominfosandi '
           'Kabupaten Barito Utara di Kalimantan Tengah yang menyatukan data spasial dan tematik dari berbagai perangkat daerah. '
           'Administrasi pengadaan seperti penawaran, kontrak, invoice, dan berita acara serah terima kami siapkan sesuai kebutuhan instansi.'),
          ('Usaha di Tenggarong dan kecamatan tepi sungai',
           'Penginapan, rumah makan, dan penyedia jasa di Tenggarong dicari orang yang datang ke ibu kota kabupaten, baik untuk urusan '
           'kantor maupun kegiatan lain. Website ringkas dengan daftar layanan, jam buka, peta, dan tombol WhatsApp membantu mereka memutuskan lebih cepat. '
           'Untuk usaha di kecamatan tepi Mahakam, keterangan cara menuju lokasi, lewat jalan darat atau sungai, sama pentingnya dengan '
           'foto. Struktur dasar SEO kami siapkan sejak awal, supaya halaman mudah ditemukan saat orang mengetik nama tempat Anda.'),
        ],
        faq=[
          ('Operator website kantor desa kami sering berganti. Bagaimana supaya pengelolaannya tidak terputus?',
           'Kami latih operator saat serah terima. Akun operator bisa ditambah atau dinonaktifkan oleh admin desa, sehingga pergantian '
           'petugas tidak perlu menunggu kami, dan pertanyaan operator baru bisa diajukan lewat WhatsApp.'),
          ('Bisakah warga mencari dokumen dan pengumuman di website instansi dengan mudah?',
           'Bisa. Dokumen dan pengumuman dikelompokkan per kategori dan tahun, dilengkapi kotak pencarian, dan setiap dokumen punya '
           'halaman sendiri sehingga juga bisa ditemukan lewat Google. Tautannya bisa dibagikan langsung ke grup warga.'),
          ('Apakah website instansi di Kutai Kartanegara tetap ringan dibuka dari kecamatan pedalaman?',
           'Kami susun supaya ringan: gambar dioptimalkan, tampilan dirancang untuk layar HP, dan halaman tidak memuat skrip yang tidak '
           'perlu. Kecepatan halaman kami periksa sebelum website diluncurkan.'),
        ],
      ),
      'seo': dict(
        lead='Jasa SEO Kutai Kartanegara untuk usaha dan instansi yang ingin ditemukan di Tenggarong, Loa Janan, Samboja, Muara Badak, '
             'dan kecamatan lain. Kami riset nama tempat yang benar-benar diketik calon pelanggan, lalu merapikan website dan profil Google Bisnis Anda.',
        bagian=[
          ('Kabupaten luas, banyak nama tempat',
           'Calon pelanggan bisa menulis nama kabupaten lengkap, singkatan Kukar, nama kecamatan seperti Tenggarong Seberang, atau justru '
           'Samarinda bila lokasinya dekat kota. Riset kata kunci menunjukkan variasi mana yang benar-benar dipakai untuk layanan Anda. '
           'Variasi itu lalu dipakai secara wajar di judul, isi, dan profil Google Bisnis, tanpa menjejalkan semua nama tempat ke satu halaman. '
           'Kecamatan di kawasan Delta Mahakam seperti Muara Badak dan Samboja bisa punya pola pencarian yang berbeda dengan kecamatan '
           'di hulu sungai.'),
          ('Usaha yang mendatangi pelanggan',
           'Bila usaha Anda mendatangi pelanggan, misalnya jasa servis, kontraktor, atau penyedia jasa lapangan, profil Google Bisnis bisa '
           'diatur dengan area layanan, bukan hanya satu titik alamat. Website pendukungnya menjelaskan wilayah kerja dan cara memesan, '
           'dengan nama, alamat, dan nomor telepon yang sama persis di semua tempat. Perkembangannya kami laporkan berkala: kata kunci, '
           'kunjungan, dan klik ke telepon atau WhatsApp. Kami juga menyarankan cara meminta ulasan pelanggan secara wajar.'),
        ],
        faq=[
          ('Usaha kami di Tenggarong Seberang. Sebaiknya memakai kata kunci Tenggarong, Kukar, atau Samarinda?',
           'Tergantung kata yang dipakai calon pelanggan Anda, dan itu yang kami periksa lewat riset kata kunci. Nama tempat utama '
           'dipakai di judul dan isi secara wajar, sedangkan variasi lain cukup muncul di halaman wilayah kerja dan profil Google Bisnis.'),
          ('Bagaimana usaha jasa yang melayani banyak kecamatan muncul di Google Maps?',
           'Profil Google Bisnis bisa diatur sebagai usaha dengan area layanan, sehingga yang ditampilkan adalah wilayah kerja, bukan '
           'hanya alamat. Website pendukung menjelaskan kecamatan yang dilayani dan cara memesan. Peringkat tetap terbentuk bertahap.'),
          ('Apakah jasa SEO juga menangani website instansi di Kutai Kartanegara?',
           'Ya. Audit memeriksa hal yang sering bermasalah di website instansi: dokumen yang sulit diindeks, judul halaman yang sama, '
           'dan halaman yang lambat dibuka. Kami susun daftar perbaikan berurutan, lalu mengerjakannya bersama pengelola website atau '
           'menyerahkannya kepada pengembang yang sudah ada.'),
        ],
      ),
      'starlink': dict(
        lead='Jasa pasang Starlink Kutai Kartanegara untuk kantor desa dan sekolah di pedalaman, rumah di tepi Sungai Mahakam, pos '
             'tambak di Delta Mahakam, serta site tambang dan kebun. Tim dari cabang Samarinda mensurvei, memasang, dan menguji koneksi di lokasi.',
        bagian=[
          ('Tepi sungai dan pepohonan tinggi',
           'Sebagian besar permukiman Kutai Kartanegara berada di tepi Sungai Mahakam dan anak-anak sungainya, dan pandangan ke langit bisa terhalang pohon atau atap '
           'di sekitarnya. Karena itu survei dimulai dari mencari titik dengan pandangan langit paling terbuka, lalu menentukan dudukan: '
           'kickstand di atap, pipe adapter di tiang, atau tiang tambahan bila perlu. Kit Standard membawa kabel 15 meter; bila titik '
           'dengan langit paling terbuka lebih jauh dari ruangan, kami sarankan kit dengan kabel lebih panjang. Tiang dibumikan dengan grounding anti-petir.'),
          ('Delta Mahakam: perahu, pos tambak, dan site terbuka',
           'Di kawasan delta, internet bisa dibutuhkan di perahu, pos tambak, dan kantor lapangan sekaligus. Starlink Mini cocok untuk '
           'yang berpindah karena Wi-Fi sudah terintegrasi dan dayanya DC dari aki. Untuk pos yang tidak punya listrik, kami hitung panel '
           'surya dan baterai dari kebutuhan kit dan Wi-Fi. Kantor lapangan di site tambang yang terbuka lebih cocok memakai Starlink '
           'Performance (Gen 3), yang dibuat untuk angin kencang, panas, dan getaran.'),
        ],
        faq=[
          ('Rumah kami di tepi Mahakam dikelilingi pohon tinggi. Apakah Starlink tetap bisa dipasang?',
           'Bisa, asalkan ada titik dengan pandangan langit yang cukup terbuka. Saat survei kami cek beberapa titik, termasuk kemungkinan '
           'tiang tambahan. Hasil survei kami sampaikan sebelum penawaran dibuat, termasuk bila tidak ada titik yang layak.'),
          ('Bisakah satu kit Starlink dipakai bergantian di perahu dan di pos tambak?',
           'Bisa, terutama dengan Starlink Mini yang ringkas, Wi-Fi-nya terintegrasi, dan dayanya DC dari aki. Kami siapkan dudukan di '
           'perahu dan di pos supaya kit tinggal dipindah, lalu menjelaskan cara menyalakannya kepada petugas.'),
          ('Kantor desa kami di Kutai Kartanegara belum punya jaringan apa pun. Apa saja yang dipasang selain antena?',
           'Router dan access point supaya Wi-Fi menjangkau ruang pelayanan, kabel yang dirapikan, serta grounding untuk tiang. Bila '
           'listrik desa tidak stabil, panel surya dan baterai bisa ditambahkan. Koneksi kami uji bersama petugas desa sebelum serah terima.'),
        ],
      ),
      'cctv': dict(
        lead='Jasa pasang CCTV Kutai Kartanegara untuk dermaga dan pelabuhan sungai, site tambang, gudang, kebun, dan kantor '
             'pemerintahan. Kamera, perekam, dan jaringan dipasang tim Altora dari cabang Samarinda, termasuk untuk titik jauh tanpa '
             'listrik dan kabel.',
        bagian=[
          ('Dermaga sungai dan area bongkar muat',
           'Di dermaga dan pelabuhan sungai, area yang dipantau luas dan objeknya bergerak: kapal merapat, truk keluar masuk, dan barang '
           'dipindah. Kamera pan tilt yang berputar 360° dan mengikuti objek secara otomatis cocok untuk area seperti ini, dibantu kamera '
           'bullet di jalur masuk. Rekaman tersimpan di NVR di kantor dermaga, dan pencarian rekaman bisa berdasarkan orang atau kendaraan, '
           'sehingga kejadian tertentu lebih cepat ditemukan.'),
          ('Titik jauh: kebun, pos jaga, dan pagar terluar',
           'Kebun, pos jaga, dan pagar terluar sering terlalu jauh untuk ditarik kabel. Untuk titik seperti ini ada tiga pilihan: kamera '
           '4G dengan kartu SIM, sistem tenaga surya VIGI dengan panel dan baterai lithium, atau sambungan nirkabel 5 GHz ke bangunan '
           'terdekat. Bila sinyal seluler pun tidak ada, gambar bisa dikirim lewat '
           '<a href="/jual-starlink-kutai-kartanegara">jasa pasang Starlink Kutai Kartanegara</a>. Kondisi sistem tenaga surya VIGI '
           'juga bisa dipantau dari VIGI Cloud VMS.'),
        ],
        faq=[
          ('Bagaimana kamera di dermaga sungai bisa mengikuti kapal atau truk yang bergerak?',
           'Dengan kamera pan tilt yang punya auto tracking: kamera berputar dan mengikuti objek yang bergerak di area yang diatur. Satu '
           'kamera seperti ini bisa mengawasi area luas, ditambah kamera tetap di titik yang wajib terekam terus, seperti gerbang dan timbangan.'),
          ('Pos jaga kami jauh dari kantor dan tidak ada kabel. Bagaimana gambar kameranya sampai ke kantor?',
           'Ada beberapa cara: sambungan nirkabel 5 GHz dari pos ke kantor bila jaraknya terjangkau dan pandangannya terbuka, kamera 4G '
           'dengan kartu SIM, atau kit Starlink bila sinyal seluler tidak ada. Pilihan yang dipakai kami tentukan setelah survei.'),
          ('Listrik di kantor kami di Kutai Kartanegara sering padam. Bagaimana kamera tetap merekam?',
           'NVR dan switch PoE disambungkan ke UPS supaya kamera tetap merekam saat listrik padam sebentar. Untuk titik yang sering padam '
           'lama atau tidak punya listrik, sistem tenaga surya dengan baterai bisa menjadi sumber daya kamera.'),
        ],
      ),
    },
  ),

  # ═══════════════════════════════════════════════════════════════════════════════════════════
  'kutai-timur': dict(
    fakta=[
      ('Kutai Timur beribu kota di Sangatta dan dibentuk pada 1999 sebagai pemekaran Kabupaten Kutai berdasarkan UU No. 47 Tahun 1999.',
       'https://id.wikipedia.org/wiki/Kabupaten_Kutai_Timur'),
      ('Kutai Timur terdiri atas 18 kecamatan, antara lain Sangatta Utara, Sangatta Selatan, Bengalon, Muara Wahau, Sangkulirang, dan Kaliorang.',
       'https://en.wikipedia.org/wiki/East_Kutai_Regency'),
      ('Sejumlah perusahaan tambang batu bara memiliki konsesi di Kutai Timur.',
       'https://en.wikipedia.org/wiki/East_Kutai_Regency'),
      ('Kutai Timur termasuk daerah dengan perkebunan kelapa sawit yang luas di Kalimantan Timur (ANTARA Kaltim, 2018, data Dinas Perkebunan).',
       'https://kaltim.antaranews.com/berita/45229/luas-perkebunan-sawit-kutim-kukar-lampaui-paser'),
    ],
    halaman={
      'software-house': dict(
        lead='Kutai Timur, dengan ibu kota Sangatta, adalah kabupaten tambang batu bara dan perkebunan sawit yang tersebar di 18 '
             'kecamatan. Kebutuhan software house Kutai Timur, dari perusahaan dan kontraktor sampai instansi, kami tangani dari cabang '
             'Samarinda: software custom, aplikasi, website, dan SEO.',
        bagian=[
          ('Operasi yang tersebar di banyak kecamatan',
           'Perusahaan di Kutai Timur bisa berkantor di Sangatta sementara pekerjaannya berjalan di Bengalon, Muara Wahau, atau '
           'Sangkulirang. Sistem untuk pola seperti ini menyatukan data dari semua lokasi tanpa menunggu rekap mingguan: aplikasi HP untuk '
           'tim lapangan yang tetap mencatat saat sinyal lemah, aplikasi web untuk kantor, dan dashboard yang dibaca pimpinan dari mana '
           'saja. Hak akses diatur per peran dan per lokasi, sehingga setiap site hanya melihat datanya sendiri.'),
          ('Kontraktor dan subkontraktor tambang',
           'Di tambang, administrasi lapangan mencakup izin kerja, inspeksi, aset berat, serta sertifikasi dan MCU kru. Semua itu sudah '
           'ada di <a href="/aplikasi-pertambangan">Altora FieldOps</a>, dengan peringatan otomatis saat izin, sertifikat, atau perawatan '
           'jatuh tempo. Bagian yang tidak tercakup, misalnya format laporan khusus pemberi kerja, kami buat khusus. Gambaran kebutuhan '
           'sektor ini ada di halaman <a href="/industri/pertambangan">aplikasi untuk tambang dan industri berat</a>. Data kru dan unit '
           'cukup dicatat sekali, lalu dipakai di semua laporan.'),
          ('Instansi dan layanan publik',
           'Sebagai kabupaten hasil pemekaran 1999 dengan 18 kecamatan, pemerintahan di Kutai Timur melayani warga yang tinggal jauh dari '
           'Sangatta. Website resmi dan aplikasi layanan membantu warga mengurus keperluan tanpa selalu harus datang. Untuk loket '
           'pelayanan, kami pernah merancang <a href="/portofolio/kios-mandiri-kelurahan">anjungan layanan mandiri (Kios-K)</a> dengan '
           'layar sentuh dan printer, sehingga warga mencetak berkas sendiri dan petugas fokus pada verifikasi. Administrasi untuk instansi '
           'kami siapkan mengikuti skema pengadaannya.'),
        ],
        faq=[
          ('Perusahaan kami berkantor di Sangatta dengan kebun di kecamatan lain. Bisakah datanya disatukan?',
           'Bisa. Tim kebun mengisi dari aplikasi HP, data tersimpan saat sinyal lemah lalu terkirim saat terhubung, dan kantor Sangatta '
           'melihat ringkasan semua lokasi di satu dashboard. Laporan bisa diekspor ke Excel atau PDF untuk rapat dan kantor pusat.'),
          ('Apakah ada software jadi untuk kontraktor tambang di Kutai Timur, atau harus dibuat dari awal?',
           'Untuk operasional lapangan tambang dan migas ada Altora FieldOps: izin kerja, JSA, insiden, CAPA, aset berat, serta sertifikasi '
           'dan MCU kru. Bagian yang tidak tercakup kami buat khusus lalu disambungkan.'),
          ('Seberapa sering tim Altora datang ke Sangatta selama proyek berjalan?',
           'Tidak ada jadwal tetap. Kunjungan untuk diskusi kebutuhan dan pelatihan pengguna kami jadwalkan bersama sesuai tahap proyek. '
           'Di antara kunjungan, demo dan dukungan berjalan lewat video call dan WhatsApp dari cabang Samarinda.'),
        ],
      ),
      'aplikasi': dict(
        lead='Jasa pembuatan aplikasi Kutai Timur untuk pekerjaan yang jauh dari meja kantor: pit tambang, jalan hauling, afdeling sawit, '
             'dan dermaga. Aplikasi Android dan web untuk laporan produksi, inspeksi unit, dan approval, dibuat mengikuti alur kerja Anda.',
        bagian=[
          ('Inspeksi unit dan laporan produksi per shift',
           'Bila pemeriksaan harian unit, jam operasi, dan laporan produksi per shift masih diisi di kertas, datanya baru terbaca setelah '
           'diketik ulang. Di aplikasi, operator dan pengawas mengisi formulir di HP lengkap dengan foto temuan, lalu temuan yang perlu '
           'tindakan langsung muncul di daftar mekanik atau pengawas. Data yang sama menjadi rekap produksi untuk kantor Sangatta tanpa '
           'rekap manual, dan pengawas melihat unit mana yang belum diperiksa sebelum shift dimulai.'),
          ('Telematik armada hauling',
           'Untuk armada di jalan hauling, data posisi dan kondisi unit bisa dibaca langsung dari perangkat telematik. Pada proyek '
           '<a href="/portofolio/fleet-management-tambang">fleet management armada hauling</a> untuk kontraktor tambang di Kalimantan '
           'Timur, perangkat membaca posisi dan data kendaraan termasuk CAN-Bus, lalu dashboard menampilkan perjalanan, status unit, '
           'peringatan geofence, dan laporan operasi. Data seperti ini bisa disambungkan ke laporan produksi, sehingga jam jalan unit '
           'tidak dicatat dua kali.'),
          ('Afdeling sawit dan pencatatan kebun',
           'Di kebun sawit, mandor mencatat pekerjaan per blok: panen, perawatan, dan kondisi tanaman. Aplikasi HP membuat catatan itu '
           'langsung masuk ke kantor afdeling dan kantor kebun, termasuk foto dan lokasi, walau diisi saat sinyal hilang. Untuk data cuaca '
           'dan kelembapan tanah, sensor dengan jaringan LoRa bisa ditambahkan, seperti pada proyek '
           '<a href="/portofolio/iot-monitoring-lahan-sawit">pemantau lahan untuk perkebunan sawit</a> di Kalimantan Timur. Asisten '
           'afdeling bisa membandingkan hasil antarblok dari HP tanpa menunggu rekap mingguan.'),
        ],
        faq=[
          ('Bisakah mandor afdeling mencatat hasil panen per blok di HP tanpa sinyal?',
           'Bisa. Catatan per blok, foto, dan lokasi disimpan di HP saat tidak ada sinyal, lalu terkirim otomatis begitu terhubung, '
           'misalnya saat kembali ke kantor afdeling. Rekap per blok dan per hari langsung tersusun di aplikasi web kantor.'),
          ('Bisakah data GPS dan CAN-Bus unit hauling masuk ke laporan produksi di Kutai Timur?',
           'Bisa, bila perangkat telematiknya menyediakan akses data. Kami cek dulu perangkat dan sistem yang sudah terpasang, lalu '
           'memutuskan cara menghubungkannya, sehingga jam operasi dan rute unit terbaca otomatis di laporan.'),
          ('Operator kami jarang memakai aplikasi di HP. Bagaimana supaya mereka mau mengisinya?',
           'Layar dibuat seringkas mungkin: pilihan siap tekan, isian wajib sesedikit mungkin, dan istilah yang dipakai sehari-hari di '
           'site. Aplikasi diuji coba bersama operator sebelum dipakai penuh, lalu pelatihan dijadwalkan di lokasi oleh tim kami.'),
        ],
      ),
      'website': dict(
        lead='Jasa pembuatan website Kutai Timur untuk kontraktor dan penyedia alat di Sangatta, koperasi dan kelompok tani sawit, '
             'sekolah, serta instansi di 18 kecamatan. Company profile dan website instansi yang jelas, cepat dibuka di HP, dan mudah diperbarui sendiri.',
        bagian=[
          ('Website koperasi dan kelompok tani sawit',
           'Bila anggota koperasi tersebar di banyak desa, website menjadi tempat resmi untuk pengumuman, profil pengurus, jadwal rapat '
           'anggota, dan dokumen yang boleh dibaca publik. Isinya diperbarui pengurus lewat CMS. Untuk penilaian kesehatan keuangan '
           'koperasi, kami juga membuat <a href="/portofolio/lentera-koperasi">Lentera</a>, platform web dan mobile untuk BPR dan koperasi '
           'di Kalimantan Timur yang menghitung indikator dari data keuangan lalu menyusun laporannya. Menu website koperasi disusun '
           'sederhana supaya mudah dibuka anggota dari HP.'),
          ('Daftar alat dan armada untuk kontraktor lokal',
           'Calon pemberi kerja ingin tahu kemampuan nyata kontraktor: jenis alat, jumlah unit, wilayah kerja, dan pekerjaan yang pernah '
           'ditangani. Website company profile kami susun dengan halaman daftar alat dan armada yang bisa diperbarui sendiri saat unit '
           'bertambah, galeri pekerjaan dengan foto asli, dan kontak yang langsung terhubung ke WhatsApp. Struktur halamannya disiapkan '
           'supaya mudah ditemukan saat orang mencari jasa Anda di Sangatta dan Kutai Timur.'),
        ],
        faq=[
          ('Koperasi kami di Kutai Timur ingin punya website untuk anggota. Apa saja isinya?',
           'Umumnya profil koperasi dan pengurus, pengumuman untuk anggota, jadwal kegiatan, dokumen yang boleh dibaca publik, dan kontak. '
           'Informasi yang hanya untuk anggota sebaiknya tidak dipasang terbuka; bila perlu login anggota, itu sudah termasuk aplikasi, '
           'dan kami bantu menilainya.'),
          ('Bisakah daftar alat berat di website kontraktor kami diperbarui sendiri saat unit bertambah?',
           'Bisa. Daftar alat dibuat sebagai bagian di CMS: tim Anda menambah unit, foto, dan keterangannya tanpa developer. Tampilannya '
           'menyesuaikan sendiri di layar HP dan komputer.'),
          ('Bisakah website kecamatan di Kutai Timur diisi beberapa operator dengan pemeriksaan sebelum terbit?',
           'Bisa. CMS dapat memakai alur editorial: operator menulis, lalu petugas yang ditunjuk meninjau sebelum diterbitkan, seperti alur '
           'di website Fakultas Ekonomi dan Bisnis Universitas Mulawarman. Setiap operator hanya mengubah bagian yang menjadi tugasnya.'),
        ],
      ),
      'seo': dict(
        lead='Jasa SEO Kutai Timur untuk usaha di Sangatta dan kecamatan sekitarnya, serta vendor yang ingin ditemukan perusahaan tambang '
             'dan perkebunan. Kami riset kata yang dipakai calon pelanggan, merapikan website, dan menyiapkan profil Google Bisnis Anda.',
        bagian=[
          ('Sangatta, Kutai Timur, atau Kutim',
           'Usaha di ibu kota kabupaten bisa dicari dengan nama Sangatta, nama kabupaten, atau singkatan Kutim, dan polanya bisa berbeda '
           'per layanan. Riset kata kunci memperlihatkan mana yang lebih sering dipakai untuk jasa Anda. Hasilnya dipakai di judul '
           'halaman, isi, dan profil Google Bisnis secara wajar. Alamat Anda di Sangatta Utara atau Sangatta Selatan ditulis sama persis '
           'di semua tempat supaya tidak membingungkan mesin pencari.'),
          ('Dicari pembeli dari luar daerah',
           'Perusahaan tambang dan perkebunan di Kutai Timur bisa saja mencari vendor dari kantor pusatnya di kota lain. Untuk pencari '
           'seperti ini, website harus menjawab cepat: layanan apa, di wilayah mana, sejak kapan, dan bagaimana menghubungi. Kami merapikan '
           'halaman layanan, data terstruktur, dan halaman wilayah kerja, lalu menambah artikel yang menjawab pertanyaan teknis calon '
           'pembeli. Perkembangan peringkat dan kunjungan dilaporkan berkala tanpa janji peringkat tertentu.'),
        ],
        faq=[
          ('Alamat usaha kami tertulis Sangatta Utara di website, tetapi hanya Sangatta di Google Maps. Perlukah disamakan?',
           'Sebaiknya disamakan. Tulis alamat dengan format yang sama, termasuk nama kecamatan, di website, profil Google Bisnis, dan '
           'direktori lain. Perbedaan kecil seperti ini bukan satu-satunya faktor peringkat, tetapi mudah diperbaiki dan membantu mesin '
           'pencari mengenali bahwa semuanya merujuk ke usaha yang sama.'),
          ('Apa yang diperiksa lebih dulu saat audit SEO website kontraktor tambang?',
           'Kami mulai dari yang paling berdampak: halaman yang tidak terindeks, judul dan deskripsi yang sama di banyak halaman, halaman '
           'layanan yang terlalu umum, lalu kecepatan di HP. Daftar perbaikan kami sampaikan berurutan dan bisa dikerjakan tim kami atau '
           'pengembang website Anda.'),
          ('Apakah artikel di website membantu vendor di Kutai Timur ditemukan pembeli?',
           'Bisa membantu, bila artikelnya menjawab pertanyaan yang memang dicari calon pembeli, misalnya cara memilih jasa atau spesifikasi '
           'pekerjaan. Artikel dihubungkan ke halaman layanan yang relevan. Hasilnya bertahap dan kami laporkan, tanpa janji peringkat tertentu.'),
        ],
      ),
      'starlink': dict(
        lead='Jasa pasang Starlink Kutai Timur untuk pit office dan workshop tambang di sekitar Sangatta, kantor afdeling dan mess kebun '
             'di kecamatan pedalaman, serta pelabuhan dan desa yang belum terjangkau jaringan. Tim dari cabang Samarinda menyurvei dan '
             'memasang di lokasi.',
        bagian=[
          ('Area tambang yang terbuka',
           'Di pit dan workshop yang terbuka, antena menghadapi panas, angin kencang, dan getaran alat berat. Untuk kondisi seperti ini '
           'kami sarankan Starlink Performance (Gen 3), yang dirancang untuk kondisi ekstrem dan pemakaian sambil bergerak. Kantor '
           'kontainer yang tetap di satu tempat bisa memakai Starlink Enterprise, dengan kabel 50 meter dan router pihak ketiga yang '
           'disambung ke jaringan site. Dudukan dipasang kokoh, kabel dirapikan di jalur yang aman, lalu tiang dibumikan.'),
          ('Kantor afdeling dan mess di kecamatan pedalaman',
           'Kebun di kecamatan seperti Muara Wahau bisa berada jauh dari jaringan fiber. Kantor afdeling biasanya cukup dengan Starlink '
           'Standard dan router yang menjangkau ruang kantor, sedangkan mess dengan beberapa bangunan butuh access point outdoor. Bila '
           'kebun mengandalkan genset yang tidak menyala sepanjang hari, kit dan perangkat Wi-Fi bisa diberi panel surya dan baterai, '
           'dihitung dari kebutuhan dayanya. Akses penghuni mess bisa dibuat terpisah dari jaringan yang dipakai kantor afdeling.'),
        ],
        faq=[
          ('Untuk site tambang di Kutai Timur, kapan memilih Starlink Performance dan kapan Enterprise?',
           'Performance (Gen 3) untuk kondisi ekstrem: angin kencang, panas, getaran, dan pemakaian sambil bergerak. Enterprise untuk '
           'lokasi bisnis tetap, dengan kabel 50 meter dan bisa disambung ke router atau jaringan sendiri. Pilihan akhirnya kami tentukan '
           'setelah survei.'),
          ('Bisakah Starlink di site dipakai untuk mengirim data aplikasi laporan ke kantor Sangatta?',
           'Bisa. Starlink menjadi jalur internet site, sehingga aplikasi laporan, email, dan rapat online berjalan dari lokasi. Kami juga '
           'membuat aplikasi yang menyimpan data di HP saat koneksi terputus, jadi laporan tidak hilang bila jaringan site sedang bermasalah.'),
          ('Kantor kebun kami memakai genset. Bisakah Starlink diberi daya dari panel surya?',
           'Bisa. Kami hitung kebutuhan daya kit Starlink dan perangkat Wi-Fi, lalu menyiapkan panel surya dan baterai yang sesuai, '
           'sehingga internet tetap menyala saat genset dimatikan. Hitungan dan perangkatnya tertulis di penawaran.'),
        ],
      ),
    },
  ),

  # ═══════════════════════════════════════════════════════════════════════════════════════════
  'ikn': dict(
    fakta=[
      ('Kawasan Ibu Kota Nusantara mencakup sebagian wilayah Kabupaten Penajam Paser Utara dan Kabupaten Kutai Kartanegara di Kalimantan Timur.',
       'https://id.wikipedia.org/wiki/Ibu_Kota_Nusantara'),
      ('Kawasan ini dikelola Otorita Ibu Kota Nusantara.',
       'https://id.wikipedia.org/wiki/Ibu_Kota_Nusantara'),
      ('Teluk Balikpapan berbatasan dengan kawasan Ibu Kota Nusantara di utara dan Kota Balikpapan di timur.',
       'https://id.wikipedia.org/wiki/Teluk_Balikpapan'),
      ('Sebagian wilayah Kecamatan Sepaku di Penajam Paser Utara termasuk kawasan Ibu Kota Nusantara.',
       'https://id.wikipedia.org/wiki/Kabupaten_Penajam_Paser_Utara'),
    ],
    halaman={
      'software-house': dict(
        lead='Kawasan Ibu Kota Nusantara mencakup sebagian wilayah Penajam Paser Utara dan Kutai Kartanegara. Untuk kontraktor, vendor, '
             'dan kantor di kawasan ini, layanan software house IKN kami jalankan dari kantor pusat di Balikpapan Utara: software custom, '
             'aplikasi, website, dan SEO.',
        bagian=[
          ('Kantor baru yang menyiapkan sistem dari awal',
           'Organisasi yang baru membuka kantor atau kantor proyek belum terikat sistem lama. Ini kesempatan menyusun alur yang rapi sejak '
           'awal: surat dan persetujuan, permintaan barang, inventaris, dan tugas tim. Untuk kebutuhan yang umum, '
           '<a href="/aplikasi-manajemen-proyek">Altora Office</a> sudah memuat papan Kanban, tugas, dokumen, permintaan barang, '
           'inventaris, dan pengeluaran. Proses yang khas organisasi Anda dibuat khusus, dimulai dari pilot kecil yang bisa langsung dicoba.'),
          ('Banyak pihak dalam satu proyek',
           'Di proyek konstruksi, owner, kontraktor, subkontraktor, dan konsultan pengawas bekerja dengan dokumen yang sama. Sistem untuk '
           'kondisi ini perlu hak akses per peran dan per perusahaan, jejak perubahan yang tercatat, dan laporan yang bisa diperiksa semua '
           'pihak tanpa saling kirim berkas. Kami merancangnya bersama tim Anda, lalu menyerahkan kode sumber, data, dan akses server '
           'sesuai yang ditulis di kontrak. Laporan untuk owner pun bisa disusun dari data yang sama.'),
          ('Dari Balikpapan, tim yang sama untuk software dan jaringan',
           'Kawasan IKN kami layani dari kantor pusat Altora di Balikpapan Utara. Diskusi kebutuhan dan '
           'pelatihan pengguna dijadwalkan di lokasi Anda; pengerjaan dan dukungan berjalan lewat video call dan WhatsApp. Selain software, '
           'tim lapangan kami menangani instalasi jaringan, pemasangan <a href="/jasa-pasang-cctv-ikn">CCTV di kawasan IKN</a>, dan '
           '<a href="/jual-starlink-ikn">kit Starlink</a> di seluruh Kalimantan Timur. Bila aplikasi Anda butuh jaringan atau kamera di '
           'site, keduanya bisa direncanakan bersama sejak awal, sehingga tidak ada pekerjaan yang harus dibongkar ulang.'),
        ],
        faq=[
          ('Kami baru membuka kantor proyek di kawasan IKN. Alur kerja mana yang paling tepat didigitalkan pertama kali?',
           'Kami sarankan mulai dari alur yang dipakai setiap hari, misalnya permintaan barang dengan persetujuan, inventaris, dan pembagian '
           'tugas tim. Jalankan satu alur sebagai pilot, lalu tambah modul setelah tim terbiasa. Urutannya kami bahas bersama saat diskusi awal.'),
          ('Bisakah owner, kontraktor, dan konsultan memakai satu aplikasi dengan hak akses berbeda?',
           'Bisa. Setiap pengguna mendapat peran, misalnya pengaju, pemeriksa, atau penyetuju, dan hanya melihat data perusahaannya atau '
           'paket pekerjaannya. Setiap perubahan tercatat dengan nama dan waktunya, sehingga riwayat keputusan bisa ditelusuri.'),
          ('Personel proyek kami sering berganti. Bagaimana akses dan datanya diatur?',
           'Admin Anda menambah dan menonaktifkan akun sendiri. Data dan riwayat pekerjaan tersimpan atas nama perusahaan, bukan perorangan, '
           'sehingga personel baru bisa melanjutkan dari catatan yang ada tanpa mulai dari nol.'),
        ],
      ),
      'aplikasi': dict(
        lead='Jasa pembuatan aplikasi IKN untuk kontraktor, vendor, dan kantor baru di kawasan Ibu Kota Nusantara: laporan harian proyek, '
             'permintaan material, absensi pekerja, dan approval, dalam aplikasi web dan HP yang dibuat mengikuti alur kerja Anda.',
        bagian=[
          ('Laporan harian proyek dari lapangan',
           'Laporan harian proyek memuat banyak hal sekaligus: progres pekerjaan, jumlah tenaga kerja, alat yang dipakai, kendala, dan '
           'foto. Di aplikasi HP, pengawas mengisinya langsung dari lokasi, foto tersimpan bersama waktu dan titik lokasinya, dan laporan '
           'masuk ke manajer proyek untuk diperiksa. Laporan yang disetujui tersusun menjadi PDF dengan format yang Anda tentukan, sehingga '
           'rekap mingguan dan bulanan tidak lagi disusun ulang dari grup chat.'),
          ('Permintaan material dan gudang proyek',
           'Permintaan material dari lapangan perlu melewati persetujuan sebelum barang keluar dari gudang proyek. Aplikasi mencatat siapa '
           'meminta, untuk pekerjaan apa, siapa menyetujui, dan kapan barang diterima, sehingga sisa stok di gudang selalu terlihat. '
           'Notifikasi persetujuan masuk ke HP penyetuju. Material yang diterima dari pemasok juga dicatat, sehingga selisih antara pesanan '
           'dan penerimaan cepat terlihat. Kode pekerjaan dan format dokumen proyek Anda kami ikuti; lihat juga layanan '
           '<a href="/services/web-custom">aplikasi web custom</a>.'),
          ('Absensi pekerja yang berganti per paket pekerjaan',
           'Tenaga kerja proyek bisa berganti mengikuti paket dan subkontraktor. Aplikasi absensi mencatat kehadiran per pekerja dan per '
           'subkontraktor, dengan lokasi GPS dan foto, sehingga rekap untuk penagihan tenaga kerja bisa dipisah per paket. Untuk gerbang '
           'dengan banyak pekerja, absensi bisa memakai pengenalan wajah dari kamera, seperti yang kami buat untuk '
           '<a href="/portofolio/smart-attendance-unmul">Universitas Mulawarman</a>. Pekerja yang pindah paket cukup dipindahkan oleh '
           'admin, tanpa mendaftar ulang, dan riwayat kehadirannya tetap utuh.'),
        ],
        faq=[
          ('Bisakah permintaan material dari site disetujui manajer proyek lewat HP?',
           'Bisa. Permintaan masuk sebagai notifikasi ke HP penyetuju, lengkap dengan jumlah, pekerjaan terkait, dan sisa stok. Setelah '
           'disetujui, gudang menerima perintah keluar barang, dan semua langkahnya tercatat dengan nama dan waktu.'),
          ('Pekerja kami berganti mengikuti paket pekerjaan dan subkontraktor. Bagaimana absensinya direkap?',
           'Setiap pekerja terdaftar di bawah subkontraktor dan paket pekerjaannya. Kehadiran dicatat dengan lokasi dan foto atau '
           'pengenalan wajah, lalu rekap bisa dipisah per subkontraktor dan per periode untuk keperluan penagihan dan pengawasan.'),
          ('Site kami di kawasan IKN baru dibuka dan belum ada internet. Apakah aplikasi tetap bisa dipakai?',
           'Bisa. Aplikasi HP menyimpan laporan, foto, dan absensi di perangkat lalu mengirimnya saat terhubung. Untuk koneksi di site, '
           'kami juga melayani pengadaan dan pemasangan kit Starlink di seluruh Kalimantan Timur.'),
        ],
      ),
      'website': dict(
        lead='Jasa pembuatan website IKN untuk kontraktor, vendor, dan kantor yang membuka perwakilan di kawasan Ibu Kota Nusantara. '
             'Company profile dan landing page yang menjelaskan layanan, wilayah kerja, dan proyek Anda, mudah diperbarui, dan dikerjakan '
             'dari kantor pusat Altora di Balikpapan.',
        bagian=[
          ('Saat perusahaan membuka perwakilan baru',
           'Perusahaan yang membuka kantor atau perwakilan di kawasan IKN perlu memperbarui banyak hal sekaligus: alamat dan kontak di '
           'website, halaman wilayah kerja, dan profil Google Bisnis. Kami merapikan semuanya dalam satu pekerjaan supaya calon klien '
           'tidak menemukan informasi yang saling bertentangan. Bila perwakilan itu menangani layanan tertentu, landing page khusus dengan '
           'satu ajakan utama bisa lebih jelas daripada menambah satu paragraf di halaman lama.'),
          ('Dokumentasi proyek yang terus bertambah',
           'Proyek konstruksi menghasilkan dokumentasi baru dari tahap ke tahap. Website kami siapkan dengan halaman proyek dan galeri yang '
           'bisa ditambah sendiri lewat CMS, lengkap dengan keterangan lingkup pekerjaan dan tahun. Gambar dioptimalkan supaya halaman '
           'tetap cepat dibuka di HP. Dengan begitu, portofolio Anda menunjukkan pekerjaan terkini tanpa menunggu developer. Contoh '
           'susunan yang kami pakai ada di <a href="/portofolio">portofolio Altora</a>. Foto tahap sebelumnya tetap tersimpan sebagai arsip.'),
        ],
        faq=[
          ('Perusahaan kami membuka perwakilan di kawasan IKN. Apa yang perlu diubah di website?',
           'Alamat dan kontak perwakilan, halaman wilayah kerja yang menyebut layanan di kawasan IKN, serta profil Google Bisnis bila '
           'kantor itu menerima tamu. Nama, alamat, dan nomor telepon perlu ditulis sama di semua tempat supaya tidak membingungkan calon '
           'klien dan mesin pencari.'),
          ('Bisakah dokumentasi tiap tahap proyek ditambahkan ke website oleh tim lapangan kami?',
           'Bisa. Halaman proyek dan galeri dikelola lewat CMS: tim Anda mengunggah foto, menulis lingkup pekerjaan, lalu menerbitkannya. '
           'Bila perlu, unggahan tim lapangan ditinjau dulu oleh admin sebelum tampil. Pengelola isi kami latih saat serah terima.'),
          ('Alamat kantor kami berubah. Apakah website bisa diperbarui tanpa merusak tautan yang sudah ada?',
           'Bisa. Perubahan alamat kantor tidak mengubah alamat website. Yang perlu dijaga adalah konsistensi alamat baru di website, profil '
           'Google Bisnis, dan direktori lain. Bila struktur halaman ikut berubah, alamat halaman lama perlu dialihkan ke halaman baru supaya '
           'tautan yang ada tetap berfungsi.'),
        ],
      ),
      'seo': dict(
        lead='Jasa SEO IKN untuk perusahaan yang ingin ditemukan saat orang mencari layanan di kawasan Ibu Kota Nusantara. Kami petakan '
             'nama yang dipakai pencari, dari IKN dan Nusantara sampai Sepaku dan Penajam, lalu merapikan website dan profil Google Bisnis Anda.',
        bagian=[
          ('Banyak nama untuk satu kawasan',
           'Kawasan ini disebut dengan beberapa nama: IKN, Ibu Kota Nusantara, Nusantara, atau nama kecamatan dan kota terdekat seperti '
           'Sepaku, Penajam, dan Balikpapan. Setiap nama bisa membawa pencari dengan maksud berbeda. Riset kata kunci membantu memilih nama '
           'yang dipakai di judul dan heading, sementara variasi lain muncul secara wajar di isi. Menjejalkan semua nama ke satu halaman '
           'membuat halaman sulit dibaca dan berisiko dinilai buruk oleh mesin pencari.'),
          ('Pola pencarian yang masih berubah',
           'Di kawasan yang masih berkembang, kata yang dipakai orang untuk mencari layanan juga bisa berubah dari waktu ke waktu. Karena '
           'itu kami tidak berhenti di riset awal. Laporan berkala memuat kata kunci yang mulai mendatangkan kunjungan, halaman yang perlu '
           'diperbarui, dan pertanyaan baru yang layak dijawab dengan artikel. Perbaikannya kami kerjakan bertahap, tanpa menjanjikan '
           'peringkat tertentu. Rincian pekerjaannya bisa dibaca di halaman <a href="/services/seo">layanan SEO</a>.'),
        ],
        faq=[
          ('Apakah menulis kata IKN berulang kali di satu halaman membantu peringkat?',
           'Tidak. Pengulangan yang dipaksakan justru mengganggu pembaca. Kata utama cukup muncul di judul, heading, dan beberapa kali '
           'secara wajar di isi; nama lain seperti Nusantara atau Sepaku dipakai bila memang sesuai dengan layanan Anda. Riset kata kunci '
           'membantu memilih kata utamanya.'),
          ('Kantor kami di kawasan IKN belum punya alamat tetap. Bisakah tetap muncul di Google Maps?',
           'Bisa, dengan profil Google Bisnis sebagai usaha yang melayani area tertentu: alamat tidak ditampilkan, yang terlihat adalah '
           'wilayah layanannya. Verifikasi dilakukan pemilik usaha, lalu kami bantu melengkapi isi profil dan menyelaraskannya dengan website.'),
          ('Seberapa sering kata kunci website kami ditinjau ulang?',
           'Sesuai kesepakatan di awal kerja sama. Di setiap laporan berkala kami sampaikan kata kunci yang naik atau turun, halaman yang '
           'perlu diperbarui, dan usulan artikel baru. Untuk kawasan yang pola pencariannya masih berubah, peninjauan rutin lebih penting '
           'daripada riset sekali jalan.'),
        ],
      ),
      'starlink': dict(
        lead='Jasa pasang Starlink IKN untuk kantor proyek, ruang rapat lapangan, gudang material, dan mess pekerja di kawasan Ibu Kota '
             'Nusantara. Tim dari kantor pusat Altora di Balikpapan Utara menyurvei titik, memasang dudukan dan grounding, lalu menyambungkan '
             'kit ke jaringan Anda.',
        bagian=[
          ('Kantor proyek dengan banyak pengguna',
           'Kantor proyek dipakai banyak orang sekaligus: rapat online dengan owner, unggah laporan dan gambar kerja, serta CCTV proyek. '
           'Untuk itu kami sarankan Starlink Enterprise yang bisa disambung ke router dan jaringan milik kontraktor, dengan kabel 50 meter '
           'dari antena ke ruang perangkat. Access point dipasang per ruangan atau per kontainer supaya Wi-Fi merata, dan jaringan tamu bisa '
           'dipisah dari jaringan kantor. Bila ada jalur internet lain, router dual-WAN memindahkan koneksi otomatis saat salah satunya putus.'),
          ('Pengalaman jaringan di kawasan IKN',
           'Sejak 2021, tim Altora menangani pengadaan dan instalasi jaringan di Kota Balikpapan dan kawasan IKN. Pengalaman itu kami bawa '
           'ke pemasangan Starlink: survei jalur kabel, dudukan yang kokoh di atap kontainer atau tiang, grounding anti-petir, lalu uji '
           'koneksi bersama tim Anda. Untuk site yang belum tersambung listrik, kit dan Wi-Fi bisa diberi daya dari panel surya dan baterai. '
           'Pekerjaan kabel dan Wi-Fi di dalam gedung dikerjakan tim <a href="/jasa-instalasi-jaringan-balikpapan">instalasi jaringan '
           'Balikpapan</a>.'),
        ],
        faq=[
          ('Bisakah kit Starlink Enterprise disambungkan ke router dan switch milik kontraktor di IKN?',
           'Bisa. Kit Enterprise memakai kabel 50 meter dan bisa disambung ke router pihak ketiga atau jaringan Anda sendiri. Kami atur '
           'sambungannya, memisahkan jaringan tamu bila perlu, lalu menguji koneksi bersama tim IT proyek.'),
          ('Apakah jasa pasang Starlink di IKN bisa dikerjakan sebelum listrik proyek tersambung?',
           'Bisa. Kit dan perangkat Wi-Fi dapat diberi daya dari panel surya dan baterai yang dihitung dari kebutuhan dayanya. Setelah '
           'listrik proyek masuk, sumber daya bisa dipindah ke listrik tersebut tanpa memindahkan antena.'),
          ('Berapa banyak pengguna yang bisa memakai satu kit Starlink di kantor proyek?',
           'Tidak ada angka pasti, karena bergantung pada jenis pemakaian, misalnya rapat video, unggah gambar kerja, atau CCTV. Saat survei '
           'kami tanyakan pola pemakaiannya, lalu menyarankan tipe kit, jumlah access point, dan perlu tidaknya jalur internet kedua.'),
        ],
      ),
      'cctv': dict(
        lead='Jasa pasang CCTV IKN untuk site konstruksi, gudang material, kantor proyek, dan mess pekerja di kawasan Ibu Kota Nusantara. '
             'Kamera, perekam, dan akses lihat untuk owner, kontraktor, serta pengawas dipasang tim Altora dari kantor pusat Balikpapan Utara.',
        bagian=[
          ('Satu sistem untuk owner, kontraktor, dan pengawas',
           'Di proyek dengan banyak pihak, tidak semua orang perlu melihat semua kamera. VIGI VMS mengelola kamera dan NVR dari satu tempat '
           'dengan hak akses bertingkat: owner melihat progres dari kamera pilihan, kontraktor mengawasi area kerjanya, dan satpam memantau '
           'gerbang serta gudang. Bila proyek punya beberapa lokasi, semuanya tampil dalam satu tampilan. Analitik AI seperti '
           '<a href="/portofolio/deteksi-apd-ai">deteksi APD</a> bisa ditambahkan di kamera yang sama untuk tim K3.'),
          ('Area proyek yang luas dan pagar di malam hari',
           'Untuk area proyek yang luas, kamera panoramic dual-lens memberi gambar 32:9 yang disatukan tanpa celah, dan kamera pan tilt '
           'berputar 360° mengikuti objek yang bergerak. Di pagar dan gudang material, kamera bullet dengan analitik orang dan kendaraan '
           'membantu mengenali penyusup di malam hari. Rekaman disimpan di NVR lokal, jadi tetap tercatat saat koneksi internet terganggu. '
           'Titik pagar yang jauh dari panel listrik bisa memakai kamera dengan sistem tenaga surya.'),
        ],
        faq=[
          ('Bisakah owner proyek melihat kamera tanpa bisa mengubah pengaturan perekam?',
           'Bisa. Di VIGI VMS, hak akses diatur bertingkat: akun owner diberi hak melihat siaran langsung dan rekaman, sedangkan pengaturan '
           'kamera dan NVR hanya untuk admin yang ditunjuk.'),
          ('Kamera apa untuk memantau area proyek yang luas di IKN dari satu titik?',
           'Kamera panoramic dual-lens untuk pandangan lebar tanpa celah, atau kamera pan tilt yang berputar 360° dan mengikuti objek secara '
           'otomatis. Keduanya dipasang tinggi di tiang atau bangunan. Jumlah dan titiknya kami tentukan saat survei.'),
          ('Apakah sistem CCTV proyek bisa diserahkan ke pengelola gedung setelah pekerjaan selesai?',
           'Bisa. Sistem diuji bersama lalu dicatat dalam berita acara serah terima. Hak akses di VIGI VMS bisa diatur ulang untuk '
           'pengelola berikutnya, dan perawatan berkala dapat disepakati dengan pengelola baru sesuai kontrak.'),
        ],
      ),
    },
  ),

  # ═══════════════════════════════════════════════════════════════════════════════════════════
  'penajam-paser-utara': dict(
    fakta=[
      ('Penajam Paser Utara beribu kota di Penajam dan terdiri atas empat kecamatan: Babulu, Penajam, Sepaku, dan Waru.',
       'https://id.wikipedia.org/wiki/Kabupaten_Penajam_Paser_Utara'),
      ('Kabupaten ini dibentuk pada 2002 sebagai pemekaran Kabupaten Paser berdasarkan UU No. 7 Tahun 2002.',
       'https://id.wikipedia.org/wiki/Kabupaten_Penajam_Paser_Utara'),
      ('Penajam berada di sisi barat Teluk Balikpapan, berseberangan dengan Kota Balikpapan, dan terhubung dengan feri dari Pelabuhan Penajam ke Balikpapan.',
       'https://id.wikipedia.org/wiki/Teluk_Balikpapan'),
      ('Kehutanan, perkebunan, pertanian, perikanan, peternakan, dan pertambangan menjadi sektor ekonomi Penajam Paser Utara; sebagian Kecamatan Sepaku termasuk kawasan IKN.',
       'https://id.wikipedia.org/wiki/Kabupaten_Penajam_Paser_Utara'),
    ],
    halaman={
      'software-house': dict(
        lead='Penajam Paser Utara berada di seberang Teluk Balikpapan dari kantor pusat Altora. Dari sana kami menjalankan layanan software '
             'house Penajam Paser Utara untuk perusahaan, kontraktor, dan instansi di Penajam, Waru, Babulu, dan Sepaku dengan software custom, '
             'aplikasi, website, dan SEO.',
        bagian=[
          ('Empat kecamatan dengan kebutuhan berbeda',
           'Penajam adalah ibu kota kabupaten sekaligus pintu penyeberangan ke Balikpapan. Sebagian wilayah Sepaku termasuk kawasan IKN, '
           'sedangkan ekonomi kabupaten bertumpu pada perkebunan, pertanian, perikanan, kehutanan, dan pertambangan. Karena itu sistem yang '
           'dibutuhkan pun berbeda-beda: laporan proyek untuk kontraktor, pencatatan hasil kebun dan perikanan, sampai layanan dan website '
           'untuk instansi kabupaten. Kami mulai dari memetakan alur kerja Anda, bukan dari paket yang sudah jadi.'),
          ('Dekat dengan kantor pusat di Balikpapan',
           'Kantor pusat Altora di Jl. Soekarno Hatta, Muara Rapak, Balikpapan Utara melayani Penajam Paser Utara. Diskusi kebutuhan dan '
           'pelatihan pengguna bisa dijadwalkan di kantor Anda di Penajam atau di kantor kami di Balikpapan; kabari kami lewat WhatsApp '
           'sebelum datang. Di antara pertemuan, pengerjaan dan dukungan berjalan lewat video call dan WhatsApp, oleh tim in-house yang sama '
           'dari analisis sampai serah terima.'),
          ('Tim yang terbagi di dua sisi teluk',
           'Bila tim Anda terbagi antara kantor di Balikpapan dan lokasi kerja di Penajam Paser Utara, aplikasi web membuat semuanya '
           'bekerja di sistem yang sama: pengajuan dari lapangan, persetujuan dari kantor, dan laporan yang dibaca pimpinan dari HP. Hak '
           'akses diatur per peran, dan jejak perubahan tercatat. Panduan memilih vendor ada di artikel '
           '<a href="/blog/vendor-aplikasi-lokal-atau-luar-kaltim">vendor aplikasi lokal atau luar Kaltim</a>. Pimpinan tidak perlu '
           'menunggu berkas menyeberang untuk memberi persetujuan.'),
        ],
        faq=[
          ('Kami di Penajam. Bisakah rapat kebutuhan dilakukan di kantor pusat Altora di Balikpapan?',
           'Bisa. Kabari kami lewat WhatsApp untuk mengatur jadwal di kantor pusat, Jl. Soekarno Hatta, Muara Rapak, Balikpapan Utara. Bila '
           'lebih praktis, tim kami yang datang ke kantor Anda di Penajam Paser Utara untuk diskusi dan pelatihan.'),
          ('Tim kami terbagi antara Balikpapan dan Penajam Paser Utara. Bisakah memakai satu sistem?',
           'Bisa. Aplikasi web dibuka dari browser di kedua kantor, aplikasi HP dipakai tim lapangan, dan hak akses diatur per peran. Data '
           'tersimpan di satu tempat, jadi laporan dari Sepaku atau Babulu langsung terbaca di Balikpapan.'),
          ('Apa yang perlu kami siapkan sebelum diskusi kebutuhan dengan Altora?',
           'Cukup gambaran alur kerja yang berjalan sekarang: formulir atau berkas yang dipakai, siapa yang mengisi dan menyetujui, serta '
           'laporan yang dibutuhkan pimpinan. Contoh dokumen dari kantor Anda di Penajam Paser Utara membantu kami memahami prosesnya lebih cepat.'),
        ],
      ),
      'aplikasi': dict(
        lead='Jasa pembuatan aplikasi Penajam Paser Utara untuk kontraktor, logistik, kebun, perikanan, dan instansi: laporan lapangan, '
             'pencatatan pengiriman, penerimaan hasil panen, dan approval yang diisi dari Sepaku sampai Babulu, lalu langsung terbaca di kantor Anda.',
        bagian=[
          ('Pengiriman yang menyeberang Teluk Balikpapan',
           'Pengiriman antara Balikpapan dan Penajam bisa menyeberang Teluk Balikpapan dengan feri, sehingga satu kiriman melewati beberapa '
           'titik serah. Aplikasi pengiriman mencatat setiap tahap: muat di gudang asal, tiba di pelabuhan, menyeberang, dan diterima di '
           'lokasi tujuan, masing-masing dengan waktu, foto, dan tanda tangan penerima. Kantor melihat status setiap kiriman tanpa menelepon '
           'sopir. Untuk armada yang sudah memakai GPS, data posisinya bisa dibaca seperti pada proyek '
           '<a href="/portofolio/optimasi-rute-armada">monitoring rute armada distribusi</a> untuk operator logistik di Balikpapan.'),
          ('Penerimaan hasil kebun dan timbangan',
           'Bila usaha Anda menerima hasil kebun atau tangkapan dari banyak pemasok, setiap penerimaan perlu tercatat rapi: nama pemasok, '
           'berat, mutu, dan foto. Aplikasi mencatatnya di titik penerimaan, menghitung rekap per pemasok dan per periode, lalu menyiapkan '
           'laporan untuk pembayaran. Bila timbangan digital yang dipakai bisa mengeluarkan data, kami cek dulu cara menghubungkannya supaya '
           'angka berat tidak diketik ulang. Rekap per pemasok juga membantu membandingkan hasil dari musim ke musim.'),
        ],
        faq=[
          ('Bisakah aplikasi mencatat pengiriman yang menyeberang dari Balikpapan ke Penajam dengan feri?',
           'Bisa. Setiap kiriman punya status per tahap, misalnya dimuat, tiba di pelabuhan, menyeberang, dan diterima, masing-masing '
           'dengan waktu dan foto. Penerima menandatangani di layar HP, dan kantor melihat semua status tanpa perlu menelepon sopir.'),
          ('Bisakah berat dari timbangan digital langsung masuk ke aplikasi penerimaan hasil kebun?',
           'Bisa dijajaki. Kami cek dulu jenis timbangan dan cara datanya keluar, misalnya lewat kabel ke komputer. Bila memungkinkan, '
           'angka berat terbaca otomatis; bila tidak, aplikasi tetap memudahkan pencatatan dengan foto layar timbangan sebagai bukti.'),
          ('Instansi kami di Penajam ingin aplikasi layanan warga. Apakah bisa dimulai dari satu jenis layanan?',
           'Bisa. Kami sarankan memilih satu layanan yang paling banyak diajukan warga sebagai pilot, lalu menambah layanan lain setelah '
           'petugas dan warga terbiasa. Dokumen pengadaan, dari penawaran sampai berita acara serah terima, mengikuti ketentuan instansi Anda.'),
        ],
      ),
      'website': dict(
        lead='Jasa pembuatan website Penajam Paser Utara untuk usaha yang melayani dua sisi Teluk Balikpapan, kelompok usaha kebun dan '
             'perikanan, sekolah, serta instansi di empat kecamatan. Website yang jelas, cepat dibuka di HP, dan bisa diperbarui sendiri.',
        bagian=[
          ('Satu website untuk pelanggan di Penajam dan Balikpapan',
           'Usaha di Penajam bisa saja melayani pelanggan dari Balikpapan juga, dan sebaliknya. Daripada membuat dua website, satu website '
           'cukup dengan halaman wilayah layanan yang menjelaskan apa yang tersedia di masing-masing sisi teluk, cara memesan, dan kontak '
           'WhatsApp. Alamat usaha ditulis sama di website dan profil Google Bisnis, sedangkan halaman wilayah layanan menjelaskan '
           'jangkauan Anda. Struktur seperti ini juga lebih mudah dirawat.'),
          ('Halaman produk untuk hasil kebun dan perikanan',
           'Kelompok usaha dan UMKM yang menjual hasil kebun, olahan ikan, atau produk tani belum tentu butuh toko online penuh. Landing '
           'page dengan foto produk asli, keterangan singkat, cara pemesanan, dan tombol WhatsApp sering sudah cukup untuk mulai menerima '
           'pesanan. Isinya diperbarui sendiri lewat CMS saat musim panen atau stok berubah. Bila nanti butuh pencatatan stok dan nota, '
           'ada <a href="/aplikasi-toko">Altora Store</a>.'),
          ('Sekolah dan instansi di empat kecamatan',
           'Sekolah di Babulu atau Waru dan kantor instansi di Penajam butuh website yang bisa diurus operatornya sendiri: pengumuman, '
           'agenda, galeri kegiatan, dan dokumen yang mudah diunduh. Menu disusun dari pertanyaan yang paling sering diajukan orang tua '
           'murid dan warga, lalu operatornya kami latih. Setiap pengumuman punya alamat halaman sendiri, sehingga tautannya bisa '
           'dibagikan ke grup WhatsApp dan tetap bisa ditemukan lewat Google setelah lewat beberapa bulan.'),
        ],
        faq=[
          ('Kami punya gerai di Penajam dan gudang di Balikpapan. Bagaimana keduanya ditampilkan di website?',
           'Halaman kontak memuat kedua lokasi, masing-masing dengan alamat, jam buka, dan peta. Lokasi yang menerima pelanggan bisa punya '
           'profil Google Bisnis sendiri, dengan nama dan nomor telepon yang sama dengan website. Lokasi yang tidak menerima tamu cukup '
           'disebut di halaman wilayah layanan.'),
          ('Kelompok usaha perikanan kami ingin memajang produk di website tanpa toko online. Apakah bisa?',
           'Bisa. Produk ditampilkan dengan foto, keterangan, dan tombol WhatsApp berisi pesan awal yang menyebut nama produknya. Pembeli '
           'menghubungi langsung, dan pengurus memperbarui daftar produk sendiri lewat CMS.'),
          ('Apakah foto dari HP cukup untuk website usaha kami?',
           'Biasanya cukup, asalkan terang dan menunjukkan produk atau tempat usaha yang sebenarnya. Foto asli lebih meyakinkan daripada '
           'foto stok. Sebelum diunggah, gambar kami optimalkan supaya halaman tetap cepat dibuka.'),
        ],
      ),
      'seo': dict(
        lead='Jasa SEO Penajam Paser Utara untuk usaha dan instansi yang ingin ditemukan saat orang mencari dengan kata Penajam, PPU, atau '
             'nama kecamatan seperti Sepaku dan Waru. Kami audit website dan profil Google Bisnis, lalu menyusun perbaikan sesuai urutan dampaknya.',
        bagian=[
          ('Penajam, PPU, atau Penajam Paser Utara',
           'Nama kabupaten yang panjang membuat pencari bisa memakai bentuk pendek: Penajam, PPU, atau langsung nama kecamatan. Riset kata '
           'kunci menunjukkan bentuk mana yang dipakai untuk layanan Anda. Satu bentuk dipakai di judul halaman, bentuk lain muncul secara '
           'wajar di isi, dan singkatan PPU dijelaskan sekali supaya pembaca dari luar daerah tidak bingung. Nama kecamatan seperti Waru '
           'atau Babulu dipakai di halaman yang memang melayani wilayah itu.'),
          ('Bersaing dengan hasil dari seberang teluk',
           'Balikpapan adalah kota yang lebih besar, sehingga hasil pencarian untuk layanan di Penajam bisa didominasi usaha dari seberang '
           'teluk. Usaha yang benar-benar berada di Penajam Paser Utara perlu memperjelas lokasinya: profil Google Bisnis dengan titik yang '
           'tepat, halaman yang menyebut kecamatan yang dilayani, dan kontak lokal yang konsisten. Hasilnya kami ukur lewat laporan berkala, '
           'termasuk dari mana pengunjung datang dan tombol apa yang mereka klik.'),
        ],
        faq=[
          ('Apakah kata PPU perlu dipakai di website kami?',
           'Perlu dipertimbangkan, karena pencari bisa memakai singkatan. Kami cek dulu lewat riset kata kunci seberapa sering PPU dipakai '
           'untuk layanan Anda. Bila dipakai, singkatan itu muncul secara wajar di isi dan dijelaskan sekali, bukan diulang di setiap kalimat.'),
          ('Usaha kami di Penajam kalah oleh hasil pencarian dari Balikpapan. Apa yang bisa diperbaiki?',
           'Kami mulai dari profil Google Bisnis: titik lokasi, kategori, dan wilayah layanan. Lalu halaman layanan di website diperjelas '
           'dengan kecamatan yang dilayani dan kontak lokal. Peringkat terbentuk bertahap, dan perkembangannya kami laporkan tanpa janji posisi tertentu.'),
          ('Bagaimana kami tahu SEO berjalan untuk usaha di Penajam Paser Utara?',
           'Dari laporan berkala: kata kunci yang naik atau turun, jumlah kunjungan dari pencarian, dan tombol yang diklik pengunjung, '
           'misalnya telepon atau WhatsApp. Laporan disampaikan dengan bahasa yang mudah dipahami beserta langkah berikutnya.'),
        ],
      ),
      'starlink': dict(
        lead='Jasa pasang Starlink Penajam Paser Utara untuk kantor kontraktor, kebun dan sawah di pedalaman, rumah di permukiman baru, '
             'serta usaha di pesisir Teluk Balikpapan. Tim dari kantor pusat Altora di Balikpapan Utara menyurvei, memasang, dan menguji koneksi.',
        bagian=[
          ('Rumah dan usaha sebelum fiber masuk',
           'Di permukiman baru, jaringan fiber belum tentu sudah tersedia. Untuk rumah dan usaha kecil ada dua pilihan kit rumahan: '
           'Starlink V5 yang lebih ringan dan mudah dipasang, dengan Router Mini, atau Starlink V4 (Standard) dengan Router 3 atau Router '
           'Mini. Keduanya membawa kabel 15 meter. Saat survei kami tentukan titik di atap atau halaman yang pandangan langitnya terbuka, '
           'lalu Wi-Fi diatur supaya menjangkau ruangan yang dipakai. Bila nanti fiber masuk, Starlink bisa dijadikan jalur cadangan.'),
          ('Kantor kebun dan pos di lahan terbuka',
           'Di lahan kebun dan sawah yang terbuka, antena cenderung mudah mendapat pandangan langit, tetapi lebih terpapar angin dan petir. '
           'Dudukan kami pasang pada tiang yang kokoh, dan tiang dibumikan. Bila kantor kebun terdiri atas beberapa bangunan, access point '
           'outdoor menyebar Wi-Fi ke bangunan lain. Untuk pos tanpa listrik PLN, kit dan Wi-Fi diberi daya dari panel surya dan baterai; '
           'untuk site dengan kondisi berat, Starlink Performance (Gen 3) bisa dipertimbangkan.'),
        ],
        faq=[
          ('Kit rumahan mana yang lebih sesuai untuk rumah di Penajam Paser Utara, V5 atau V4?',
           'Keduanya kit rumahan dengan kabel 15 meter. V5 lebih ringan, mudah dipasang, dan memakai Router Mini; V4 (Standard) memakai '
           'Router 3 atau Router Mini. Pilihannya bergantung pada titik pemasangan dan luas area yang perlu Wi-Fi, yang kami cek saat survei.'),
          ('Apakah antena Starlink di lahan terbuka Penajam Paser Utara aman dari petir?',
           'Tidak ada pemasangan yang sepenuhnya bebas risiko petir. Tiang dan perangkat kami bumikan dengan grounding anti-petir untuk '
           'mengurangi risiko sambaran, dan titik pemasangan serta jalur kabel ditentukan saat survei.'),
          ('Apakah rincian dudukan dan kabel disepakati sebelum Starlink dipasang di lokasi kami di Penajam Paser Utara?',
           'Ya. Rinciannya tertulis di penawaran: tipe kit, jenis dudukan, panjang kabel, perangkat Wi-Fi, dan sumber daya. Bila ada yang '
           'ingin diubah, misalnya titik antena, kita sepakati sebelum pemasangan dimulai.'),
        ],
      ),
    },
  ),
}

SUMBER = {
  'bontang': ['https://id.wikipedia.org/wiki/Kota_Bontang'],
  'kutai-kartanegara': ['https://id.wikipedia.org/wiki/Kabupaten_Kutai_Kartanegara', 'https://id.wikipedia.org/wiki/Delta_Mahakam',
                        'https://id.wikipedia.org/wiki/Kota_Samarinda'],
  'kutai-timur': ['https://id.wikipedia.org/wiki/Kabupaten_Kutai_Timur', 'https://en.wikipedia.org/wiki/East_Kutai_Regency',
                  'https://kaltim.antaranews.com/berita/45229/luas-perkebunan-sawit-kutim-kukar-lampaui-paser'],
  'ikn': ['https://id.wikipedia.org/wiki/Ibu_Kota_Nusantara', 'https://id.wikipedia.org/wiki/Teluk_Balikpapan',
          'https://id.wikipedia.org/wiki/Kabupaten_Penajam_Paser_Utara', 'https://id.wikipedia.org/wiki/Kabupaten_Kutai_Kartanegara'],
  'penajam-paser-utara': ['https://id.wikipedia.org/wiki/Kabupaten_Penajam_Paser_Utara', 'https://id.wikipedia.org/wiki/Teluk_Balikpapan',
                          'https://kaltim.antaranews.com/berita/228898/aktivitas-pelabuhan-feri-penajam-balikpapan-terpantau-normal'],
}

CATATAN_KLAIM = [  # setiap klaim tentang Altora di teks -> sumber repo (di HEAD a804d454)
  ('Kantor terdekat: Bontang, Kutai Kartanegara, Kutai Timur dilayani dari cabang Samarinda; IKN dan Penajam Paser Utara dari kantor pusat Balikpapan',
   'scripts/regions.py (office per kota) + scripts/site_data.py:12,15 (di HEAD a804d454)'),
  ('Kantor pusat Jl. Soekarno Hatta, Muara Rapak, Balikpapan Utara; cabang Samarinda di Palaran (Jl. Dayak ASB, Bukuan)',
   'scripts/site_data.py:12,15,27,235-236 (di HEAD a804d454)'),
  ('Diskusi kebutuhan dan pelatihan pengguna dijadwalkan di lokasi; pengerjaan dan dukungan lewat video call dan WhatsApp',
   'scripts/build_area.py:36 (base wilayah Kaltim) (di HEAD a804d454)'),
  ('Tim in-house yang sama dari analisis sampai serah terima',
   'scripts/build_local.py:55,90-93 (ahli in-house) (di HEAD a804d454)'),
  ('Tim lapangan memasang CCTV, rak, dan jaringan di seluruh Kalimantan Timur',
   'scripts/infra_kota_data.py:15 (KALTIM_TEAM) (di HEAD a804d454)'),
  ('Sejak 2021 tim Altora menangani pengadaan dan instalasi jaringan di Kota Balikpapan dan kawasan IKN (hanya di starlink IKN)',
   'scripts/build_about.py:13 (TIMELINE) + scripts/kota_utama_data.py:390 (di HEAD a804d454)'),
  ('Aplikasi menyimpan isian/foto/lokasi di HP saat sinyal hilang lalu mengirimnya saat terhubung',
   'scripts/build_services.py:118 (Mode offline) + scripts/kota_utama_data.py:161 + scripts/build_local.py:476 (di HEAD a804d454)'),
  ('Check-in lokasi GPS, foto bukti, tanda tangan di layar HP, notifikasi',
   'scripts/build_services.py:120 + scripts/build_area.py:140 (di HEAD a804d454)'),
  ('Hak akses per peran; setiap orang hanya melihat dan mengubah tugasnya; jejak perubahan tercatat',
   'scripts/build_services.py:60,63 + scripts/build_trust.py:233 (di HEAD a804d454)'),
  ('Rekap diekspor ke Excel atau PDF',
   'scripts/kota_utama_data.py:170 (di HEAD a804d454)'),
  ('Data lama bisa disambungkan atau dipindahkan',
   'scripts/copy_fix.py:88 (Integrasi dengan sistem dan data lama) + scripts/build_aplikasi.py:65 (migrasi data) (di HEAD a804d454)'),
  ('Mulai dari pilot lalu diperluas',
   'scripts/build_local.py:67 + scripts/kota_utama_data.py:134 (di HEAD a804d454)'),
  ('Kode sumber, data, dan akses server sesuai kontrak',
   'scripts/kota_utama_data.py:118 + scripts/build_local.py:143 (di HEAD a804d454)'),
  ('Penawaran, kontrak, invoice, dan berita acara serah terima untuk instansi',
   'scripts/build_kaltim_hw.py:232 + scripts/build_local.py:482 (di HEAD a804d454)'),
  ('Altora FieldOps: Permit to Work, JSA, insiden, CAPA, aset berat, sertifikasi dan MCU kru, peringatan jatuh tempo',
   'scripts/build_app_seo.py:64,67,78 (di HEAD a804d454)'),
  ('Altora Office: papan Kanban, tugas, dokumen, permintaan barang, inventaris, pengeluaran',
   'scripts/build_app_seo.py:84,93,98 (di HEAD a804d454)'),
  ('Altora Store untuk stok dan nota toko',
   'scripts/build_aplikasi.py:86-87 + scripts/kota_utama_data.py:172 (di HEAD a804d454)'),
  ('Contoh HRIS mobile untuk Bukit Baiduri Energi: absensi, cuti, payroll, slip gaji (tanpa lokasi)',
   'scripts/portofolio_data.py:174-177 (di HEAD a804d454)'),
  ('Contoh fleet management armada hauling untuk kontraktor tambang di Kalimantan Timur: posisi, CAN-Bus, perjalanan, status unit, geofence, laporan operasi',
   'scripts/portofolio_data.py:65-68 (di HEAD a804d454)'),
  ('Contoh pemantau lahan untuk perkebunan sawit di Kalimantan Timur: sensor, jaringan LoRa',
   'scripts/portofolio_data.py:102-105 (di HEAD a804d454)'),
  ('Contoh pemantau ruang server dan gudang: sensor suhu, kelembapan, kebocoran, asap, peringatan WhatsApp',
   'scripts/portofolio_data.py:79-82 (di HEAD a804d454)'),
  ('Contoh anjungan layanan mandiri (Kios-K): layar sentuh, printer, warga mencetak sendiri, petugas fokus verifikasi',
   'scripts/portofolio_data.py:72-75 (di HEAD a804d454)'),
  ('Contoh monitoring rute armada distribusi untuk operator logistik di Balikpapan',
   'scripts/portofolio_data.py:126-129 (di HEAD a804d454)'),
  ('Contoh absensi pengenalan wajah dari kamera untuk Universitas Mulawarman',
   'scripts/portofolio_data.py:118-121 (di HEAD a804d454)'),
  ('Contoh Lentera untuk BPR dan koperasi di Kalimantan Timur',
   'scripts/portofolio_data.py:190-193 (di HEAD a804d454)'),
  ('Contoh POMPy BATARA untuk Diskominfosandi Kabupaten Barito Utara (Kalimantan Tengah)',
   'scripts/portofolio_data.py:158-161 (di HEAD a804d454)'),
  ('Alur editorial CMS seperti website FEB Unmul; pengelola isi dilatih saat serah terima',
   'scripts/portofolio_data.py:199,203 + scripts/kota_utama_data.py:221,251-252 (di HEAD a804d454)'),
  ('Gambar dioptimalkan untuk layar HP; mengukur dari mana pengunjung datang dan tombol yang diklik',
   'scripts/build_services.py:79-80 (di HEAD a804d454)'),
  ('SEO lokal: Profil Google Bisnis, halaman per area, konsistensi nama-alamat-telepon; laporan berkala',
   'scripts/build_services.py:96 + scripts/build_area.py:158 (di HEAD a804d454)'),
  ('Analitik AI deteksi APD di kamera',
   'scripts/build_kaltim_hw.py:123,269 + scripts/portofolio_data.py:110 (di HEAD a804d454)'),
  ('VIGI Aurora: berwarna di lokasi sangat gelap tanpa lampu sorot',
   'scripts/pengadaan_data.py:35-41 (di HEAD a804d454)'),
  ('VIGI turret: audio dua arah, sirene, lampu peringatan, active defense',
   'scripts/pengadaan_data.py:20-25 (di HEAD a804d454)'),
  ('VIGI bullet: pagar dan perimeter, analitik orang dan kendaraan',
   'scripts/pengadaan_data.py:26-34 (di HEAD a804d454)'),
  ('VIGI pan tilt 360 derajat dengan auto tracking',
   'scripts/pengadaan_data.py:44-49 (di HEAD a804d454)'),
  ('VIGI panoramic dual-lens 32:9 dan fisheye 360 derajat untuk lobi',
   'scripts/pengadaan_data.py:50-58 (di HEAD a804d454)'),
  ('Mini dome untuk plafon rendah',
   'scripts/pengadaan_data.py:14-19 (di HEAD a804d454)'),
  ('Kamera 4G dengan Nano SIM',
   'scripts/pengadaan_data.py:59-64 (di HEAD a804d454)'),
  ('NVR dengan pencarian rekaman berdasarkan orang dan kendaraan',
   'scripts/pengadaan_data.py:65-73 (di HEAD a804d454)'),
  ('Video decoder: puluhan kamera sekaligus di beberapa layar besar',
   'scripts/pengadaan_data.py:74-79 (di HEAD a804d454)'),
  ('VIGI Solar: panel surya dan baterai lithium untuk proyek, kebun, tambak',
   'scripts/pengadaan_data.py:80-85 (di HEAD a804d454)'),
  ('VIGI VMS: banyak lokasi dalam satu tampilan, hak akses bertingkat',
   'scripts/pengadaan_data.py:86-92 (di HEAD a804d454)'),
  ('UPS untuk NVR dan switch PoE',
   'scripts/build_kaltim_hw.py:125 + scripts/infra_kota_data.py:52 (di HEAD a804d454)'),
  ('Sambungan nirkabel 5 GHz antar bangunan',
   'scripts/infra_kota_data.py:169,186 (di HEAD a804d454)'),
  ('Perawatan berkala sesuai kontrak; uji bersama dan berita acara serah terima',
   'scripts/build_kaltim_hw.py:126 (CCTV_DOS) + scripts/infra_kota_data.py:58 + scripts/build_infra.py:129 (di HEAD a804d454)'),
  ('Starlink: survei titik, dudukan kokoh, grounding anti-petir, Wi-Fi repeater/mesh/access point outdoor, failover dual-WAN, panel surya dan baterai',
   'scripts/build_kaltim_hw.py:115-120,56,62 (di HEAD a804d454)'),
  ('Router Mikrotik dual-WAN, koneksi pindah otomatis',
   'scripts/build_infra.py:120 + scripts/kota_utama_data.py:387 (di HEAD a804d454)'),
  ('Penawaran tertulis berisi kit, dudukan, kabel, Wi-Fi, dan daya sebelum pekerjaan dimulai',
   'scripts/build_kaltim_hw.py:172,207 (di HEAD a804d454)'),
  ('Starlink V5: Router Mini, kickstand, pipe adapter, kabel 15 m, lebih ringan dan mudah dipasang',
   'scripts/pengadaan_data.py:105-110 (di HEAD a804d454)'),
  ('Starlink V4 (Standard): Router 3 atau Router Mini, kabel 15 m',
   'scripts/pengadaan_data.py:111-116 (di HEAD a804d454)'),
  ('Starlink Mini: Wi-Fi terintegrasi, daya DC dari aki',
   'scripts/pengadaan_data.py:117-122 (di HEAD a804d454)'),
  ('Starlink Enterprise: kabel 50 m, router pihak ketiga, lokasi bisnis tetap',
   'scripts/pengadaan_data.py:129-134 (di HEAD a804d454)'),
  ('Starlink Performance (Gen 3): angin kencang, panas, getaran, pemakaian sambil bergerak',
   'scripts/pengadaan_data.py:135-140 (di HEAD a804d454)'),
  ('Pengadaan dan pemasangan kit Starlink di seluruh Kalimantan Timur (bukan mitra resmi; tidak disebut sebagai mitra di teks)',
   'scripts/build_kaltim_hw.py:3,224,226 (di HEAD a804d454)'),
]
