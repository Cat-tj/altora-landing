"""Section "Makna Altora": satu sumber HTML, dipakai HANYA oleh /about (build_about.py).
- makna_html(): fragmen section, diimpor build_about.py (tepat sesudah .ab-hero).
- dijalankan sendiri: membersihkan sisa section/CSS Makna dari index.html (beranda tidak memuatnya lagi). Idempoten.
CSS: assets/css/makna.css (token dari unify.css)."""
import re, pathlib

MK_V = '5'
root = pathlib.Path(__file__).resolve().parent.parent
CSS_LINK = f'<link href="/assets/css/makna.css?v={MK_V}" rel="stylesheet"/>'

ROOTS = [
    ('Latin', 'Altus', 'Tinggi, luhur, agung, mendalam'),
    ('Latin', 'Altiora', 'Hal-hal yang lebih tinggi'),
    ('Latin', 'Altor', 'Pemelihara, pendukung, pemberi kehidupan'),
    ('Portugis', 'Altora', 'Sosok yang memelihara atau menopang'),
]
LETTERS = [
    ('A', 'Advancement', 'Kemajuan berkelanjutan'),
    ('L', 'Leadership', 'Kepemimpinan dalam inovasi'),
    ('T', 'Technology', 'Teknologi sebagai fondasi'),
    ('O', 'Opportunity', 'Menciptakan peluang baru'),
    ('R', 'Resilience', 'Ketahanan dan keandalan'),
    ('A', 'Aspiration', 'Ambisi melampaui batas'),
]


def makna_html():
    roots = ''.join(f'<li class="mk-root"><span class="mk-lang">{l}</span><b lang="la">{w}</b><span>{m}</span></li>' for l, w, m in ROOTS)
    tiles = ''.join(f'<li class="mk-tile"><span aria-hidden="true" class="mk-letter">{c}</span><b lang="en">{w}</b><span>{m}</span></li>' for c, w, m in LETTERS)
    return f'''<section aria-labelledby="maknaTitle" class="mk" id="makna"><div class="mk-wrap">
<header class="mk-head"><p class="eyebrow eyebrow-purple">Makna Altora</p><h2 id="maknaTitle" lang="en">The Pursuit of Greater Heights.</h2>
<p class="mk-sub">Terinspirasi dari <span lang="la">Altus</span> &mdash; mengejar ketinggian yang lebih besar.</p>
<p class="mk-intro">ALTORA adalah nama filosofis, bukan sekadar akronim. Sebuah filosofi untuk terus melampaui batas, membangun teknologi yang bermakna, dan menciptakan masa depan yang lebih maju bagi manusia.</p></header>
<div class="mk-block"><h3>Akar kata</h3>
<ul class="mk-roots">{roots}</ul>
<p class="mk-note">Makna di atas memiliki dasar linguistik, meskipun ALTORA sendiri tidak secara langsung berarti seluruh hal tersebut dalam bahasa Latin.</p></div>
<div class="mk-block"><h3>Filosofi</h3>
<figure class="mk-quote"><blockquote><p class="mk-big" lang="en">Elevating Civilization Through Technology.</p><p class="mk-bigsub">Mengangkat peradaban melalui teknologi.</p>
<p class="mk-text">Bukan sekadar menciptakan teknologi, tetapi membangun fondasi yang memungkinkan manusia, bisnis, dan peradaban berkembang ke tingkat yang lebih tinggi. Filosofi ini selaras dengan Tower Altora: fondasi kokoh, pertumbuhan vertikal, ambisi, visi jangka panjang, dan pencapaian tanpa batas.</p></blockquote></figure></div>
<div class="mk-block"><h3>Nilai di balik setiap huruf</h3>
<ol aria-label="A, L, T, O, R, A" class="mk-tiles">{tiles}</ol></div>
</div></section>'''


def install(path):
    s = path.read_text(encoding='utf-8')
    t = re.sub(r'\n?<!-- makna:start -->.*?<!-- makna:end -->', '', s, flags=re.S)
    t = re.sub(r'<link href="/assets/css/makna\.css[^"]*" rel="stylesheet"/>', '', t)
    if t != s:
        path.write_text(t, encoding='utf-8')


if __name__ == '__main__':
    install(root / 'index.html')
    print('index.html: section Makna Altora dibersihkan (hanya tampil di /about)')
