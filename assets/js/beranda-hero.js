/* Hero beranda: token "A" (tautan /about) yang rebah di lantai naik sambil berdiri menghadap kamera saat hover / fokus keyboard.
   Tanpa WebGL: urutan bingkai pra-render (scripts/render-beranda/, ?layer=qa|qs). Bingkai 0 = gambar diam (a0/s0, dimuat
   bersama halaman), bingkai tengah = sprite mendatar qa/qs (latar CSS), bingkai terakhir = pose akhir a1/s1 (resolusi penuh).
   Hanya desktop >= 1024px dengan pointer halus; semua gambar hover baru diunduh sesudah halaman selesai dimuat (idle).
   Gerak dikurangi: sprite tidak dimuat, CSS memakai crossfade diam -> pose akhir. Dipasang oleh scripts/build_beranda_hero.py. */
(function () {
  var a = document.querySelector('.bk-a[data-n]');
  if (!a || !window.matchMedia) return;
  var mq = matchMedia('(min-width:1024px) and (hover:hover) and (pointer:fine)');
  var rm = matchMedia('(prefers-reduced-motion: reduce)');
  var N = +a.getAttribute('data-n'), M = N - 2;          // M bingkai tengah di sprite
  var T = 480;                                            // ms untuk jalur penuh (15 bingkai, naik 25 cm + berdiri); mundur sedikit lebih cepat
  var t0 = a.querySelector('.bk-t0'), t1 = a.querySelector('.bk-t1'), qa = a.querySelector('.bk-qa');
  var s0 = a.querySelector('.bk-s0'), s1 = a.querySelector('.bk-s1'), qs = a.querySelector('.bk-qs');
  var started = false, seq = false, pos = 0, from = 0, to = 0, ts = 0, dur = 0, raf = 0, cur = -1, hov = false, foc = false;

  function load(src) {
    return new Promise(function (ok, no) {
      var i = new Image(); i.decoding = 'async';
      i.onload = function () { (i.decode ? i.decode() : Promise.resolve()).catch(function () {}).then(function () { ok(src); }); };
      i.onerror = no; i.src = src;
    });
  }
  function start() {
    if (started || !mq.matches) return;
    started = true;
    var fin = [t1, s1];
    Promise.all(fin.map(function (im) { return load(im.getAttribute('data-src')); })).then(function (srcs) {
      fin.forEach(function (im, k) { im.src = srcs[k]; });
      a.classList.add('is-f');
      if (rm.matches) return;
      return Promise.all([qa, qs].map(function (el) { return load(el.getAttribute('data-sprite')); })).then(function (srcs) {
        qa.style.backgroundImage = 'url("' + srcs[0] + '")';
        qs.style.backgroundImage = 'url("' + srcs[1] + '")';
        seq = true; a.classList.add('is-q');
        pos = to = active() ? N - 1 : 0; cur = -1; draw(Math.round(pos));
      });
    }).catch(function () {});
  }

  function vis(el, on) { el.style.opacity = on ? '1' : '0'; }
  function draw(f) {
    if (f === cur) return;
    cur = f;
    var mid = f > 0 && f < N - 1;
    vis(t0, f === 0); vis(s0, f === 0);
    vis(t1, f === N - 1); vis(s1, f === N - 1);
    vis(qa, mid); vis(qs, mid);
    if (mid) {
      var x = M > 1 ? ((f - 1) / (M - 1) * 100) + '% 0' : '0 0';
      qa.style.backgroundPosition = x; qs.style.backgroundPosition = x;
    }
  }
  function ease(t) { return 1 - Math.pow(1 - t, 3); }    // ease-out (kubik)
  function tick(now) {
    var t = dur ? Math.min(1, (now - ts) / dur) : 1;
    pos = from + (to - from) * ease(t);
    draw(Math.round(pos));
    raf = t < 1 ? requestAnimationFrame(tick) : 0;
  }
  function active() { return hov || foc; }
  function update() {
    if (!seq) return;
    var target = active() && mq.matches && !rm.matches ? N - 1 : 0;
    if (target === to && (raf || pos === target)) return;
    from = pos; to = target; ts = performance.now();          // mulai dari bingkai sekarang: bisa disela tanpa lompatan
    dur = Math.abs(to - from) / (N - 1) * (to ? T : T * 0.85);
    if (!raf) raf = requestAnimationFrame(tick);
  }

  a.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') { hov = true; update(); } });
  a.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') { hov = false; update(); } });
  a.addEventListener('focus', function () { try { foc = a.matches(':focus-visible'); } catch (e) { foc = false; } update(); });
  a.addEventListener('blur', function () { foc = false; update(); });
  function onChange() {
    if (!mq.matches || rm.matches) { hov = foc = false; if (seq) { if (raf) cancelAnimationFrame(raf); raf = 0; pos = to = 0; draw(0); } }
    if (rm.matches && seq) { seq = false; a.classList.remove('is-q'); [t0, s0, t1, s1, qa, qs].forEach(function (el) { el.style.opacity = ''; }); }
    start();
  }
  if (mq.addEventListener) { mq.addEventListener('change', onChange); rm.addEventListener('change', onChange); }

  function idle() { (window.requestIdleCallback || function (f) { setTimeout(f, 200); })(start, { timeout: 2500 }); }
  if (document.readyState === 'complete') idle(); else addEventListener('load', idle, { once: true });
})();
