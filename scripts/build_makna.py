"""Section "Makna Altora" (Alto | Ra): satu sumber HTML untuk beranda dan /about.
- makna_html(): fragmen section, diimpor build_about.py.
- dijalankan sendiri: menyisipkan fragmen ke index.html tepat sesudah pita "Saya mencari" (<!-- bk-picks:end -->),
  jadi harus jalan SESUDAH build_beranda_hero.py dan SEBELUM build_gedung.py (yang menyalin index -> beranda). Idempoten.
CSS: assets/css/makna.css (token dari unify.css)."""
import re, pathlib

MK_V = '3'
root = pathlib.Path(__file__).resolve().parent.parent
CSS_LINK = f'<link href="/assets/css/makna.css?v={MK_V}" rel="stylesheet"/>'
G_ALTO = ('<svg aria-hidden="true" fill="none" height="28" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" '
          'stroke-width="1.6" viewBox="0 0 28 28" width="28"><path d="M3 24h5v-6h5v-6h5V6h5"/><path d="m19 3 3 3-3 3" transform="translate(0 0)"/></svg>')
G_RA = ('<svg aria-hidden="true" fill="none" height="28" stroke="currentColor" stroke-linecap="round" stroke-width="1.6" '
        'viewBox="0 0 28 28" width="28"><circle cx="14" cy="14" r="4.5"/><path d="M14 3v3M14 22v3M3 14h3M22 14h3M6.2 6.2l2.1 2.1M19.7 19.7l2.1 2.1M6.2 21.8l2.1-2.1M19.7 8.3l2.1-2.1"/></svg>')


def makna_html():
    return f'''<section aria-labelledby="maknaTitle" class="mk" id="makna"><div class="mk-wrap">
<header class="mk-head"><p class="eyebrow eyebrow-purple">Makna Altora</p><h2 id="maknaTitle">Dua kata, satu janji.</h2></header>
<div aria-label="Altora" class="mk-word" role="img"><div aria-hidden="true" class="mk-part mk-alto"><span class="mk-w">Alto</span><span class="mk-l">tinggi</span></div><div aria-hidden="true" class="mk-part mk-ra"><span class="mk-w">Ra</span><span class="mk-l">cahaya</span></div></div>
<div class="mk-cards">
<article class="mk-card"><span class="mk-ico">{G_ALTO}</span><h3>Alto <span>tinggi</span></h3><p class="mk-etym">Dari bahasa Latin <i>altus</i>: menjulang, naik.</p><p class="mk-mean">Kami membangun sistem bisnis Anda naik, lantai demi lantai, sampai berdiri kokoh.</p></article>
<article class="mk-card"><span class="mk-ico">{G_RA}</span><h3>Ra <span>cahaya</span></h3><p class="mk-etym">Nama matahari dalam kisah Mesir kuno.</p><p class="mk-mean">Setiap sistem harus terang: mudah dipakai, datanya jelas, dan tidak ada yang tersembunyi.</p></article>
</div>
<figure class="mk-quote"><blockquote><p>Yang tinggi tanpa cahaya hanyalah bayang-bayang.<br/>Cahaya tanpa ketinggian tak menjangkau jauh.<br/><b>Altora: naik setinggi mungkin, dan tetap menerangi.</b></p></blockquote><figcaption>&mdash; Altora Indonesia</figcaption></figure>
</div></section>'''


def install(path, anchor_after):
    s = path.read_text(encoding='utf-8')
    s = re.sub(r'<!-- makna:start -->.*?<!-- makna:end -->\n?', '', s, flags=re.S)
    s = re.sub(r'<link href="/assets/css/makna\.css[^"]*" rel="stylesheet"/>', '', s)
    assert anchor_after in s, 'anchor tidak ditemukan'
    s = s.replace(anchor_after, anchor_after + '\n<!-- makna:start -->' + makna_html() + '<!-- makna:end -->', 1)
    s = s.replace('</head>', CSS_LINK + '</head>', 1)
    path.write_text(s, encoding='utf-8')


if __name__ == '__main__':
    install(root / 'index.html', '<!-- bk-picks:end -->')
    print('index.html: section Makna Altora terpasang (beranda.html menyusul lewat build_gedung.py)')
