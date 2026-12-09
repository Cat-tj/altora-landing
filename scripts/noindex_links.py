"""Hitung tautan internal yang menunjuk ke halaman noindex (harus 0 agar crawl budget tidak terbuang).
Jalankan: python3 scripts/noindex_links.py [-v]"""
import pathlib, re, sys, collections
root = pathlib.Path(__file__).resolve().parent.parent
SKIP = ('design/', 'partials/', 'leads/', 'outreach/', 'ops/', 'dist/', 'node_modules/', 'content/', 'admin/', 'scripts/')
pages = {p.relative_to(root).as_posix(): p for p in root.rglob('*.html') if not p.relative_to(root).as_posix().startswith(SKIP)}
NOI = re.compile(r'<meta[^>]*name="robots"[^>]*content="[^"]*noindex|<meta[^>]*content="[^"]*noindex[^"]*"[^>]*name="robots"')
def path_of(rel):
    return '/' if rel == 'index.html' else '/' + rel[:-5]
noindex = {path_of(r) for r, p in pages.items() if NOI.search(p.read_text(encoding='utf-8'))}
HREF = re.compile(r'<a\b[^>]*\bhref="([^"#?]*)')
total = 0; per_src = collections.Counter(); per_dst = collections.Counter()
for rel, p in pages.items():
    if path_of(rel) in noindex: continue  # hanya hitung tautan dari halaman yang diindeks
    for h in HREF.findall(p.read_text(encoding='utf-8')):
        h = h.replace('https://altora.id', '')
        if h.endswith('.html'): h = h[:-5]
        if h in noindex:
            total += 1; per_src[rel] += 1; per_dst[h] += 1
print('halaman noindex:', len(noindex), '| tautan dari halaman terindeks ke noindex:', total, '| halaman sumber:', len(per_src))
if '-v' in sys.argv:
    for s, n in per_src.most_common(25): print('  sumber', s, n)
