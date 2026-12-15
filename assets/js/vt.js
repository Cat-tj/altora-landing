/* Statistik kunjungan altora.id (view tracker): satu beacon kecil ke /api/vt setelah halaman selesai dimuat.
   Dikirim: path tanpa query/hash, host perujuk saja (bukan URL lengkap), dan utm_source bila ada. Tidak ada yang
   disimpan di browser dan tidak ada ID pengunjung; pengunjung unik dihitung di server dengan hash harian.
   Tidak dikirim: halaman /admin*, browser otomatis (navigator.webdriver), dan host selain altora.id/www/localhost
   (mis. pratinjau *.pages.dev, yang toh ditolak Origin-nya oleh /api/vt).
   Halaman dengan penanda data-vt-path (hanya 404.html: data-vt-path="/404") mengirim path penanda itu, bukan URL rusak
   yang diminta, supaya "Halaman terpopuler" tidak berisi path salah ketik.
   Prerender Chrome (document.prerendering): beacon baru disiapkan setelah prerenderingchange, yaitu saat halaman
   benar-benar ditampilkan; halaman yang diprerender tetapi tidak pernah dibuka tidak dihitung.
   Body dikirim sebagai STRING (text/plain), bukan Blob application/json: application/json memicu preflight CORS
   (www -> apex), dan OPTIONS dibalas 405.
   PENTING: situs tidak boleh memasang Referrer-Policy: no-referrer (di _headers maupun <meta name="referrer">).
   sendBeacon dengan body string adalah permintaan no-cors; di bawah no-referrer browser mengirim "Origin: null"
   dan /api/vt membalas 403, sehingga tidak ada kunjungan yang tercatat. */
(function () {
  'use strict';
  try {
    var HOSTS = ['altora.id', 'www.altora.id', 'localhost', '127.0.0.1'];
    var loc = window.location;
    var p = loc.pathname || '/';
    if (navigator.webdriver === true) return;
    if (HOSTS.indexOf(loc.hostname) < 0) return;
    if (/^\/admin(?:[\/.]|$)/i.test(p)) return;
    if (p.length > 200) return;                       // /api/vt menolak path lebih dari 200 karakter
    try {
      var mark = document.querySelector('[data-vt-path]');
      var mp = mark ? mark.getAttribute('data-vt-path') : null;
      if (typeof mp === 'string' && mp.charAt(0) === '/' && mp.length <= 200) p = mp;
    } catch (e) { /* tanpa penanda: path asli */ }

    var r = '';
    try { r = new URL(document.referrer).host; } catch (e) { r = ''; }   // perujuk kosong/tidak valid = langsung
    var u = '';
    try { u = (new URLSearchParams(loc.search).get('utm_source') || '').slice(0, 64); } catch (e) { u = ''; }
    var body = JSON.stringify({ p: p, r: r.slice(0, 260), u: u });   // jauh di bawah batas 1024 byte

    var sent = false;
    var send = function () {
      if (sent) return;
      sent = true;
      try { if (navigator.sendBeacon && navigator.sendBeacon('/api/vt', body)) return; } catch (e) { /* lanjut ke fetch */ }
      try {
        if (typeof fetch === 'function') {
          fetch('/api/vt', { method: 'POST', body: body, keepalive: true, credentials: 'omit' })['catch'](function () {});
        }
      } catch (e) { /* statistik tidak boleh mengganggu halaman */ }
    };

    var arm = function () {
      try {
        if (document.readyState === 'complete') send();
        else window.addEventListener('load', send, { once: true });
      } catch (e) { /* statistik tidak boleh mengganggu halaman */ }
    };
    if (document.prerendering) document.addEventListener('prerenderingchange', arm, { once: true });
    else arm();
  } catch (e) { /* statistik tidak boleh mengganggu halaman */ }
})();
