"""Halaman /about. Jalankan lewat scripts/build_all.sh."""
import re, html, pathlib, sys
from urllib.parse import quote
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_area import shell, SITE, WA, update_sitemap
from build_trust import STATS
from build_makna import makna_html, CSS_LINK as MAKNA_CSS
from site_data import OFFICES, ORG_ID, SITE as _SITE, one_line, maps_link, org_full, office_node, map_html, HOME_FAQ, ORG_FAQ, person_node

# Perjalanan Altora (urutan waktu, dari yang paling awal). Tautan opsional ke halaman portofolio yang ada.
TIMELINE = [
    ('2019', 'Fondasi riset dan rekayasa', 'Tim Altora membangun keahlian di software development, AI, dan IoT. Karya tim meraih penghargaan di kompetisi tingkat nasional dan internasional, dan risetnya terbit di sejumlah jurnal akademik tentang AI dan software.', []),
    ('2021', 'Infrastruktur jaringan Balikpapan dan IKN', 'Menangani pengadaan dan instalasi jaringan di Kota Balikpapan dan kawasan IKN.', []),
    ('2024', 'Sistem terpadu untuk perguruan tinggi', 'Fakultas Farmasi Universitas Mulawarman mempercayakan software custom dan sistem absensi AI berbasis kamera kepada Altora.',
     [('Absensi AI', '/portofolio/smart-attendance-unmul'), ('Website Farmasi', '/portofolio/website-farmasi-unmul'), ('CCTV AI', '/portofolio/cctv-ai-farmasi-unmul')]),
    ('Awal 2025', 'Pemerintah Kota Samarinda', 'Pengadaan hardware custom, komputer, dan kebutuhan kantor untuk 9 kelurahan di Samarinda.', [('Kios mandiri kelurahan', '/portofolio/kios-mandiri-kelurahan')]),
    ('2025', 'Universitas Mulawarman kembali mempercayakan', 'Fakultas Ekonomi dan Bisnis serta Fakultas Farmasi Universitas Mulawarman mempercayakan pembaruan sistem surat-menyurat dan administrasi internal kampus, beserta landing page untuk kedua fakultas.',
     [('Website FEB', '/portofolio/website-feb-unmul'), ('Website Farmasi', '/portofolio/website-farmasi-unmul')]),
    ('Pertengahan 2025', 'Pemerintah Kabupaten Barito Utara', 'Kerja sama pengembangan aplikasi untuk Pemerintah Kabupaten Barito Utara, memperluas layanan ke luar Kalimantan Timur.', []),
    ('Akhir 2025', 'Divisi riset dan pengembangan AI', 'Riset dan pengembangan AI secara internal, lalu menerapkannya langsung di software yang dipakai klien.', []),
    ('2026', 'ERP dengan Raphael, AI Assistant Altora', 'Berbagai software ERP buatan Altora kini terintegrasi dengan Raphael, AI Assistant yang dikembangkan sendiri oleh Altora.', []),
    ('2026', 'Rumah Makan Nasi Padang Payakumbuah', 'Kembali dipercaya menangani pengadaan dan instalasi infrastruktur serta sistem keamanan untuk Rumah Makan Nasi Padang Payakumbuah.', [('Lihat proyeknya', '/portofolio/rm-payakumbuah')]),
]

root = pathlib.Path(__file__).resolve().parent.parent
e = lambda t: html.escape(str(t), quote=True)
WORK = [
    ('Software custom', 'Aplikasi web dan HP, sistem internal, dan integrasi, dibuat mengikuti proses kerja Anda.', 'code',
     ['Aplikasi web & mobile', 'Integrasi dengan sistem yang ada', 'Dashboard & laporan']),
    ('Website & SEO', 'Website company profile dan instansi yang cepat, mudah diperbarui, dan mudah ditemukan di Google.', 'brief',
     ['Website & CMS', 'SEO teknis & lokal', 'Konten & artikel']),
]
VALUES = [('Jelas', 'Lingkup, jadwal, dan tanggung jawab ditulis sejak awal.'), ('Terbuka', 'Progres ditunjukkan bertahap, bukan hanya di akhir.'),
          ('Bertanggung jawab', 'Satu penanggung jawab dari survei sampai serah terima.'), ('Berkelanjutan', 'Dukungan tetap ada setelah sistem dipakai.')]
STEPS = [('Konsultasi', 'Memahami kebutuhan dan tujuan Anda. Gratis.'), ('Analisis & rancangan', 'Pelajari alur kerja, lalu susun solusi.'),
         ('Penawaran', 'Proposal dan rencana kerja tertulis.'), ('Pengerjaan', 'Pengembangan bertahap dengan demo berkala.'),
         ('Serah terima & dukungan', 'Pelatihan pengguna dan dukungan setelah dipakai.')]
COLLAGE = ['/assets/img/apps/office-board.webp', '/assets/img/apps/teams-overview.webp', '/assets/img/apps/word-main.webp']
MOSAIC = ['/assets/img/apps/office-board.webp', '/assets/img/apps/office-project.webp', '/assets/img/apps/control-center-board.webp']
# Grid 3 kolom: tetap 6 aplikasi. Altora ERP paling depan; Altora Word (juga Sheets, Slides) tetap ada di /aplikasi dan footer.
APPS = [('erp', 'Altora ERP', 'Penjualan, pembelian, gudang, keuangan, dan pajak', 'erp-overview'),
        ('fieldops', 'Altora FieldOps', 'Operasional lapangan tambang dan migas', 'fieldops-overview'), ('office', 'Altora Office', 'Proyek, tugas, dan operasional kantor', 'office-board'), ('teams', 'Altora Teams', 'KPI, cuti, dan kalender kerja tim', 'teams-overview'),
        ('control-center', 'Altora Control Center', 'Pusat kendali server, website, dan proyek', 'control-center-board'),
        ('store', 'Altora Store', 'Stok, PO, nota, dan laporan toko', 'store-penjualan')]
SERVICES = [('software-custom', 'Software custom', 'Aplikasi dan sistem internal mengikuti proses Anda.'), ('web-custom', 'Web custom', 'Portal, dashboard, dan aplikasi web dari nol.'),
            ('mobile-app-custom', 'Aplikasi mobile', 'Android dan iOS untuk tim lapangan dan pelanggan.'), ('ai-custom', 'AI custom', 'Asisten, otomasi dokumen, analisis data, visi komputer.'),
            ('private-ai', 'AI lokal', 'Model AI di server Anda, data tidak keluar.'), ('iot-custom', 'IoT custom', 'Sensor dan perangkat terhubung ke aplikasi.'),
            ('tracking', 'Tracking', 'Pelacakan kendaraan, armada, dan aset.'), ('website-seo', 'Website', 'Company profile dan website instansi.'), ('seo', 'SEO', 'Audit, on-page, dan SEO lokal.'),
            ('cctv', 'Pasang CCTV', 'Kamera, NVR, tenaga surya, dan 4G.'), ('smart-lock', 'Smart lock', 'Kunci pintu digital dan akses tamu.'), ('smart-home', 'Smart home', 'Kunci, lampu, AC, dan kamera dalam satu aplikasi.')] + [('it-support', 'IT support bulanan', 'Komputer, jaringan, server, dan backup.')]
ICO = {
    'brief': '<rect height="13" rx="2" width="18" x="3" y="7"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 12h18"/>',
    'chip': '<rect height="12" rx="2" width="12" x="6" y="6"/><path d="M9.5 9.5h5v5h-5zM9 3v3M15 3v3M9 18v3M15 18v3M3 9h3M3 15h3M18 9h3M18 15h3"/>',
    'code': '<path d="m9 8-4 4 4 4M15 8l4 4-4 4M13 6l-2 12"/>',
    'pin': '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/>',
}
# "Altora dalam angka & fakta": hanya fakta yang sudah dikonfirmasi (site_data.FACTS, OFFICES, HOME_FAQ). Setiap jawaban
# ditulis sebagai kalimat utuh yang bisa dikutip apa adanya oleh mesin pencari dan asisten AI.
FAKTA = [
    ('Nama', 'Altora Indonesia, juga dikenal sebagai Altora.'),
    ('Jenis usaha', 'Software house dan penyedia solusi teknologi: software custom, aplikasi web dan mobile, website, SEO, AI, IoT, serta pengadaan dan pemasangan perangkat.'),
    ('Berdiri', 'Altora Indonesia berdiri di Samarinda, Kalimantan Timur, pada 2019 dan sudah beroperasi lebih dari 6 tahun.'),
    ('Kantor pusat', 'Jl. Soekarno Hatta, Muara Rapak, Balikpapan Utara, Kota Balikpapan, Kalimantan Timur.'),
    ('Cabang', 'Balikpapan Utara (Jl. Soekarno Hatta, Muara Rapak) dan Bekasi (Kaliabang Tengah, Bekasi Utara).'),
    ('Tim', '13 ahli in-house yang menangani analisis, desain, pengembangan, pengujian, pelatihan, dan dukungan.'),
    ('Proyek', 'Lebih dari 50 proyek telah diselesaikan untuk instansi, kampus, dan perusahaan.'),
    ('Klien', 'Antara lain Pemerintah Kota Samarinda, Universitas Mulawarman, Institut Teknologi Kalimantan, STT Migas Balikpapan, dan Diskominfosandi Kabupaten Barito Utara.'),
    ('Administrasi', 'Setiap pekerjaan memakai kontrak tertulis, invoice, dan berita acara serah terima.'),
    ('Wilayah layanan', 'Samarinda dan Balikpapan langsung dari kantor Altora; kabupaten/kota lain di Kalimantan Timur dari kantor terdekat; software juga dikerjakan jarak jauh untuk seluruh Indonesia.'),
    ('Kontak', 'Telepon/WhatsApp +62 851-9091-1170, email hello@altora.id, situs altora.id.'),
]
ico = lambda n: f'<svg aria-hidden="true" viewBox="0 0 24 24">{ICO[n]}</svg>'


def build():
    stats = ''.join(f'<div><b>{e(v)}</b><span>{e(k)}</span></div>' for v, k, *_ in STATS)
    work = ''.join(f'<article class="ab-div"><span class="ab-div-ico">{ico(i)}</span><h3>{e(t)}</h3><p>{e(d)}</p>'
                   '<ul>' + ''.join(f'<li>{e(x)}</li>' for x in pts) + '</ul></article>' for t, d, i, pts in WORK)
    timeline = ''.join(f'<li class="tl-item"><span class="tl-year">{e(y)}</span><div class="tl-body"><h3>{e(t)}</h3><p>{e(d)}</p>'
                       + (('<p class="tl-links">' + ''.join(f'<a href="{u}">{e(n)} →</a>' for n, u in L) + '</p>') if L else '') + '</div></li>' for y, t, d, L in TIMELINE)
    steps = ''.join(f'<li><span class="ab-tl-year">{n}</span><div><b>{e(t)}</b><p>{e(d)}</p></div></li>' for n, (t, d) in enumerate(STEPS, 1))
    values = ''.join(f'<div><b>{e(t)}</b><p>{e(d)}</p></div>' for t, d in VALUES)
    apps = ''.join(f'<a class="ab-app" href="/aplikasi/{k}"><span class="ab-app-pic"><img alt="{e(n)}" loading="lazy" src="/assets/img/apps/{im}.webp"/></span><b>{e(n)}</b><span>{e(d)}</span></a>' for k, n, d, im in APPS)
    svcs = ''.join(f'<a class="ab-svc" href="/services/{k}"><i>{n:02d}</i><b>{e(t)}</b><span>{e(d)}</span></a>' for n, (k, t, d) in enumerate(SERVICES, 1))
    collage = ''.join(f'<figure class="ap2-shot ab-c{i}"><div class="ap2-bar"><i></i><i></i><i></i></div><img alt="" {"" if i == 1 else "loading=lazy "}src="{u}"/></figure>' for i, u in enumerate(COLLAGE, 1))
    # kantor tanpa kunjungan tamu (cabang Bekasi, keputusan pemilik 16 Des 2026): alamat tetap tampil, tanpa tautan peta, dengan keterangan jujur
    offices = ''.join(f'<a class="ab-office" href="{e(maps_link(o))}" rel="noopener" target="_blank"><span class="ab-office-ico">{ico("pin")}</span>'
                      f'<span><small>{"Kantor pusat" if o["hq"] else "Cabang"}</small><b>{e(o["label"])}</b><span>{e(one_line(o))}</span><em>Buka di Google Maps →</em></span></a>'
                      if o.get('terima_tamu', True) else
                      f'<div class="ab-office"><span class="ab-office-ico">{ico("pin")}</span>'
                      f'<span><small>Cabang</small><b>{e(o["label"])}</b><span>{e(one_line(o))}</span>'
                      '<span>Kantor ini tidak menerima kunjungan; pertemuan tatap muka kami atur di lokasi Anda.</span></span></div>' for o in OFFICES)
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in ORG_FAQ + HOME_FAQ[:2])
    msg = 'Halo Altora, saya ingin berdiskusi tentang kebutuhan software, website, atau SEO.'
    body = f'''<main class="ct-page ab-page">
<section class="ab-hero"><div class="ct-wrap ab-hero-grid">
<div class="ab-hero-copy"><p class="eyebrow eyebrow-purple">Tentang Altora</p>
<h1>Jasa pembuatan software, website, dan SEO untuk bisnis dan instansi.</h1>
<p class="ct-lead">Altora Indonesia berkantor pusat di Balikpapan, dengan cabang di Samarinda dan Bekasi. Kami membuat aplikasi custom dan website sesuai kebutuhan Anda, lalu membantu agar mudah ditemukan di Google. Kami juga membangun dan memakai sendiri aplikasi seperti Altora Office, Altora Teams, dan Altora Control Center.</p>
<div class="ab-actions"><a class="btn btn-purple" href="{WA}{quote(msg)}" rel="noopener" target="_blank">Diskusi dengan tim kami</a><a class="pd-link" href="/aplikasi">Lihat aplikasi kami →</a></div></div>
<div class="ab-collage">{collage}</div>
</div></section>
{makna_html()}
<section class="ab-sec ab-facts-sec" id="profil"><div class="ct-wrap ab-facts"><div><p class="eyebrow eyebrow-purple">Profil singkat</p><h2>Tentang Altora Indonesia</h2></div>
<div class="ab-facts-text"><p>Altora Indonesia (Altora) adalah software house yang berkantor pusat di Jl. Soekarno Hatta, Muara Rapak, Balikpapan Utara, Kota Balikpapan, Kalimantan Timur. Altora berdiri di Samarinda pada 2019 dan memiliki kantor cabang di Samarinda (Jl. Dayak ASB, Bukuan, Kecamatan Palaran) dan di Bekasi (Kaliabang Tengah, Bekasi Utara, Jawa Barat).</p>
<p>Altora membuat software custom, aplikasi web dan mobile, website, SEO, AI, dan IoT, serta menyediakan pengadaan dan pemasangan perangkat seperti CCTV, jaringan, server rack, GPS tracker, dan kit Starlink untuk perusahaan dan instansi di Kalimantan Timur. Pasang CCTV rumahan, smart lock, smart home, dan IT support bulanan juga dilayani di seluruh Kalimantan Timur.</p>
<p>Selama lebih dari 6 tahun, Altora telah menyelesaikan lebih dari 50 proyek bersama 13 ahli in-house. Klien Altora antara lain Pemerintah Kota Samarinda, Universitas Mulawarman, Institut Teknologi Kalimantan, STT Migas Balikpapan, dan Diskominfosandi Kabupaten Barito Utara.</p>
<p>Kontak: telepon/WhatsApp +62 851-9091-1170, email hello@altora.id, situs <a href="/">altora.id</a>. Halaman kota: <a href="/software-house-samarinda">software house Samarinda</a>, <a href="/software-house-balikpapan">software house Balikpapan</a>, dan <a href="/software-house-kalimantan-timur">software house Kalimantan Timur</a>.</p>
<p><b>Diliput media.</b> Pendiri Altora, Richard Chandra Tjiang, menjadi pembicara talkshow &ldquo;Agentic Employee&rdquo; di IDE.IND Samarinda yang diliput sejumlah media. <a href="/liputan">Lihat liputan media</a>.</p></div></div></section>
<section aria-labelledby="perjalananTitle" class="ab-sec tl-sec" id="perjalanan"><div class="ct-wrap"><div class="ab-head"><p class="eyebrow eyebrow-purple">Perjalanan Altora</p><h2 id="perjalananTitle">Dari riset ke sistem yang dipakai instansi dan bisnis</h2></div>
<ol class="tl">{timeline}</ol></div></section>
<section class="ab-sec ab-stats-sec"><div class="ct-wrap"><div class="ts-stats">{stats}</div></div></section>
<section class="ab-sec"><div class="ct-wrap"><div class="ab-head"><p class="eyebrow eyebrow-purple">Yang kami kerjakan</p><h2>Dari ide sampai aplikasi yang dipakai</h2><p class="ab-p">Layanan software, perangkat, dan dukungan IT, bisa diambil satu per satu atau digabung dalam satu proyek.</p></div>
<div class="ab-svcs">{svcs}</div></div></section>
<section class="ab-sec ab-dark"><div class="ct-wrap ab-vm">
<div class="ab-vision"><p class="eyebrow">Cara kerja</p><ol class="ab-mission">{''.join(f'<li>{e(t)}: {e(d)}</li>' for t, d in STEPS)}</ol></div>
<div><p class="eyebrow">Prinsip kami</p><div class="ab-values">{values}</div></div></div></section>
<section class="ab-sec ab-soft"><div class="ct-wrap"><div class="ab-head"><p class="eyebrow eyebrow-purple">Aplikasi buatan sendiri</p><h2>Lebih dari 20 aplikasi yang kami kembangkan</h2><p class="ab-p">Beberapa yang paling sering kami tunjukkan ke klien. Setiap aplikasi bisa didemokan dan disesuaikan.</p></div>
<div class="ab-appgrid">{apps}</div><p class="ab-more"><a class="pd-link" href="/aplikasi">Lihat semua aplikasi →</a></p></div></section>
<section class="ab-sec"><div class="ct-wrap ab-split ab-split-even">
<div class="ab-legal"><p class="eyebrow eyebrow-purple">Dokumen</p><h2>Administrasi yang rapi</h2>
<ul><li>Kontrak tertulis di setiap pekerjaan</li><li>Penawaran dan invoice yang jelas</li><li>Berita acara serah terima</li></ul></div>
<div><p class="eyebrow eyebrow-purple">Kantor</p><h2>Alamat kantor kami</h2><div class="ab-offices">{offices}</div>{map_html()}</div></div></section>
<section class="ab-sec"><div class="ct-wrap svd-faq"><div class="pd-block-head"><h2>Pertanyaan tentang Altora</h2></div><div>{faq}</div></div></section>
<section class="pd-cta"><div class="ct-wrap pd-cta-inner"><div><h2>Siap mulai? Ceritakan kebutuhan Anda.</h2><p>Konsultasi gratis, tanpa kewajiban lanjut.</p></div><a class="btn btn-purple" href="{WA}{quote(msg)}" rel="noopener" target="_blank">Konsultasi gratis</a></div></section>
</main>'''
    ld = {'@context': 'https://schema.org', '@graph': [org_full(), person_node()] + [office_node(o) for o in OFFICES] + [
          {'@type': 'AboutPage', '@id': SITE + '/about#halaman', 'name': 'Tentang Altora Indonesia', 'url': SITE + '/about', 'inLanguage': 'id-ID',
           'isPartOf': {'@id': SITE + '/#website'}, 'about': {'@id': ORG_ID}, 'mainEntity': {'@id': ORG_ID}, 'publisher': {'@id': ORG_ID}},
          {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Beranda', 'item': SITE + '/'},
                                                          {'@type': 'ListItem', 'position': 2, 'name': 'Tentang', 'item': SITE + '/about'}]}]}
    return shell('Tentang Altora Indonesia: Software House Kaltim sejak 2019',
                 'Altora: software house asal Samarinda sejak 2019, kini berkantor pusat di Balikpapan dengan cabang Samarinda dan Bekasi. 50+ proyek, 13 ahli in-house.',
                 '/about', SITE + COLLAGE[0], ld, body, extra_head='<link rel="stylesheet" href="/assets/css/local-seo.css?v=20261119a"/>' + MAKNA_CSS)


if __name__ == '__main__':
    (root / 'about.html').write_text(build(), encoding='utf-8')
    update_sitemap(['/about'], lastmod='2026-12-16')   # wilayah layanan perangkat: seluruh Kaltim (keputusan pemilik 16 Des 2026)
    # peta kantor pusat juga di /contact (halaman tulisan tangan; disisipkan di antara penanda)
    c = root / 'contact.html'; t = c.read_text(encoding='utf-8')
    block = f'<!-- peta:start -->{map_html()}<!-- peta:end -->'
    if '<!-- peta:start -->' in t:
        t = re.sub(r'<!-- peta:start -->.*?<!-- peta:end -->', lambda _: block, t, flags=re.S)
    else:
        t = t.replace('<p class="ct-muted">Kantor pusat di Balikpapan', block + '<p class="ct-muted">Kantor pusat di Balikpapan', 1)
    c.write_text(t, encoding='utf-8')
    print('about.html dibuat, peta kantor di contact.html')
