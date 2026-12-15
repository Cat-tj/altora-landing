/* admin/statistik.html: statistik kunjungan dari /api/admin/stats (diproteksi Cloudflare Access + accessUser).
   Periode hanya disimpan di URL (?days=1|7|30|90, bawaan 7); tanpa cookie/storage. Semua teks dari API dipasang
   lewat textContent. Grafik: SVG buatan tangan, batang = kunjungan, garis = pengunjung unik, satu sumbu. */
(function () {
  'use strict';
  var PERIODS = ['1', '7', '30', '90'], DEFAULT_DAYS = 7;
  var SOURCE = { google: 'Google', search: 'Mesin pencari lain', whatsapp: 'WhatsApp', sosmed: 'Media sosial', langsung: 'Langsung', lain: 'Situs lain' };
  var DEVICE = { mobile: 'HP', tablet: 'Tablet', desktop: 'Desktop' };
  var BULAN = ['Jan', 'Feb', 'Mar', 'Apr', 'Mei', 'Jun', 'Jul', 'Agu', 'Sep', 'Okt', 'Nov', 'Des'];
  var HARI = ['Minggu', 'Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu'];
  var MSG_SESSION = 'Sesi admin habis, muat ulang halaman.';
  var MSG_NETWORK = 'Gagal memuat statistik. Coba lagi.';
  var MSG_FORBIDDEN = 'Akun Anda tidak punya akses ke statistik. Hubungi admin Altora.';
  var MAX_COUNTRIES = 10;
  var MIN_BUSY_MS = 400;          // galat yang datang seketika tetap memperlihatkan bahwa permintaan ulang sungguh terjadi
  var COLOR = { bar: '#A98BFF', line: '#5B3FC4', grid: '#F1EDFD', base: '#CFC3F7', band: '#F3F0FD' };
  var SVGNS = 'http://www.w3.org/2000/svg';

  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var num = function (n) { return Number(n) || 0; };
  var fmt = function (n) { return num(n).toLocaleString('id-ID'); };
  var body = document.body, msg = $('[data-msg]'), msgText = $('[data-msg-text]'), retry = $('[data-retry]');
  var chartBox = $('[data-chart]'), tip = $('[data-tip]'), live = $('[data-live]');
  var bodyEl = $('[data-body]'), reloadBtn = $('[data-reload]'), rangeEl = $('[data-range]');
  var days = daysFromUrl(), seq = 0, retryAction = null, chart = null, lastWidth = 0, rendered = false;

  // ---- tanggal 'YYYY-MM-DD' (sudah tanggal WITA dari API) -> teks Indonesia, tanpa zona waktu browser ----
  function parts(day) { var p = String(day).split('-').map(Number); return { y: p[0], m: p[1] - 1, d: p[2] }; }
  function short(day) { var p = parts(day); return p.d + ' ' + BULAN[p.m]; }                 // 15 Des
  function weekday(day) { var p = parts(day); return HARI[new Date(Date.UTC(p.y, p.m, p.d)).getUTCDay()]; }
  function rangeText(r) {
    if (!r || !r.from || !r.to) return '';
    var a = parts(r.from), b = parts(r.to);
    if (r.from === r.to) return weekday(r.to) + ', ' + short(r.to) + ' ' + b.y;
    if (a.y !== b.y) return short(r.from) + ' ' + a.y + ' – ' + short(r.to) + ' ' + b.y;
    if (a.m !== b.m) return short(r.from) + ' – ' + short(r.to) + ' ' + b.y;
    return a.d + '–' + short(r.to) + ' ' + b.y;
  }

  function daysFromUrl() {
    var raw = new URLSearchParams(location.search).get('days');
    return PERIODS.indexOf(raw) >= 0 ? Number(raw) : DEFAULT_DAYS;
  }
  function pressPeriod(d) {
    $$('[data-days]').forEach(function (b) { b.setAttribute('aria-pressed', String(Number(b.dataset.days) === d)); });
  }

  // ---- muat data ----
  // Selama memuat, pesan galat lama disembunyikan dan isi tampil lagi: skeleton bila belum pernah ada data,
  // atau bingkai terakhir yang diredupkan. Jadi "Coba lagi" dan ganti periode dari status galat selalu terlihat bekerja.
  function load() {
    var my = ++seq, started = Date.now();
    msg.hidden = true;
    bodyEl.hidden = false;
    if (!rendered) body.classList.add('sx-loading');
    body.classList.add('sx-busy');
    bodyEl.setAttribute('aria-busy', 'true');
    pressPeriod(days);
    // galat ditampilkan paling cepat MIN_BUSY_MS sejak mulai memuat; respons sukses langsung tampil
    var failLater = function (text, action) {
      var wait = MIN_BUSY_MS - (Date.now() - started);
      if (wait <= 0) return fail(text, action);
      setTimeout(function () { if (my === seq) fail(text, action); }, wait);
    };
    fetch('/api/admin/stats?days=' + days, {
      credentials: 'same-origin',
      redirect: 'manual',                        // Cloudflare Access mengalihkan ke halaman login bila sesi habis
      headers: { accept: 'application/json' },
      cache: 'no-store',
    }).then(function (r) {
      if (r.type === 'opaqueredirect' || r.status === 401) return { kind: 'session' };
      // 403 = Cloudflare Access: sudah login, tetapi akun tidak diizinkan (halaman HTML, bukan JSON)
      if (r.status === 403) return { kind: 'forbidden' };
      return r.json().then(function (j) { return { status: r.status, j: j }; }, function () { return { kind: 'network' }; });
    }).then(function (x) {
      if (my !== seq) return;
      if (x.kind === 'session') return failLater(MSG_SESSION, 'reload');
      if (x.kind === 'forbidden') return failLater(MSG_FORBIDDEN, 'denied');
      if (x.kind === 'network' || !x.j || typeof x.j !== 'object') return failLater(MSG_NETWORK, 'retry');
      if (x.j.ok) return render(x.j);
      if (x.status === 503) return failLater(x.j.error || MSG_NETWORK, null);
      failLater(x.j.error || MSG_NETWORK, 'retry');
    }).catch(function () {
      if (my === seq) failLater(MSG_NETWORK, 'retry');
    });
  }

  function done() {
    body.classList.remove('sx-busy', 'sx-loading');
    bodyEl.removeAttribute('aria-busy');
  }

  // action: 'retry' (Coba lagi), 'reload' (sesi habis: hanya muat ulang halaman yang menolong),
  //         'denied' (akun tanpa akses: tanpa tombol, meminta ulang akan ditolak lagi), null (tanpa tombol)
  function fail(text, action) {
    done();
    bodyEl.hidden = true;
    rangeEl.textContent = '';                     // jangan biarkan rentang periode lama di samping periode yang gagal
    msgText.textContent = text;
    retryAction = action;
    retry.hidden = !action || action === 'denied';
    retry.textContent = action === 'reload' ? 'Muat ulang halaman' : 'Coba lagi';
    reloadBtn.hidden = action === 'reload' || action === 'denied';   // "Muat ulang" di kepala hanya meminta ulang: 401/403 lagi
    msg.hidden = false;
  }

  // ---- tampilkan ----
  function render(j) {
    done();
    rendered = true;
    msg.hidden = true;
    reloadBtn.hidden = false;
    bodyEl.hidden = false;
    $$('[data-skel]').forEach(function (n) { n.remove(); });
    $('[data-user]').textContent = j.user || '';
    var d = PERIODS.indexOf(String(j.days)) >= 0 ? Number(j.days) : days;
    pressPeriod(d);
    rangeEl.textContent = rangeText(j.range);

    var t = j.totals || {}, td = j.today || {};
    $('[data-kpi="views"]').textContent = fmt(t.views);
    $('[data-kpi="visitors"]').textContent = fmt(t.visitors);
    todayLine('views', d === 1 ? null : td.views);
    todayLine('visitors', d === 1 ? null : td.visitors);
    $('.sx-kpi-note').hidden = d === 1;

    var daily = Array.isArray(j.daily) ? j.daily : [];
    var empty = num(t.views) === 0;
    $('[data-empty]').hidden = !empty;
    $('[data-chart-note]').hidden = empty || d > 1;
    chartBox.hidden = empty || d === 1;
    $('[data-tables]').hidden = empty;
    $('[data-daily]').hidden = empty || d === 1;
    hideTip();
    if (!chartBox.hidden) { chart = { daily: daily, active: null }; drawChart(); } else { chart = null; }
    if (!$('[data-daily]').hidden) dailyTable(daily);
    if (empty) return;

    var pages = list(j.pages);
    fill('pages', pages.map(function (r) { return { label: r.path, n: r.views, cells: [fmt(r.views), fmt(r.visitors)] }; }));
    var src = list(j.sources), srcSum = sum(src);
    fill('sources', src.map(function (r) { return { label: SOURCE[r.source] || r.source, n: r.views, cells: [fmt(r.views), pct(r.views, srcSum)] }; }));
    fill('refs', list(j.refs).map(function (r) { return { label: r.host, n: r.views, cells: [fmt(r.views)] }; }));
    var dev = list(j.devices), devSum = sum(dev);
    fill('devices', dev.map(function (r) { return { label: DEVICE[r.device] || r.device, n: r.views, cells: [fmt(r.views), pct(r.views, devSum)] }; }));
    var countries = list(j.countries), rows = countries.slice(0, MAX_COUNTRIES).map(function (r) {
      return { label: countryName(r.country), n: r.views, cells: [fmt(r.views)] };
    });
    var rest = countries.slice(MAX_COUNTRIES);
    if (rest.length) rows.push({ label: 'Negara lain (' + fmt(rest.length) + ')', n: sum(rest), cells: [fmt(sum(rest))], rest: true });
    fill('countries', rows);
    fill('cities', list(j.cities).map(function (r) { return { label: r.city, sub: countryName(r.country), n: r.views, cells: [fmt(r.views)] }; }));
  }

  function todayLine(key, value) {
    var el = $('[data-today="' + key + '"]');
    el.textContent = '';
    if (value == null) return;
    var b = document.createElement('b');
    b.textContent = fmt(value);
    el.append('Hari ini ', b);
  }

  var list = function (a) { return Array.isArray(a) ? a : []; };
  var sum = function (a) { return a.reduce(function (s, r) { return s + num(r.views); }, 0); };
  function pct(v, total) {
    if (!total) return '0%';
    var p = (num(v) / total) * 100;
    return p > 0 && p < 1 ? '<1%' : Math.round(p).toLocaleString('id-ID') + '%';
  }
  var regionNames = null;
  try { regionNames = new Intl.DisplayNames(['id'], { type: 'region' }); } catch (e) {}
  function countryName(code) {
    if (!code) return '';
    if (code === 'T1') return 'Jaringan Tor';
    try { return (regionNames && regionNames.of(code)) || code; } catch (e) { return code; }
  }

  // Satu tabel peringkat: label (+ keterangan), garis porsi tipis terhadap baris terbesar, lalu kolom angka.
  function fill(key, rows) {
    var table = $('[data-table="' + key + '"]'), tbody = table.tBodies[0], section = table.closest('section');
    var max = rows.reduce(function (m, r) { return r.rest ? m : Math.max(m, num(r.n)); }, 0);
    tbody.textContent = '';
    rows.forEach(function (r) {
      var tr = document.createElement('tr');
      if (r.rest) tr.className = 'sx-rest';
      var th = document.createElement('th');
      th.scope = 'row';
      th.appendChild(document.createTextNode(r.label == null ? '' : String(r.label)));
      if (r.sub) { var s = document.createElement('span'); s.className = 'sx-sub'; s.textContent = r.sub; th.appendChild(s); }
      if (!r.rest) {
        var bar = document.createElement('span');
        bar.className = 'sx-bar';
        bar.style.width = (max ? Math.max(2, (num(r.n) / max) * 100) : 0) + '%';
        th.appendChild(bar);
      }
      tr.appendChild(th);
      r.cells.forEach(function (c) { var tdEl = document.createElement('td'); tdEl.className = 'num'; tdEl.textContent = c; tr.appendChild(tdEl); });
      tbody.appendChild(tr);
    });
    table.hidden = !rows.length;
    var none = $('.sx-none', section);
    none.hidden = $$('[data-table]', section).some(function (tb) { return !tb.hidden; });
  }

  function dailyTable(daily) {
    var tbody = $('[data-daily] tbody');
    tbody.textContent = '';
    daily.forEach(function (r) {
      var tr = document.createElement('tr');
      var th = document.createElement('th'); th.scope = 'row'; th.textContent = weekday(r.day) + ', ' + short(r.day);
      tr.appendChild(th);
      [r.views, r.visitors].forEach(function (v) { var c = document.createElement('td'); c.className = 'num'; c.textContent = fmt(v); tr.appendChild(c); });
      tbody.appendChild(tr);
    });
  }

  // ---- grafik ----
  function svg(tag, attrs, parent) {
    var n = document.createElementNS(SVGNS, tag);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(n);
    return n;
  }
  function niceStep(max) {
    var rough = max / 4;
    if (rough <= 1) return 1;
    var p = Math.pow(10, Math.floor(Math.log10(rough)));
    var steps = [1, 2, 5, 10];
    for (var i = 0; i < steps.length; i++) if (steps[i] * p >= rough) return steps[i] * p;
    return 10 * p;
  }
  // Batang: ujung data membulat 4px, dasar persegi di garis nol.
  function barPath(x, y, w, h) {
    var r = Math.min(4, w / 2, h);
    return 'M' + x + ',' + (y + h) + 'V' + (y + r) + 'A' + r + ',' + r + ' 0 0 1 ' + (x + r) + ',' + y +
      'H' + (x + w - r) + 'A' + r + ',' + r + ' 0 0 1 ' + (x + w) + ',' + (y + r) + 'V' + (y + h) + 'Z';
  }

  function drawChart() {
    if (!chart) return;
    var daily = chart.daily, n = daily.length;
    var old = $('svg', chartBox);
    if (old) old.remove();
    if (!n) return;
    var W = Math.max(240, Math.round(chartBox.clientWidth)), H = 236;
    var max = daily.reduce(function (m, r) { return Math.max(m, num(r.views), num(r.visitors)); }, 0);
    var step = niceStep(max), top = Math.max(step, step * Math.ceil(max / step));
    var m = { t: 12, r: 8, b: 30, l: 12 + fmt(top).length * 7.5 };
    var pw = W - m.l - m.r, ph = H - m.t - m.b, band = pw / n;
    var gap = band >= 8 ? 2 : 1, bw = Math.max(1, Math.min(24, band - gap));
    var y = function (v) { return m.t + ph - (num(v) / top) * ph; };
    var cx = function (i) { return m.l + i * band + band / 2; };
    var s = svg('svg', { width: W, height: H, viewBox: '0 0 ' + W + ' ' + H, 'aria-hidden': 'true', focusable: 'false' });

    for (var t = 0; t <= top; t += step) {
      svg('line', { x1: m.l, x2: W - m.r, y1: y(t), y2: y(t), stroke: t === 0 ? COLOR.base : COLOR.grid, 'stroke-width': 1, 'shape-rendering': 'crispEdges' }, s);
      svg('text', { x: m.l - 8, y: y(t) + 4, 'text-anchor': 'end' }, s).textContent = fmt(t);
    }
    var hl = svg('rect', { x: 0, y: m.t, width: band, height: ph, fill: COLOR.band, rx: Math.min(6, band / 4), visibility: 'hidden' }, s);
    daily.forEach(function (r, i) {
      var h = (num(r.views) / top) * ph;
      if (h > 0) svg('path', { d: barPath(cx(i) - bw / 2, m.t + ph - h, bw, h), fill: COLOR.bar }, s);
    });
    var pts = daily.map(function (r, i) { return cx(i).toFixed(1) + ',' + y(r.visitors).toFixed(1); });
    svg('path', { d: 'M' + pts.join('L'), fill: 'none', stroke: COLOR.line, 'stroke-width': 2, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' }, s);
    var dots = band >= 36;                          // titik per hari hanya bila batang cukup lebar (7 hari); selain itu hanya titik hari terakhir
    daily.forEach(function (r, i) {
      if (dots || i === n - 1) svg('circle', { cx: cx(i), cy: y(r.visitors), r: 4, fill: COLOR.line, stroke: '#fff', 'stroke-width': 2 }, s);
    });
    var dot = svg('circle', { cx: 0, cy: 0, r: 5, fill: COLOR.line, stroke: '#fff', 'stroke-width': 2, visibility: 'hidden' }, s);

    chartBox.insertBefore(s, tip);                  // sudah di DOM supaya lebar teks label bisa diukur

    // Label tanggal dipasang mundur dari hari terakhir (hari ini selalu berlabel), tiap `every` hari. Label di tepi
    // digeser ke dalam; label yang tetap bertabrakan dengan label kanannya dilewati.
    var every = Math.max(1, Math.ceil(52 / band)), leftEdge = Infinity;
    for (var i = n - 1; i >= 0; i -= every) {
      var label = svg('text', { x: cx(i), y: H - 8, 'text-anchor': 'middle' }, s);
      label.textContent = short(daily[i].day);
      var w = label.getComputedTextLength ? label.getComputedTextLength() : label.textContent.length * 7;
      var x0 = Math.min(Math.max(cx(i) - w / 2, 0), W - w);
      if (x0 + w > leftEdge - 8) { label.remove(); continue; }
      label.setAttribute('x', x0);
      label.setAttribute('text-anchor', 'start');
      leftEdge = x0;
    }

    lastWidth = Math.round(chartBox.clientWidth);
    chart.geo = { m: m, band: band, W: W, n: n, y: y, cx: cx, hl: hl, dot: dot };
    if (chart.active != null) show(chart.active); else hideTip();
  }

  function show(i) {
    if (!chart || !chart.geo) return;
    var g = chart.geo, r = chart.daily[i];
    if (!r) return;
    chart.active = i;
    g.hl.setAttribute('x', g.m.l + i * g.band);
    g.hl.setAttribute('visibility', 'visible');
    g.dot.setAttribute('cx', g.cx(i));
    g.dot.setAttribute('cy', g.y(r.visitors));
    g.dot.setAttribute('visibility', 'visible');
    tip.textContent = '';
    var head = document.createElement('p'); head.className = 'sx-tip-day'; head.textContent = weekday(r.day) + ', ' + short(r.day);
    tip.appendChild(head);
    tip.appendChild(tipRow('sx-key-bar', r.views, 'kunjungan'));
    tip.appendChild(tipRow('sx-key-line', r.visitors, 'pengunjung unik'));
    tip.hidden = false;
    var w = tip.offsetWidth, x = g.cx(i) + g.band / 2 + 8;
    if (x + w > g.W) x = g.cx(i) - g.band / 2 - 8 - w;
    tip.style.transform = 'translate(' + Math.max(0, Math.round(x)) + 'px,' + g.m.t + 'px)';
    live.textContent = head.textContent + ': ' + fmt(r.views) + ' kunjungan, ' + fmt(r.visitors) + ' pengunjung unik';
  }
  function tipRow(key, value, label) {
    var p = document.createElement('p'); p.className = 'sx-tip-row';
    var k = document.createElement('span'); k.className = 'sx-key ' + key; k.setAttribute('aria-hidden', 'true');
    var b = document.createElement('b'); b.textContent = fmt(value);
    p.append(k, b, ' ' + label);
    return p;
  }
  function hideTip() {
    tip.hidden = true;
    if (chart && chart.geo) {
      chart.geo.hl.setAttribute('visibility', 'hidden');
      chart.geo.dot.setAttribute('visibility', 'hidden');
    }
  }
  function indexAt(clientX) {
    var g = chart && chart.geo;
    if (!g) return null;
    var x = clientX - chartBox.getBoundingClientRect().left - g.m.l;
    if (x < 0 || x > g.band * g.n) return null;
    return Math.min(g.n - 1, Math.max(0, Math.floor(x / g.band)));
  }

  function track(e) {
    if (!chart) return;
    var i = indexAt(e.clientX);
    if (i == null) { chart.active = null; hideTip(); } else if (i !== chart.active || tip.hidden) show(i);
  }
  chartBox.addEventListener('pointermove', track);
  chartBox.addEventListener('pointerdown', track);                 // ketuk di layar sentuh
  var keyboardFocus = function () { try { return chartBox.matches(':focus-visible'); } catch (e) { return false; } };
  chartBox.addEventListener('pointerleave', function (e) {
    // sentuhan selalu memicu pointerleave setelah jari diangkat: tooltip tetap tampil sampai ketukan di luar grafik
    if (chart && e.pointerType === 'mouse' && !keyboardFocus()) { chart.active = null; hideTip(); }
  });
  document.addEventListener('pointerdown', function (e) {
    if (chart && !tip.hidden && !chartBox.contains(e.target)) { chart.active = null; hideTip(); }
  });
  chartBox.addEventListener('focus', function () {
    if (chart && keyboardFocus()) show(chart.active != null ? chart.active : chart.daily.length - 1);
  });
  chartBox.addEventListener('blur', function () { if (chart) { chart.active = null; hideTip(); } });
  chartBox.addEventListener('keydown', function (e) {
    if (!chart || !chart.daily.length) return;
    var last = chart.daily.length - 1, i = chart.active != null ? chart.active : last;
    if (e.key === 'ArrowLeft') i = Math.max(0, i - 1);
    else if (e.key === 'ArrowRight') i = Math.min(last, i + 1);
    else if (e.key === 'Home') i = 0;
    else if (e.key === 'End') i = last;
    else if (e.key === 'Escape') { hideTip(); return; }
    else return;
    e.preventDefault();
    show(i);
  });
  if ('ResizeObserver' in window) {
    new ResizeObserver(function () {
      var w = Math.round(chartBox.clientWidth);
      if (w && w !== lastWidth) { lastWidth = w; drawChart(); }
    }).observe(chartBox);
  }

  // ---- kontrol ----
  $$('[data-days]').forEach(function (b) {
    b.addEventListener('click', function () {
      var d = Number(b.dataset.days);
      if (d === days && msg.hidden && !body.classList.contains('sx-busy')) return;   // periode yang sama sudah tampil
      if (new URLSearchParams(location.search).get('days') !== String(d)) {
        var url = new URL(location.href);
        url.searchParams.set('days', String(d));
        history.pushState(null, '', url.pathname + url.search + url.hash);
      }
      days = d;
      load();
    });
  });
  window.addEventListener('popstate', function () { days = daysFromUrl(); load(); });
  reloadBtn.addEventListener('click', load);
  retry.addEventListener('click', function () {
    if (retryAction === 'reload') location.reload(); else load();
  });

  load();
})();
