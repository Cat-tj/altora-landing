/* Halaman /jadwal-meeting: ambil slot dari /api/meet/slots, kirim ke /api/meet/book. */
(function () {
  'use strict';
  var app = document.querySelector('[data-meet]');
  if (!app) return;
  var $ = function (s) { return app.querySelector(s); };
  var daysEl = $('[data-days]'), timesEl = $('[data-times]'), form = $('[data-meet-form]'), done = $('[data-meet-done]');
  var HARI = ['Min', 'Sen', 'Sel', 'Rab', 'Kam', 'Jum', 'Sab'];
  var HARI_P = ['Minggu', 'Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu'];
  var BLN = ['Jan', 'Feb', 'Mar', 'Apr', 'Mei', 'Jun', 'Jul', 'Agu', 'Sep', 'Okt', 'Nov', 'Des'];
  var BLN_P = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember'];
  var days = [], day = null, time = null;

  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function parts(date) { var p = date.split('-'); return { y: +p[0], m: +p[1] - 1, d: +p[2] }; }
  function longDate(d) { var p = parts(d.date); return HARI_P[d.dow] + ', ' + p.d + ' ' + BLN_P[p.m] + ' ' + p.y; }
  function endTime(t) { var h = +t.slice(0, 2) + 1; return (h < 10 ? '0' : '') + h + '.00'; }

  function load(keepDate) {
    daysEl.innerHTML = '<p class="mt-loading">Memuat jadwal…</p>';
    fetch('/api/meet/slots', { headers: { accept: 'application/json' } })
      .then(function (r) { return r.json(); })
      .then(function (j) {
        if (!j.ok) throw new Error(j.error);
        days = j.days;
        renderDays();
        var pick = keepDate && days.filter(function (d) { return d.date === keepDate && !d.closed; })[0];
        pick = pick || days.filter(function (d) { return !d.closed && d.slots.some(function (s) { return s.free; }); })[0];
        if (pick) selectDay(pick.date, true);
      })
      .catch(function (e) {
        daysEl.innerHTML = '';
        daysEl.appendChild(el('p', 'mt-closed', (e && e.message) || 'Jadwal belum bisa dimuat.'));
        timesEl.innerHTML = '<p class="mt-empty">Silakan atur jadwal lewat WhatsApp untuk sementara.</p>';
      });
  }

  function renderDays() {
    daysEl.innerHTML = '';
    days.forEach(function (d) {
      var p = parts(d.date);
      var free = d.slots.filter(function (s) { return s.free; }).length;
      var b = el('button', 'mt-day', '<small>' + HARI[d.dow] + '</small><b>' + p.d + '</b><i>' + BLN[p.m] + '</i>');
      b.type = 'button'; b.setAttribute('role', 'option'); b.dataset.date = d.date;
      b.setAttribute('aria-selected', 'false');
      var closed = d.closed || (!free ? 'Penuh' : null);
      if (closed) { b.disabled = true; b.title = closed; b.setAttribute('aria-label', longDate(d) + ': ' + closed); }
      else b.setAttribute('aria-label', longDate(d) + ', ' + free + ' jam tersedia');
      b.addEventListener('click', function () { selectDay(d.date); });
      daysEl.appendChild(b);
    });
  }

  function selectDay(date, scroll) {
    day = days.filter(function (d) { return d.date === date; })[0];
    time = null;
    daysEl.querySelectorAll('.mt-day').forEach(function (b) { b.setAttribute('aria-selected', String(b.dataset.date === date)); });
    if (scroll) { var sel = daysEl.querySelector('[aria-selected="true"]'); if (sel) daysEl.scrollLeft = sel.offsetLeft - daysEl.offsetLeft - 4; }
    $('[data-day-label]').textContent = '· ' + longDate(day);
    timesEl.innerHTML = '';
    day.slots.forEach(function (s) {
      var b = el('button', 'mt-time', s.time.replace(':', '.'));
      b.type = 'button'; b.setAttribute('role', 'option'); b.setAttribute('aria-selected', 'false');
      if (!s.free) { b.disabled = true; b.title = 'Sudah dipesan'; b.setAttribute('aria-label', s.time + ' sudah dipesan'); }
      b.addEventListener('click', function () { selectTime(s.time, b); });
      timesEl.appendChild(b);
    });
    form.hidden = true;
  }

  function selectTime(t, btn) {
    time = t;
    timesEl.querySelectorAll('.mt-time').forEach(function (b) { b.setAttribute('aria-selected', String(b === btn)); });
    $('[data-picked]').textContent = longDate(day) + ' · ' + t.replace(':', '.') + '–' + endTime(t) + ' WITA';
    form.hidden = false;
    clearResult();
    if (window.matchMedia('(max-width: 920px)').matches) form.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  function step(dir) { daysEl.scrollBy({ left: dir * daysEl.clientWidth * 0.8, behavior: 'smooth' }); }
  $('[data-prev]').addEventListener('click', function () { step(-1); });
  $('[data-next]').addEventListener('click', function () { step(1); });

  // tatap muka -> tampilkan kota & alamat
  var offline = $('[data-offline]');
  form.querySelectorAll('input[name="mode"]').forEach(function (r) {
    r.addEventListener('change', function () { offline.hidden = form.elements.mode.value !== 'offline'; });
  });

  var result = $('[data-meet-result]');
  function clearResult() {
    result.className = 'form-result'; result.textContent = '';
    form.querySelectorAll('[data-err]').forEach(function (e) { e.textContent = ''; });
    form.querySelectorAll('[aria-invalid]').forEach(function (e) { e.removeAttribute('aria-invalid'); });
  }
  function showErrors(fields) {
    Object.keys(fields || {}).forEach(function (k) {
      var slot = form.querySelector('[data-err="' + k + '"]'); if (slot) slot.textContent = fields[k];
      var input = form.elements[k]; if (input && input.setAttribute) input.setAttribute('aria-invalid', 'true');
    });
    var first = form.querySelector('[aria-invalid="true"]'); if (first) first.focus();
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    clearResult();
    var f = form.elements, err = {};
    if (f.name.value.trim().length < 2) err.name = 'Isi nama Anda.';
    if (!/^(\+?62|0)8\d{7,12}$/.test(f.whatsapp.value.replace(/[^\d+]/g, ''))) err.whatsapp = 'Nomor WhatsApp tidak valid (contoh: 0812…).';
    if (f.email.value.trim() && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.email.value.trim())) err.email = 'Email tidak valid.';
    if (!f.topic.value) err.topic = 'Pilih topik meeting.';
    if (f.mode.value === 'offline') {
      if (!f.city.value) err.city = 'Pilih kota.';
      if (f.address.value.trim().length < 5) err.address = 'Isi alamat atau tempat pertemuan.';
    }
    if (Object.keys(err).length) { showErrors(err); return; }
    var btn = form.querySelector('button[type="submit"]');
    btn.disabled = true; btn.textContent = 'Mengirim…';
    var body = { slot: day.date + ' ' + time, website: f.website.value };
    ['mode', 'city', 'address', 'name', 'company', 'whatsapp', 'email', 'topic', 'notes'].forEach(function (k) { body[k] = f[k].value; });
    fetch('/api/meet/book', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) })
      .then(function (r) { return r.json().catch(function () { return { ok: false }; }); })
      .then(function (j) {
        if (!j.ok) {
          result.className = 'form-result error';
          result.textContent = j.error || 'Gagal mengirim. Coba lagi atau hubungi kami lewat WhatsApp.';
          if (j.fields) showErrors(j.fields);
          if (j.fields && j.fields.slot) load(day.date);
          return;
        }
        form.hidden = true;
        $('[data-done-code]').textContent = j.code;
        $('[data-done-text]').textContent = 'Jadwal ' + (j.when || '') + (j.mode === 'offline' ? ' (tatap muka)' : ' (online)') +
          ' sudah kami tahan untuk Anda. Admin akan mengonfirmasi lewat WhatsApp' + (j.mode === 'offline' ? '.' : ', beserta link meeting.');
        if (j.wa) $('[data-done-wa]').href = j.wa;
        done.hidden = false;
        load(day.date); // jam yang baru dipesan langsung tampil terisi
        done.scrollIntoView({ behavior: 'smooth', block: 'center' });
      })
      .catch(function () {
        result.className = 'form-result error';
        result.textContent = 'Koneksi terputus. Coba lagi atau hubungi kami lewat WhatsApp.';
      })
      .then(function () { btn.disabled = false; btn.textContent = 'Ajukan jadwal'; });
  });

  $('[data-again]').addEventListener('click', function () {
    done.hidden = true;
    form.reset(); offline.hidden = true;
    load();
    app.scrollIntoView({ behavior: 'smooth', block: 'start' });
  });

  load();
})();
