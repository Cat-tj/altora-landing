"""Pembuka beranda 'gedung Altora' (Three.js), dipasang di beranda (index.html) dan /preview-gedung (noindex).
Beranda tetap utuh di HTML (SEO); adegan 3D hanya lapisan pembuka di depannya:
gedung -> scroll pertama: menu lantai -> scroll kedua: atap terbuka, kamera masuk ke ruang meeting, layar proyektor
menampilkan hero beranda dan memenuhi layar -> kanvas disembunyikan, beranda asli berlanjut. Klik lantai -> halamannya.
Tanpa WebGL / prefers-reduced-motion / ?3d=0: adegan tidak tampil sama sekali, beranda biasa.
Pemuatan (poster dulu, tanpa menahan scroll): skrip boot di <head> memilih mode dan memuat poster WebP (gambar adegan asli,
assets/img/gedung/poster-{m,d}[-n].webp; HP/desktop, siang/malam) sebagai LCP; bundel 3D (assets/js/gedung3d.min.js) baru
diunduh pada interaksi pertama pengunjung (gerak/klik/ketuk, roda mouse, scroll, atau tombol keyboard); sebelum itu hanya poster.
Poster memudar saat frame 3D pertama tampil. Pengunjung yang sudah scroll tidak pernah ditarik balik: 3D menyusul saat ia kembali
ke puncak. Mode (kelas di <html>):
  gd-poster + gd-loading : poster, lalu 3D setelah interaksi pertama (desktop/tablet yang tidak lite, HP yang mampu)
  gd-poster + gd-tap3d   : HP lemah: poster + tombol "Lihat gedung 3D" yang baru memuat 3D saat diketuk
  gd-lite                : beranda biasa (desktop lemah, tanpa WebGL)
Animasi: assets/js/gedung3d.js (sumber) -> assets/js/gedung3d.min.js (bundel, `sh scripts/build_gedung_bundle.sh`);
gaya adegan: assets/css/gedung-scenes.css. Poster dibuat ulang dari adegan asli: lihat scripts/build_gedung_bundle.sh (catatan).
Idempoten: pembuka lama dilepas dulu sebelum dipasang ulang, jadi aman dijalankan berkali-kali.
Jalankan lewat scripts/build_all.sh (setelah build_produk/build_trust yang mengubah index.html)."""
import pathlib, re

JS_V, CSS_V, BACK_V, POSTER_V = 303, 24, 9, 1
root = pathlib.Path(__file__).resolve().parent.parent
idx = root / 'index.html'
s = idx.read_text(encoding='utf-8')

# poster: <img> tanpa src; skrip kecil tepat di belakangnya mengisi src pilihan skrip boot (HP/desktop, siang/malam) -> elemen LCP
POSTER = ('<img alt="" aria-hidden="true" class="gd-poster-img" decoding="async" fetchpriority="high"/>'
          '<script>(function(){var u=window.__gdPoster;if(!u)return;var i=document.currentScript.previousElementSibling,r=i.closest(".gd2");'
          'i.src=u;r.classList.add("gd-pv");if(/-n\\.webp/.test(u))r.classList.add("gd-night");'
          'var z=function(){if(r.classList.contains("gd-live"))return;var Z=parseFloat(getComputedStyle(document.body).zoom)||1;'
          'r.style.setProperty("--vhp",innerHeight/Z+"px");r.style.setProperty("--gd-top",(r.getBoundingClientRect().top+scrollY)/Z+"px")};'
          'z();addEventListener("resize",z)})()</script>')
INTRO = ('<div class="gd-scene" data-to="9">' + POSTER + '<div class="gd-scene-in"><div class="gd-hero">'
         '<p class="eyebrow eyebrow-purple">Altora Indonesia · Balikpapan &amp; Samarinda</p>'
         '<p class="gd-title">Kami membangun sistem Anda, <span>lantai demi lantai.</span></p>'
         # satu petunjuk samar di bawah judul: pointer halus = "Scroll ke bawah", layar sentuh = "Swipe ke atas" (CSS memilih).
         # Tombol "Lihat gedung 3D" hanya tampil di HP lemah (html.gd-tap3d). Tanpa <div> di dalam agar strip() tetap cocok
         '<p class="gd-cue"><span class="gd-cue-p">Scroll ke bawah <i aria-hidden="true">↓</i></span><span class="gd-cue-t">Swipe ke atas <i aria-hidden="true">↑</i></span></p>'
         '<p class="gd-acts"><button class="gd-act gd-act-3d" type="button"><i class="gd-pulse" aria-hidden="true"></i><span>Lihat gedung 3D</span></button></p></div></div></div>')
CSS = f'<link rel="stylesheet" href="/assets/css/gedung-scenes.css?v={CSS_V}"/>'
# LITE: hanya dibaca apply_motion.py (gerbang gerak halus halaman, perilakunya tidak diubah). Gerbang 3D sendiri ada di BOOT di bawah.
# Bila 3D tersendat di 2 kunjungan berbeda (7 hari), gedung3d.js menyimpan kunci 'gd-lite2' selama 24 jam (HP: lalu poster + tombol).
# Koneksi '3g' TIDAK mematikan 3D (penilaian Chrome naik-turun). Kunci lama 'gd-lite' (permanen/1 kunjungan) selalu dihapus.
LITE = ('var q=location.search,n=navigator,c=n.connection||{},m=n.deviceMemory,p=n.hardwareConcurrency||0,f=/[?&]3d=1/.test(q),lite=/[?&]3d=0/.test(q);'
        'try{localStorage.removeItem("gd-lite");var L=+localStorage.getItem("gd-lite2")||0;if(L>1&&Date.now()-L<864e5)lite=true;else if(L)localStorage.removeItem("gd-lite2")}catch(e){}'
        'if(c.saveData||/2g/.test(c.effectiveType||""))lite=true;if((m&&m<4)||(p&&p<4))lite=true;'
        'if(matchMedia("(pointer:coarse)").matches&&Math.min(screen.width,screen.height)<768&&(!m||m<8||p<8))lite=true;')
# Boot (di <head>, sebelum apa pun dirender): memilih mode, lalu memasang kelas di <html> dan preload poster.
# BASE = LITE tanpa aturan HP (LITE di atas tetap dipakai apply_motion.py untuk gerak halus halaman, jangan diubah di sini).
# HP (layar sentuh < 768px) dulu selalu dapat beranda biasa. Sekarang: HP yang mampu (WebGL2, GPU tidak lemah, RAM >= 4 GB bila
# terbaca; iPhone tidak melaporkan RAM -> dianggap mampu, dijaga pengukur fps 'gd-lite2') memuat 3D tingkat HP setelah poster;
# HP lemah (RAM/CPU kecil, hemat data, 2G, GPU lemah, tanpa WebGL2, atau pernah tersendat = gd-lite2) mendapat poster + tombol.
BASE = ('var q=location.search,n=navigator,c=n.connection||{},m=n.deviceMemory,p=n.hardwareConcurrency||0,f=/[?&]3d=1/.test(q),lite=false;'
        'try{localStorage.removeItem("gd-lite");var L=+localStorage.getItem("gd-lite2")||0;if(L>1&&Date.now()-L<864e5)lite=true;else if(L)localStorage.removeItem("gd-lite2")}catch(e){}'
        'if(c.saveData||/2g/.test(c.effectiveType||""))lite=true;if((m&&m<4)||(p&&p<4))lite=true;')
GPU = ('var di=x.getExtension("WEBGL_debug_renderer_info"),gr=di?String(x.getParameter(di.UNMASKED_RENDERER_WEBGL)):"";'
       r'if(x.getParameter(x.MAX_TEXTURE_SIZE)<4096||/SwiftShader|llvmpipe|Mali-(4|T)|Adreno \(TM\) [345]\d\d|PowerVR/i.test(gr))lite=true;')
BOOT = ('<script id="gd-boot">(function(){try{var d=document.documentElement;if(matchMedia("(prefers-reduced-motion: reduce)").matches)return;' + BASE +
        'if(/[?&]3d=0/.test(q)){d.classList.add("gd-lite");return}'
        'var ph=matchMedia("(pointer:coarse)").matches&&Math.min(screen.width,screen.height)<768,'
        'g=document.createElement("canvas"),x=g.getContext("webgl2"),w2=!!x;if(!x)x=g.getContext("webgl");if(!x){d.classList.add("gd-lite");return}' + GPU +
        'var l=x.getExtension("WEBGL_lose_context");if(l)l.loseContext();'
        'var ios=/iP(hone|ad|od)/.test(n.userAgent)||(n.platform==="MacIntel"&&n.maxTouchPoints>1),'
        'ok=f||(!lite&&(!ph||(w2&&(m||ios||p>=6))));'
        'if(!ok&&!ph){d.classList.add("gd-lite");return}'  # desktop/tablet lemah: beranda biasa seperti dulu
        'var h=new Date().getHours(),u="/assets/img/gedung/poster-"+(innerWidth<900?"m":"d")+(h<5||h>=19?"-n":"")+".webp?v=' + str(POSTER_V) + '";'
        'd.classList.add("gd-poster",ok?"gd-loading":"gd-tap3d");window.__gdPoster=u;'
        'var k=document.createElement("link");k.rel="preload";k.as="image";k.href=u;k.setAttribute("fetchpriority","high");document.head.appendChild(k)'
        '}catch(e){}})()</script>')
# Muat bundel 3D pada interaksi pertama (pointermove/pointerdown/wheel/keydown/touchstart, atau scroll halaman), bukan otomatis setelah onload:
# pemuatan awal (LCP/TBT) hanya poster, dan pengunjung yang tidak berinteraksi tidak mengunduh Three.js. Kembali dari halaman
# lantai (gdBack): langsung. HP lemah: hanya saat tombol "Lihat gedung 3D" diketuk.
JS = ('<script id="gd-load">(function(){var d=document.documentElement;if(!d.classList.contains("gd-poster"))return;'
      'var go=function(){if(go.d)return;go.d=1;d.classList.add("gd-loading");var s=document.createElement("script");s.type="module";'
      f's.src="/assets/js/gedung3d.min.js?v={JS_V}";s.onerror=function(){{d.classList.remove("gd-loading");d.classList.add("gd-off")}};document.body.appendChild(s)}};'
      'document.querySelectorAll(".gd-act-3d").forEach(function(b){b.addEventListener("click",function(){'
      'b.querySelector("span").textContent="Memuat gedung 3D…";b.disabled=true;go()})});'
      'if(d.classList.contains("gd-tap3d"))return;'
      'var back=0;try{back=sessionStorage.getItem("gdBack")}catch(e){}if(back)return go();'
      'var E=["pointermove","pointerdown","wheel","scroll","keydown","touchstart"],o={passive:true,capture:true},'
      'first=function(e){if(e.type==="scroll"&&e.target!==document)return;'   # scroll elemen lain (mis. carousel yang bergerak sendiri) bukan interaksi
      'E.forEach(function(t){removeEventListener(t,first,o)});go()};'
      'E.forEach(function(t){addEventListener(t,first,o)})})()</script>')


def strip(s):
    s = re.sub(r'<div class="gd-scene"[^>]*>(?:<img[^>]*class="gd-poster-img"[^>]*/?>(?:<script>.*?</script>)?)?<div class="gd-scene-in">.*?</div></div></div>', '', s, count=1, flags=re.S)
    s = s.replace('<main class="gd2" id="top">', '<main id="top">')
    s = s.replace('<section class="hero" data-gd-cover="">', '<section class="hero">')
    s = re.sub(r'<link rel="stylesheet" href="/assets/css/gedung-scenes\.css[^"]*"/>', '', s)
    s = re.sub(r'<script id="gd-boot">.*?</script>', '', s, flags=re.S)
    s = re.sub(r'<script type="importmap">.*?</script>', '', s, flags=re.S)
    s = re.sub(r'<script type="module" src="/assets/js/gedung3d\.js[^"]*"></script>', '', s)
    s = re.sub(r'<script id="gd-load">.*?</script>', '', s, flags=re.S)
    return s


def inject(s):
    assert '<main id="top">' in s and '<section class="hero">' in s
    s = s.replace('</head>', CSS + BOOT + '</head>', 1)
    s = s.replace('<main id="top">', '<main class="gd2" id="top">' + INTRO, 1)
    s = s.replace('<section class="hero">', '<section class="hero" data-gd-cover="">', 1)
    return s.replace('</body>', JS + '</body>', 1)


plain = strip(s)
home = inject(plain)
# /beranda: isi beranda yang sama tanpa gedung 3D, untuk tautan langsung dan perangkat ringan (canonical tetap ke /)
(root / 'beranda.html').write_text(plain, encoding='utf-8')
idx.write_text(home, encoding='utf-8')

# preview: sama dengan beranda, tapi noindex tanpa canonical/JSON-LD
p = re.sub(r'<title>.*?</title>', '<title>Preview: Gedung Altora</title>', home, count=1, flags=re.S)
p = re.sub(r'<link[^>]*rel="canonical"[^>]*/>', '', p, count=1)
p = re.sub(r'<script type="application/ld\+json">.*?</script>', '', p, flags=re.S)
p = re.sub(r'<meta[^>]*name="robots"[^>]*/>', '', p)
p = p.replace('</head>', '<meta content="noindex,nofollow" name="robots"/></head>', 1)
(root / 'preview-gedung.html').write_text(p, encoding='utf-8')
print('index.html + preview-gedung.html: pembuka gedung terpasang')

# halaman lantai: scroll ke atas di puncak halaman -> kembali ke menu lantai di beranda
BACK = f'<script defer src="/assets/js/gedung-back.js?v={BACK_V}"></script>'
for name in ['services', 'pengadaan', 'aplikasi', 'portofolio', 'blog', 'about', 'careers', 'support', 'beranda']:
    f = root / f'{name}.html'
    t = re.sub(r'<script defer(?:="")? src="/assets/js/gedung-back\.js[^"]*"></script>', '', f.read_text(encoding='utf-8'))
    f.write_text(t.replace('</body>', BACK + '</body>', 1), encoding='utf-8')
print('9 halaman lantai: gedung-back.js terpasang')
