/* admin/meeting.html: kelola booking dari /api/admin/meet (diproteksi Cloudflare Access). */
(function () {
  'use strict';
  var list = document.querySelector('[data-list]'), tpl = document.querySelector('[data-tpl]');
  var msg = document.querySelector('[data-msg]'), blockedEl = document.querySelector('[data-blocked]');
  var filter = 'pending', data = { bookings: [], blocked: [] }, past = [];
  var LABEL = { pending: 'Menunggu', approved: 'Disetujui', rejected: 'Ditolak', cancelled: 'Dibatalkan' };

  function say(text, ok) { msg.hidden = !text; msg.textContent = text || ''; msg.className = 'ad-msg' + (ok ? ' ok' : ''); }
  function api(method, body, query) {
    return fetch('/api/admin/meet' + (query || ''), {
      method: method, credentials: 'same-origin',
      headers: body ? { 'content-type': 'application/json' } : {},
      body: body ? JSON.stringify(body) : undefined,
    }).then(function (r) {
      return r.json().catch(function () { return { ok: false, error: 'Sesi login habis. Muat ulang halaman.' }; })
        .then(function (j) { if (!j.ok) throw new Error(j.error || ('Gagal (' + r.status + ')')); return j; });
    });
  }
  function waNumber(n) { return String(n || '').replace(/\D/g, '').replace(/^0/, '62'); }
  function waLink(b, text) { return 'https://wa.me/' + waNumber(b.whatsapp) + '?text=' + encodeURIComponent(text); }
  function msgApproved(b, link) {
    var s = 'Halo ' + b.name + ', jadwal meeting Anda dengan Altora (' + b.code + ') sudah kami konfirmasi: ' + b.when + '.';
    if (b.mode === 'offline') s += ' Tatap muka di ' + (b.address ? b.address + ', ' : '') + b.city + '.';
    else if (link) s += ' Link meeting online: ' + link;
    else s += ' Link meeting online akan kami kirim sebelum jadwal dimulai.';
    return s + ' Sampai bertemu!';
  }
  function msgRejected(b, note) {
    return 'Halo ' + b.name + ', mohon maaf, jadwal meeting ' + b.code + ' (' + b.when + ') belum bisa kami penuhi' +
      (note ? ': ' + note : '.') + ' Boleh pilih jadwal lain di https://altora.id/jadwal-meeting atau balas pesan ini untuk mengatur waktu.';
  }

  function load() {
    say('');
    var q = filter === 'past' ? '?past=1' : '';
    return api('GET', null, q).then(function (j) {
      document.querySelector('[data-user]').textContent = j.user;
      if (filter === 'past') past = j.bookings; else data = j;
      render();
    }).catch(function (e) { list.innerHTML = ''; say(e.message); });
  }

  function render() {
    var src = filter === 'past' ? past : data.bookings;
    var rows = src.filter(function (b) {
      if (filter === 'past') return true;
      if (filter === 'closed') return b.status === 'rejected' || b.status === 'cancelled';
      return b.status === filter;
    });
    ['pending', 'approved'].forEach(function (s) {
      var n = data.bookings.filter(function (b) { return b.status === s; }).length;
      document.querySelector('[data-count="' + s + '"]').textContent = n || '';
    });
    list.innerHTML = '';
    if (!rows.length) { list.innerHTML = '<p class="ad-empty">Tidak ada jadwal di sini.</p>'; }
    rows.forEach(function (b) { list.appendChild(card(b)); });
    blockedEl.innerHTML = '';
    (data.blocked || []).forEach(function (d) {
      var li = document.createElement('li');
      li.textContent = d.date + (d.note ? ' · ' + d.note : '');
      var x = document.createElement('button'); x.type = 'button'; x.textContent = '×'; x.setAttribute('aria-label', 'Buka lagi ' + d.date);
      x.addEventListener('click', function () { api('POST', { action: 'unblock', date: d.date }).then(load).catch(function (e) { say(e.message); }); });
      li.appendChild(x); blockedEl.appendChild(li);
    });
  }

  function card(b) {
    var n = tpl.content.firstElementChild.cloneNode(true);
    var set = function (k, v) { var e = n.querySelector('[data-f="' + k + '"]'); if (e) e.textContent = v || ''; };
    set('when', b.when); set('name', b.name); set('company', b.company ? '· ' + b.company : '');
    set('code', b.code); set('topicLabel', b.topicLabel); set('whatsapp', b.whatsapp); set('email', b.email || '-');
    set('mode', b.mode === 'offline' ? 'Tatap muka · ' + b.city + (b.address ? ' · ' + b.address : '') : 'Online');
    set('notes', b.notes);
    var st = n.querySelector('[data-f="status"]'); st.textContent = LABEL[b.status] || b.status; st.className = 'ad-status st-' + b.status;
    var linkBox = n.querySelector('.ad-link'), linkIn = n.querySelector('[data-link]');
    linkIn.value = b.meet_link || '';
    if (b.mode !== 'online' || b.status === 'rejected' || b.status === 'cancelled') linkBox.hidden = true;
    var act = n.querySelector('.ad-actions');
    var btn = function (label, cls, fn) { var x = document.createElement('button'); x.type = 'button'; x.className = 'ad-btn ' + (cls || ''); x.textContent = label; x.addEventListener('click', function () { fn(x); }); act.appendChild(x); };
    var update = function (status, extra, waText, x) {
      var w = waText ? window.open('', '_blank') : null; // buka tab sekarang supaya tidak diblokir browser
      x.disabled = true;
      api('POST', Object.assign({ action: 'status', id: b.id, status: status }, extra || {}))
        .then(function () {
          if (w) w.location = waLink(b, waText(extra && extra.meet_link));
          say('Tersimpan: ' + b.code + ' → ' + LABEL[status] + '.', true);
          return load();
        })
        .catch(function (e) { if (w) w.close(); x.disabled = false; say(e.message); });
    };
    if (b.status === 'pending') {
      btn('Setujui & kabari via WhatsApp', 'ad-btn-wa', function (x) {
        update('approved', { meet_link: linkIn.value.trim() }, function (l) { return msgApproved(b, l); }, x);
      });
      btn('Tolak', 'ad-btn-danger', function (x) {
        var note = window.prompt('Alasan untuk klien (opsional):', '');
        if (note === null) return;
        update('rejected', { admin_note: note }, function () { return msgRejected(b, note); }, x);
      });
    } else if (b.status === 'approved') {
      btn('Kirim ulang konfirmasi', 'ad-btn-wa', function (x) {
        var l = linkIn.value.trim();
        if (l !== (b.meet_link || '')) update('approved', { meet_link: l }, function (v) { return msgApproved(b, v); }, x);
        else window.open(waLink(b, msgApproved(b, b.meet_link)), '_blank');
      });
      btn('Batalkan', 'ad-btn-danger', function (x) {
        var note = window.prompt('Alasan pembatalan untuk klien (opsional):', '');
        if (note === null) return;
        update('cancelled', { admin_note: note }, function () { return msgRejected(b, note); }, x);
      });
    } else if (filter !== 'past') {
      btn('Pulihkan ke menunggu', 'ad-btn-ghost', function (x) { update('pending', null, null, x); });
    }
    var chat = document.createElement('a'); chat.className = 'ad-btn ad-btn-ghost'; chat.textContent = 'Chat klien';
    chat.href = waLink(b, 'Halo ' + b.name + ', ini Altora terkait jadwal meeting ' + b.code + ' (' + b.when + ').'); chat.target = '_blank'; chat.rel = 'noopener';
    act.appendChild(chat);
    return n;
  }

  document.querySelectorAll('[data-filter]').forEach(function (t) {
    t.addEventListener('click', function () {
      filter = t.dataset.filter;
      document.querySelectorAll('[data-filter]').forEach(function (o) { o.setAttribute('aria-selected', String(o === t)); });
      if (filter === 'past') load(); else render();
    });
  });
  document.querySelector('[data-reload]').addEventListener('click', load);
  document.querySelector('[data-block-form]').addEventListener('submit', function (e) {
    e.preventDefault();
    var f = e.target.elements;
    api('POST', { action: 'block', date: f.date.value, note: f.note.value })
      .then(function () { e.target.reset(); say('Tanggal ditutup.', true); return load(); })
      .catch(function (er) { say(er.message); });
  });
  load();
})();
