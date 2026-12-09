"""Halaman /liputan (Liputan Media): liputan media yang menyebut Altora dan pendirinya.
Data liputan ada di site_data.PRESS (juga dipakai simpul Person.subjectOf). Jalankan lewat scripts/build_all.sh."""
import html, pathlib, sys
from urllib.parse import quote
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_area import shell, SITE, WA
from site_data import ORG_ID, PERSON_ID, PERSON_NAME, PRESS, PRESS_DATE, PRESS_BLOG, org_full, person_node

root = pathlib.Path(__file__).resolve().parent.parent
e = lambda t: html.escape(str(t), quote=True)
URL = SITE + '/liputan'
TITLE = 'Liputan Media tentang Altora Indonesia | Diliput di IDE.IND Samarinda'
DESC = ('Liputan media tentang Altora Indonesia dan pendirinya, Richard Chandra Tjiang, '
        'pembicara talkshow "Agentic Employee" di IDE.IND Samarinda.')


def build():
    cards = ''.join(
        f'<li><article class="lp-card"><p class="lp-outlet">{e(p["outlet"])}</p><h3>{e(p["title"])}</h3>'
        f'<time datetime="{PRESS_DATE}">30 November 2026</time>'
        f'<a class="lp-read" href="{e(p["url"])}" rel="noopener" target="_blank">Baca di {e(p["outlet"])} →</a></article></li>' for p in PRESS)
    msg = 'Halo Altora, saya ingin berdiskusi tentang penggunaan agen AI yang aman di perusahaan.'
    body = f'''<main class="ct-page lp-page">
<section class="svd-hero"><div class="ct-wrap">
<p class="eyebrow eyebrow-purple">Liputan media</p>
<h1>Diliput di media</h1>
<p class="ct-lead">Kumpulan liputan media yang menyebut Altora Indonesia dan pendirinya, {e(PERSON_NAME)}. Setiap judul tertaut ke artikel asli di situs medianya.</p>
</div></section>
<section class="lp-sec" id="ide-ind-samarinda"><div class="ct-wrap">
<p class="eyebrow eyebrow-purple">Acara</p>
<h2>IDE.IND Samarinda: talkshow &ldquo;Agentic Employee&rdquo;</h2>
<div class="lp-event">
<p>Kemenekraf/Bekraf menggelar IDE.IND Samarinda (program Creative by Indonesia) di BIG Mall Samarinda pada Sabtu, 28 November 2026, pukul 10.30&ndash;11.30 WITA. Talkshow bertema &ldquo;Agentic Employee&rdquo; membahas cara memakai agen AI di tempat kerja dengan aman: izin akses terbatas, data seminimal mungkin, persetujuan manusia untuk tindakan penting, dan pencatatan setiap aksi agen.</p>
<p>Salah satu pembicaranya {e(PERSON_NAME)}, yang disebut media sebagai founder Altora.id serta co-founder dan COO PT Sentra Visi Technology, bersama Zainul Fanani (Founder Radian Group) dan moderator Dony Harso. Zainul memperagakan penyusunan draf penawaran bisnis memakai RadianOS dan Hub.</p>
</div>
<ul class="lp-facts"><li>28 November 2026</li><li>10.30&ndash;11.30 WITA</li><li>BIG Mall Samarinda</li></ul>
<p class="lp-blog"><a class="pd-link" href="/blog/ide-ind-samarinda-agentic-employee">Baca ringkasan dan catatan kami di blog →</a></p>
</div></section>
<section class="lp-sec" id="artikel"><div class="ct-wrap">
<div class="pd-block-head"><h2>Artikel yang meliput</h2></div>
<ul class="lp-grid">{cards}</ul>
</div></section>
<section class="pd-cta"><div class="ct-wrap pd-cta-inner"><div><h2>Ingin membahas agen AI yang aman di tempat kerja?</h2><p>Ceritakan kebutuhan Anda, diskusi awal gratis.</p></div><a class="btn btn-purple" href="{WA}{quote(msg)}" rel="noopener" target="_blank">Konsultasi gratis</a></div></section>
</main>'''
    items = [{'@type': 'ListItem', 'position': i + 1, 'item': {
        '@type': 'NewsArticle', 'headline': p['title'], 'url': p['url'], 'mainEntityOfPage': p['url'], 'datePublished': PRESS_DATE,
        'inLanguage': 'id-ID', 'publisher': {'@type': 'Organization', 'name': p['outlet']},
        'about': [{'@id': PERSON_ID}, {'@id': ORG_ID}], 'mentions': [{'@id': PERSON_ID}, {'@id': ORG_ID}]}} for i, p in enumerate(PRESS)]
    ld = {'@context': 'https://schema.org', '@graph': [org_full(), person_node(),
          {'@type': 'CollectionPage', '@id': URL + '#halaman', 'url': URL, 'name': 'Liputan media tentang Altora Indonesia', 'description': DESC,
           'inLanguage': 'id-ID', 'isPartOf': {'@id': SITE + '/#website'}, 'about': [{'@id': ORG_ID}, {'@id': PERSON_ID}],
           'publisher': {'@id': ORG_ID}, 'mainEntity': {'@id': URL + '#daftar'}},
          {'@type': 'ItemList', '@id': URL + '#daftar', 'name': 'Liputan media IDE.IND Samarinda', 'numberOfItems': len(items), 'itemListElement': items},
          {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Beranda', 'item': SITE + '/'},
                                                          {'@type': 'ListItem', 'position': 2, 'name': 'Liputan media', 'item': URL}]}]}
    return shell(TITLE, DESC, '/liputan', SITE + '/assets/img/altora-logo-600.png', ld, body,
                 extra_head='<link rel="stylesheet" href="/assets/css/liputan.css?v=1"/>')


if __name__ == '__main__':
    (root / 'liputan.html').write_text(build(), encoding='utf-8')
    sm = root / 'sitemap.xml'; s = sm.read_text(encoding='utf-8')
    if '/liputan<' not in s:
        s = s.replace('</urlset>', f'  <url><loc>{URL}</loc><lastmod>2026-12-09</lastmod><priority>0.6</priority></url>\n</urlset>', 1)
        sm.write_text(s, encoding='utf-8')
    print('liputan.html ditulis')
