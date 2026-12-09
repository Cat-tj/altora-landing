/* /pengadaan: tab kategori. Semua produk tetap ada di HTML (SEO, tanpa JS tampil semua); skrip ini hanya menyembunyikan
   kategori yang tidak dipilih. Tautan #kategori dan #p-<produk> (hero, JSON-LD) otomatis membuka kategorinya. */
(function () {
  'use strict';
  var bar = document.querySelector('.pgd-tabbar');
  var secs = [].slice.call(document.querySelectorAll('.pgd-cat'));
  if (!bar || !secs.length) return;
  var tabs = [].slice.call(bar.querySelectorAll('a[data-tab]'));
  var root = document.documentElement;
  root.classList.add('pgd-tabs-on');

  function show(key) {
    tabs.forEach(function (t) { t.setAttribute('aria-current', t.getAttribute('data-tab') === key ? 'true' : 'false'); });
    secs.forEach(function (s) { s.classList.toggle('pgd-off', key !== 'all' && s.id !== key); });
    var on = bar.querySelector('[aria-current="true"]');
    if (on && bar.scrollWidth > bar.clientWidth) bar.scrollLeft = Math.max(0, on.offsetLeft - 16);   // tab aktif terlihat di baris yang bisa digeser (HP)
  }
  function keyFromHash() {
    var id = decodeURIComponent(location.hash.slice(1));
    if (!id) return null;
    var el = document.getElementById(id);
    if (!el) return null;
    var sec = el.classList && el.classList.contains('pgd-cat') ? el : el.closest('.pgd-cat');
    return sec ? sec.id : null;
  }
  function go(scrollToTarget) {
    var k = keyFromHash();
    if (k) {
      show(k);
      if (scrollToTarget) {
        var el = document.getElementById(decodeURIComponent(location.hash.slice(1)));
        var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
        if (el) el.scrollIntoView({ block: el.classList.contains('pgd-cat') ? 'start' : 'center', behavior: reduce ? 'auto' : 'smooth' });
      }
    } else if (!bar.querySelector('[aria-current="true"]')) show(tabs[0].getAttribute('data-tab'));
  }
  tabs.forEach(function (t) {
    t.addEventListener('click', function (e) {
      e.preventDefault();
      var k = t.getAttribute('data-tab');
      show(k);
      try { history.replaceState(null, '', k === 'all' ? '#katalog' : '#' + k); } catch (x) {}
      bar.scrollIntoView({ block: 'start', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    });
  });
  addEventListener('hashchange', function () { go(true); });
  go(!!location.hash);
})();
