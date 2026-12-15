/* Altora ERP (/aplikasi/erp), fitur andalan: tab berjalan + klip layar. Hanya dimuat di halaman ERP.
   - Tab aktif memutar klipnya. Garis progres (CSS, durasi --erp-dur) memindah ke tab berikut saat animasinya selesai,
     jadi jeda garis = jeda rotasi. Durasi = panjang klip bila sudah diketahui, cadangan DUR_MS bila belum atau klip gagal.
   - Jeda (.is-paused, klip ikut jeda): halaman belum selesai dimuat (paling lama LOAD_MS), daftar tab di-hover/disentuh,
     fokus di dalam bagian, bagian < 25% terlihat, atau tab browser tersembunyi.
   - Pengunjung memilih tab (klik/panah) atau menggeser baris tab sendiri = rotasi berhenti; klip diputar sekali
     dan tidak diulang otomatis (diulang hanya bila tab-nya dipilih lagi).
   - Klip baru diunduh saat tab-nya aktif, bagiannya terlihat, dan halaman selesai dimuat (event load, atau LOAD_MS
     setelah skrip jalan bila load tak kunjung datang).
   - Kurangi gerak: tanpa rotasi dan tanpa klip, poster saja.
   - Tanpa JS: semua tab dan poster tampil bertumpuk (lihat blok Altora ERP di apps.css). */
(function () {
  'use strict';
  var root = document.querySelector('[data-erp-hl]');
  if (!root) return;
  var DUR_MS = 7000;
  var LOAD_MS = 6000;   // batas tunggu event load; sesudahnya klip tetap boleh mulai
  var list = root.querySelector('[role="tablist"]');
  var tabs = [].slice.call(root.querySelectorAll('[role="tab"]'));
  var panels = tabs.map(function (t) { return document.getElementById(t.getAttribute('aria-controls')); });
  if (!list || !tabs.length || panels.indexOf(null) > -1) return;
  var clips = panels.map(function (p) { return p.querySelector('video'); });
  var bars = tabs.map(function (t) { return t.querySelector('.erp-hl-bar > i'); });
  var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var cur = 0, chosen = false, seen = false, hover = false, focus = false, running = false, synced = false;
  var loaded = document.readyState === 'complete';   // klip menunggu event load, tidak berebut dengan gambar hero
  var failed = [];
  var autoScroll = 0;   // sampai kapan scroll baris tab berasal dari follow(), bukan dari pengunjung

  root.classList.add('js-on');

  function setDur(ms) { root.style.setProperty('--erp-dur', Math.round(ms) + 'ms'); }
  function restartBar() { var b = bars[cur]; if (!b) return; b.classList.add('is-reset'); void b.offsetWidth; b.classList.remove('is-reset'); }

  /* Putar atau jeda klip aktif sesuai keadaan; src diisi dari data-src hanya di sini (klip aktif, bagian terlihat). */
  function sync(force) {
    var paused = document.hidden || !seen || !loaded || (!chosen && (hover || focus));
    root.classList.toggle('is-paused', paused);
    var v = clips[cur];
    if (still || !v || failed[cur]) return;
    if (paused) { v.pause(); running = false; return; }
    if ((running || (chosen && v.ended)) && !force) return;
    running = true;
    if (!v.getAttribute('src')) v.src = v.getAttribute('data-src');
    var p = v.play();
    if (p && p.catch) p.catch(function () {});
  }

  /* Cadangkan tinggi supaya tinggi bagian tidak berubah saat tab berganti (tanpa pergeseran layout). Dihitung ulang
     saat lebar berubah.
     - >= 1080 px: deskripsi hanya tampil di tab aktif; --erp-desc-h = tinggi deskripsi terpanjang.
     - < 1080 px: tab aktif menampilkan deskripsi utuh, tab lain 3 baris; --erp-tab-h = tinggi tab terpanjang bila
       deskripsinya utuh. Diukur sesaat dengan .is-measuring (semua deskripsi utuh, tiap tab setinggi isinya). */
  var descs = tabs.map(function (t) { return t.querySelector('.erp-hl-desc'); }).filter(Boolean);
  var narrow = window.matchMedia('(max-width: 1079.98px)');
  function fit() {
    root.style.removeProperty('--erp-desc-h');
    root.style.removeProperty('--erp-tab-h');
    var h = 0;
    descs.forEach(function (d) { h = Math.max(h, d.scrollHeight); });
    if (h) root.style.setProperty('--erp-desc-h', h + 'px');
    if (!narrow.matches) return;
    root.classList.add('is-measuring');
    var t = 0;
    tabs.forEach(function (x) { t = Math.max(t, x.offsetHeight); });
    root.classList.remove('is-measuring');
    if (t) root.style.setProperty('--erp-tab-h', t + 'px');
  }

  /* Geser baris tab (< 1080 px) supaya tab aktif terlihat; hanya baris itu yang digeser, bukan halaman. */
  function follow() {
    if (list.scrollWidth - list.clientWidth < 2) return;
    var x = tabs[cur].getBoundingClientRect().left - list.getBoundingClientRect().left + list.scrollLeft;
    autoScroll = Date.now() + 1500;
    list.scrollTo({ left: x - (parseFloat(getComputedStyle(list).paddingLeft) || 0), behavior: still ? 'auto' : 'smooth' });
  }

  /* Pengunjung mengambil alih: rotasi berhenti untuk seterusnya, klip yang sedang jalan tidak diulang lagi. */
  function stop() {
    if (chosen) return;
    chosen = true;
    root.classList.add('is-stopped');
    clips.forEach(function (v) { if (v) v.loop = false; });
  }

  function select(i, user) {
    if (user) stop();
    cur = i;
    tabs.forEach(function (t, k) {
      var on = k === i;
      t.classList.toggle('is-active', on);
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.tabIndex = on ? 0 : -1;
      panels[k].hidden = !on;
      panels[k].classList.toggle('is-active', on);
      if (!on && clips[k]) clips[k].pause();
    });
    var v = clips[i];
    synced = !!(v && !failed[i] && v.duration > 0 && isFinite(v.duration));
    setDur(synced ? v.duration * 1000 : DUR_MS);
    if (v && v.getAttribute('src') && !failed[i]) { try { v.currentTime = 0; } catch (e) {} }
    restartBar();
    follow();
    sync(true);
  }

  clips.forEach(function (v, k) {
    if (!v) return;
    /* Klip mulai berputar: samakan garis dengan panjang klip, kecuali garis sudah jalan > 1,5 s (koneksi lambat). */
    v.addEventListener('playing', function () {
      if (k !== cur || chosen || synced) return;
      synced = true;
      var a = bars[k] && bars[k].getAnimations ? bars[k].getAnimations()[0] : null;
      if (!a || a.currentTime > 1500 || !(v.duration > 0) || !isFinite(v.duration)) return;
      setDur(v.duration * 1000);
      restartBar();
    });
    /* Klip gagal: kembali ke poster (tanpa src) dan jangan dicoba lagi; rotasi tetap memakai DUR_MS. */
    v.addEventListener('error', function () {
      failed[k] = true;
      v.removeAttribute('src');
      v.load();
    });
  });

  list.addEventListener('animationend', function (e) {
    if (!still && !chosen && e.target === bars[cur]) select((cur + 1) % tabs.length, false);
  });
  tabs.forEach(function (t, k) { t.addEventListener('click', function () { select(k, true); }); });
  list.addEventListener('keydown', function (e) {
    if (e.altKey || e.ctrlKey || e.metaKey) return;   // Alt+panah = Kembali/Maju di browser
    var n = tabs.length, i = tabs.indexOf(document.activeElement);
    if (i < 0) return;
    var j = e.key === 'ArrowRight' ? (i + 1) % n : e.key === 'ArrowLeft' ? (i - 1 + n) % n
      : e.key === 'Home' ? 0 : e.key === 'End' ? n - 1 : -1;
    if (j < 0) return;
    e.preventDefault();
    select(j, true);
    tabs[j].focus();
  });

  function setHover(on) { hover = on; sync(); }
  list.addEventListener('mouseenter', function () { setHover(true); });
  list.addEventListener('mouseleave', function () { setHover(false); });
  list.addEventListener('touchstart', function () { autoScroll = 0; setHover(true); }, { passive: true });
  list.addEventListener('touchend', function () { setHover(false); });
  list.addEventListener('touchcancel', function () { setHover(false); });
  /* Baris tab digeser pengunjung (sentuh, wheel/trackpad, scrollbar) = ikut mengambil alih: rotasi berhenti,
     pilihan tetap. Scroll dari follow() diabaikan, kecuali pengunjung menyela dengan sentuhan/wheel/pointer. */
  list.addEventListener('wheel', function (e) { if (Math.abs(e.deltaX) > Math.abs(e.deltaY) || e.shiftKey) autoScroll = 0; }, { passive: true });
  list.addEventListener('pointerdown', function (e) { if (e.target === list) autoScroll = 0; });
  list.addEventListener('scroll', function () { if (Date.now() > autoScroll) { stop(); sync(); } }, { passive: true });
  root.addEventListener('focusin', function () { focus = true; sync(); });
  root.addEventListener('focusout', function (e) { if (!root.contains(e.relatedTarget)) { focus = false; sync(); } });
  document.addEventListener('visibilitychange', function () { sync(); });

  /* Halaman selesai dimuat: event load, atau LOAD_MS bila load macet (aset menggantung). Jalurnya sama, sekali saja. */
  function onLoad() { if (loaded) return; loaded = true; fit(); sync(); }
  if (!loaded) { window.addEventListener('load', onLoad); setTimeout(onLoad, LOAD_MS); }
  var lastW = -1;
  if ('ResizeObserver' in window) {
    new ResizeObserver(function () { var w = list.clientWidth; if (w !== lastW) { lastW = w; fit(); } }).observe(list);
  } else {
    fit();
  }
  /* Huruf web bisa selesai dimuat sesudah event load (fonts.ready sudah lunas sebelum huruf diminta), lalu teks
     membungkus ulang: ukur lagi setiap kali huruf selesai dimuat. */
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit);
  if (document.fonts && document.fonts.addEventListener) document.fonts.addEventListener('loadingdone', fit);
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) {
      seen = es[es.length - 1].intersectionRatio >= 0.25;
      sync();
    }, { threshold: 0.25 }).observe(root);
  } else {
    seen = true;
  }
  select(0, false);
})();
