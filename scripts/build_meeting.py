"""Bangun halaman /jadwal-meeting dari kerangka contact.html (head, header, footer sama).
Data slot diambil di browser dari /api/meet/slots (Pages Functions + D1). Teks halaman tetap di HTML demi SEO.
Jalankan dari root repo:  python3 scripts/build_meeting.py"""
import json, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
src = (root / 'contact.html').read_text(encoding='utf-8')
_m = re.search(r'<main\b[^>]*class="ct-page"[^>]*>', src)   # contact.html bisa sudah diberi id="main" oleh apply_foundation
head, rest = src[:_m.start()], src[_m.end():]
footer = rest.split('</main>', 1)[1]

URL = 'https://altora.id/jadwal-meeting'
TITLE = 'Jadwalkan Meeting dengan Altora: Online atau Tatap Muka'
DESC = ('Pilih jadwal meeting dengan tim Altora: Senin–Jumat pukul 09.00–22.00 WITA, online atau tatap muka '
        'di Balikpapan dan Samarinda. Dikonfirmasi lewat WhatsApp.')
OG_DESC = 'Pilih hari dan jam yang cocok. Online dari mana saja, atau tatap muka di Balikpapan dan Samarinda.'

head = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', head, count=1, flags=re.S)
head = re.sub(r'<meta content="[^"]*" name="description"/>', f'<meta content="{DESC}" name="description"/>', head, count=1)
head = re.sub(r'<meta content="[^"]*" property="og:title"/>', '<meta content="Jadwalkan meeting dengan Altora" property="og:title"/>', head, count=1)
head = re.sub(r'<meta content="[^"]*" property="og:description"/>', f'<meta content="{OG_DESC}" property="og:description"/>', head, count=1)
head = head.replace('content="https://altora.id/contact" property="og:url"', f'content="{URL}" property="og:url"')
head = head.replace('href="https://altora.id/contact" rel="canonical"', f'href="{URL}" rel="canonical"')
head = re.sub(r'<link href="/assets/css/ticket-form\.css[^"]*" rel="stylesheet"/>', '<link href="/assets/css/ticket-form.css?v=20260926-v4" rel="stylesheet"/><link href="/assets/css/meeting.css?v=4" rel="stylesheet"/>', head, count=1)
# schema: organisasi tetap (dari contact), halaman ganti jadi WebPage + Breadcrumb Jadwal meeting
m = re.search(r'(<script type="application/ld\+json" data-schema="apply_schema">)(.*?)(</script>)', head, flags=re.S)
data = json.loads(m.group(2))
graph = [n for n in data['@graph'] if n.get('@type') not in ('ContactPage', 'BreadcrumbList')]
graph += [
    {'@type': 'WebPage', '@id': URL + '#halaman', 'url': URL, 'name': 'Jadwalkan meeting dengan Altora Indonesia',
     'description': DESC, 'inLanguage': 'id-ID', 'about': {'@id': 'https://altora.id/#organization'},
     'publisher': {'@id': 'https://altora.id/#organization'},
     'potentialAction': {'@type': 'ScheduleAction', 'target': URL, 'name': 'Jadwalkan meeting'}},
    {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Beranda', 'item': 'https://altora.id/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'Konsultasi', 'item': 'https://altora.id/contact'},
        {'@type': 'ListItem', 'position': 3, 'name': 'Jadwal meeting', 'item': URL}]},
]
data['@graph'] = graph
head = head[:m.start(2)] + json.dumps(data, ensure_ascii=False) + head[m.end(2):]

WA_SVG = '<svg aria-hidden="true" viewbox="0 0 24 24"><path d="M12 3a9 9 0 0 0-7.8 13.5L3 21l4.6-1.2A9 9 0 1 0 12 3Z"></path></svg>'
main = f'''<main class="ct-page mt-page">
<section class="ct-hero">
<div class="ct-wrap">
<p class="eyebrow eyebrow-purple">Jadwal meeting</p>
<h1>Jadwalkan meeting dengan tim Altora</h1>
<p class="ct-lead">Pilih hari dan jam yang cocok. Meeting berlangsung 60 menit, online dari mana saja, atau tatap muka bila Anda berada di Balikpapan atau Samarinda. Untuk Jabodetabek, tatap muka di lokasi Anda kami atur lewat <a href="https://wa.me/6285190911170?text=Halo%20Altora%2C%20saya%20ingin%20mengatur%20jadwal%20meeting." rel="noopener" target="_blank">WhatsApp</a>.</p>
<ul class="mt-facts">
<li><b>Senin–Jumat</b><span>09.00–22.00 WITA</span></li>
<li><b>60 menit</b><span>per sesi</span></li>
<li><b>Online</b><span>dari seluruh Indonesia</span></li>
<li><b>Tatap muka</b><span>Balikpapan &amp; Samarinda</span></li>
</ul>
</div>
</section>
<section class="ct-body">
<div class="ct-wrap ct-grid">
<div class="ct-form-card mt-card" id="jadwal">
<div class="ct-form-head">
<h2>Pilih jadwal</h2>
<p>Semua jam dalam WITA (UTC+8). Akhir pekan dan tanggal merah, termasuk cuti bersama, tidak tersedia.</p>
</div>
<div class="mt-app" data-meet>
<div class="mt-step">
<h3 class="mt-step-h"><span>1</span>Tanggal</h3>
<div class="mt-days-nav"><button aria-label="Tanggal sebelumnya" class="mt-nav" data-prev type="button">‹</button><div aria-label="Pilih tanggal" class="mt-days" data-days role="listbox"><p class="mt-loading">Memuat jadwal…</p></div><button aria-label="Tanggal berikutnya" class="mt-nav" data-next type="button">›</button></div>
</div>
<div class="mt-step">
<h3 class="mt-step-h"><span>2</span>Jam <small data-day-label></small></h3>
<div aria-label="Pilih jam" class="mt-times" data-times role="listbox"><p class="mt-empty">Pilih tanggal dulu.</p></div>
</div>
<form class="inquiry-form ct-form mt-form" data-meet-form hidden novalidate>
<h3 class="mt-step-h"><span>3</span>Data Anda</h3>
<p class="mt-picked" data-picked></p>
<fieldset class="mt-mode"><legend>Jenis meeting *</legend>
<label class="mt-radio"><input checked name="mode" type="radio" value="online"/><span><b>Online</b><i>Link meeting dikirim saat jadwal disetujui</i></span></label>
<label class="mt-radio"><input name="mode" type="radio" value="offline"/><span><b>Tatap muka</b><i>Khusus Balikpapan dan Samarinda</i></span></label>
</fieldset>
<div class="form-row" data-offline hidden><label>Kota *<select name="city"><option value="">Pilih kota</option><option>Balikpapan</option><option>Samarinda</option></select><span class="field-error" data-err="city"></span></label><label>Tempat / alamat *<input maxlength="300" name="address" placeholder="Kantor Anda, atau kantor Altora"/><span class="field-error" data-err="address"></span></label></div>
<div class="form-row"><label>Nama *<input autocomplete="name" maxlength="100" name="name" placeholder="Nama Anda" required/><span class="field-error" data-err="name"></span></label><label>Organisasi / usaha<input autocomplete="organization" maxlength="120" name="company" placeholder="Opsional"/></label></div>
<div class="form-row"><label>Nomor WhatsApp *<input autocomplete="tel" inputmode="tel" maxlength="32" name="whatsapp" placeholder="Contoh: 0812…" required/><span class="field-error" data-err="whatsapp"></span></label><label>Email<input autocomplete="email" maxlength="254" name="email" placeholder="Opsional" type="email"/><span class="field-error" data-err="email"></span></label></div>
<label>Topik *<select name="topic" required><option value="">Pilih topik</option><option value="software">Software / aplikasi</option><option value="website">Website &amp; SEO</option><option value="hardware">CCTV, jaringan &amp; perangkat</option><option value="pengadaan">Pengadaan perangkat</option><option value="support">IT support</option><option value="lainnya">Lainnya</option></select><span class="field-error" data-err="topic"></span></label>
<label>Yang ingin dibahas<textarea maxlength="1500" name="notes" placeholder="Opsional. Ceritakan singkat supaya tim kami bisa bersiap." rows="4"></textarea></label>
<label aria-hidden="true" class="mt-hp">Website<input autocomplete="off" name="website" tabindex="-1"/></label>
<div aria-live="polite" class="form-result" data-meet-result></div>
<div class="ct-submit"><button class="btn btn-purple" type="submit">Ajukan jadwal</button><p class="inquiry-note">Jadwal belum pasti sampai disetujui admin. Kami konfirmasi lewat WhatsApp.</p></div>
</form>
<div class="mt-done" data-meet-done hidden>
<p class="eyebrow eyebrow-purple">Permintaan terkirim</p>
<h3>Menunggu persetujuan admin</h3>
<p data-done-text></p>
<p class="mt-code">Kode booking <b data-done-code></b></p>
<div class="mt-done-actions"><a class="btn btn-green" data-done-wa href="#" rel="noopener" target="_blank">Kabari kami di WhatsApp</a><button class="btn btn-ghost" data-again type="button">Pilih jadwal lain</button></div>
</div>
</div>
</div>
<aside class="ct-side">
<div class="ct-card">
<h3>Setelah Anda mengajukan</h3>
<ol class="ct-steps">
<li><b>Jam langsung ditahan</b><span>Jam yang Anda pilih tidak bisa dipesan orang lain selama menunggu.</span></li>
<li><b>Admin memeriksa jadwal</b><span>Biasanya di hari kerja yang sama.</span></li>
<li><b>Konfirmasi lewat WhatsApp</b><span>Meeting online mendapat link; tatap muka kami pastikan tempatnya.</span></li>
</ol>
</div>
<div class="ct-card ct-card-wa">
<p class="ct-kicker">Jam tidak ada yang cocok?</p>
<h3>Atur lewat WhatsApp</h3>
<p>Ceritakan waktu yang Anda inginkan, kami carikan jadwalnya.</p>
<a class="ct-wa-btn" href="https://wa.me/6285190911170?text=Halo%20Altora%2C%20saya%20ingin%20mengatur%20jadwal%20meeting." rel="noopener" target="_blank">Chat WhatsApp</a>
</div>
<div class="ct-card">
<h3>Lebih suka menulis?</h3>
<p>Kirim kebutuhan Anda lewat <a href="/contact#form">formulir konsultasi</a>, tim kami yang menghubungi.</p>
</div>
</aside>
</div>
</section>
</main>'''

footer = footer.replace('<script defer="" src="/assets/js/ticket-form.js?v=20261010-inline"></script>', '<script defer src="/assets/js/meeting.js?v=1"></script>')
if 'meeting.js' not in footer:
    footer = footer.replace('</body>', '<script defer src="/assets/js/meeting.js?v=1"></script></body>', 1)
(root / 'jadwal-meeting.html').write_text(head + main + footer, encoding='utf-8')

# sitemap
sm = root / 'sitemap.xml'
s = sm.read_text(encoding='utf-8')
if '/jadwal-meeting<' not in s:
    s = s.replace('</urlset>', f'  <url><loc>{URL}</loc><lastmod>2026-12-08</lastmod><priority>0.8</priority></url>\n</urlset>', 1)
    sm.write_text(s, encoding='utf-8')
print('jadwal-meeting.html ditulis')
