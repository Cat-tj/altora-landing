// Tes skrip pengumpul assets/js/vt.js (view tracker) dan pemasangannya lewat partials/footer.html.
// vt.js dijalankan di sandbox node:vm dengan window/location/navigator/document tiruan.
// Jalankan: node --test tests/
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import vm from 'node:vm';

const ROOT = new URL('..', import.meta.url).pathname;
const read = (rel) => readFileSync(join(ROOT, rel), 'utf8');
const VT_SRC = () => read('assets/js/vt.js');

// Menjalankan vt.js sekali dengan URL halaman, perujuk, dan kondisi browser tertentu.
// Mengembalikan daftar kiriman (beacon/fetch), fungsi untuk memicu event 'load' (window) dan
// 'prerenderingchange' (document), serta objek document tiruan supaya readyState/prerendering bisa diubah.
//   vtPath: nilai atribut data-vt-path di halaman (null = tidak ada elemen penanda)
//   prerendering: document.prerendering (prerender Chrome)
//   beaconThrows / fetchMode ('ok' | 'reject' | 'throw') / qsThrows: kondisi galat untuk jalur "tidak melempar"
function run(href, {
  referrer = '', readyState = 'complete', webdriver = false, beacon = true, beaconOk = true,
  vtPath = null, prerendering = undefined, beaconThrows = false, fetchMode = 'ok', qsThrows = false,
} = {}) {
  const sent = [];
  const listeners = [];
  const docListeners = [];
  const u = new URL(href);
  const location = {
    href: u.href, protocol: u.protocol, host: u.host, hostname: u.hostname, port: u.port,
    pathname: u.pathname, search: u.search, hash: u.hash, origin: u.origin,
  };
  const navigator = { webdriver, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) Chrome/140.0 Safari/537.36' };
  if (beacon) {
    navigator.sendBeacon = (url, body) => {
      sent.push({ via: 'beacon', url, body });
      if (beaconThrows) throw new TypeError('sendBeacon: Illegal invocation');
      return beaconOk;
    };
  }
  const fetch = (url, init) => {
    sent.push({ via: 'fetch', url, init, body: init && init.body });
    if (fetchMode === 'throw') throw new TypeError('fetch: Failed to execute');
    if (fetchMode === 'reject') return Promise.reject(new TypeError('Failed to fetch'));
    return Promise.resolve({ status: 204 });
  };
  const addTo = (list) => (type, fn, opts) => list.push({ type, fn, once: !!(opts && (opts === true || opts.once)) });
  const window = { addEventListener: addTo(listeners) };
  const marker = vtPath === null ? null : {
    getAttribute: (name) => (name === 'data-vt-path' ? vtPath : null),
    dataset: { vtPath },
  };
  const document = {
    referrer,
    readyState,
    addEventListener: addTo(docListeners),
    querySelector: (sel) => {
      if (qsThrows) throw new Error('querySelector rusak');
      return sel === '[data-vt-path]' ? marker : null;
    },
  };
  if (prerendering !== undefined) document.prerendering = prerendering;
  const ctx = { window, location, navigator, document, fetch, URL, URLSearchParams, JSON, Promise, console };
  window.window = window;
  window.location = location;
  window.navigator = navigator;
  window.document = document;
  window.fetch = fetch;
  vm.createContext(ctx);
  vm.runInContext(VT_SRC(), ctx, { filename: 'vt.js' });
  const fireOn = (list, target) => (type) => {
    for (const l of list.filter((x) => x.type === type)) {
      l.fn.call(target, { type });
      if (l.once) list.splice(list.indexOf(l), 1);
    }
  };
  return { sent, fire: fireOn(listeners, window), fireDoc: fireOn(docListeners, document), listeners, docListeners, document };
}

// Menangkap unhandledRejection selama fn berjalan dan beberapa putaran event loop sesudahnya.
async function unhandledDuring(fn) {
  const seen = [];
  const onRej = (reason) => seen.push(reason);
  process.on('unhandledRejection', onRej);
  try {
    fn();
    for (let i = 0; i < 3; i++) await new Promise((r) => setTimeout(r, 5));
  } finally {
    process.off('unhandledRejection', onRej);
  }
  return seen;
}

// ---------- isi berkas: privasi ----------
test('vt.js: tanpa penyimpanan browser, perujuk hanya host-nya', () => {
  const src = VT_SRC();
  assert.doesNotMatch(src, /cookie/i);
  assert.doesNotMatch(src, /localStorage/i);
  assert.doesNotMatch(src, /sessionStorage/i);
  // Setiap pemakaian document.referrer harus berbentuk new URL(document.referrer).host: URL utuh tidak pernah dikirim
  const uses = (src.match(/document\.referrer/g) || []).length;
  const hostOnly = (src.match(/new URL\(document\.referrer\)\.host/g) || []).length;
  assert.ok(hostOnly >= 1, 'vt.js harus memakai new URL(document.referrer).host');
  assert.equal(uses, hostOnly, `document.referrer dipakai ${uses}x, hanya ${hostOnly}x sebagai host`);
});

test('vt.js: tidak memasang Referrer-Policy no-referrer di situs (Origin: null = 403 di /api/vt)', () => {
  assert.doesNotMatch(read('_headers'), /Referrer-Policy:\s*no-referrer\s*$/im);
  assert.match(VT_SRC(), /no-referrer/, 'vt.js wajib memuat catatan soal Referrer-Policy no-referrer');
});

// ---------- perilaku di browser tiruan ----------
test('vt.js: altora.id/aplikasi/erp?utm_source=whatsapp mengirim satu beacon {p, r, u} ke /api/vt', () => {
  const { sent } = run('https://altora.id/aplikasi/erp?utm_source=whatsapp#harga', {
    referrer: 'https://www.google.com/search?q=erp+indonesia&rahasia=1',
  });
  assert.equal(sent.length, 1);
  const [b] = sent;
  assert.equal(b.via, 'beacon');
  assert.equal(b.url, '/api/vt');
  // body string = text/plain (simple request, tanpa preflight); bukan Blob application/json
  assert.equal(typeof b.body, 'string');
  assert.deepEqual(JSON.parse(b.body), { p: '/aplikasi/erp', r: 'www.google.com', u: 'whatsapp' });
  assert.doesNotMatch(b.body, /search|rahasia|erp\+indonesia|harga/);
  assert.ok(Buffer.byteLength(b.body) <= 1024);
});

test('vt.js: tanpa perujuk dan tanpa utm -> r dan u kosong; www.altora.id juga dikirim', () => {
  const { sent } = run('https://www.altora.id/');
  assert.equal(sent.length, 1);
  assert.deepEqual(JSON.parse(sent[0].body), { p: '/', r: '', u: '' });
});

test('vt.js: localhost dan 127.0.0.1 (uji lokal) dikirim', () => {
  assert.equal(run('http://localhost:8788/about').sent.length, 1);
  assert.equal(run('http://127.0.0.1:8788/about').sent.length, 1);
});

test('vt.js: perujuk bukan URL valid tidak membuat skrip error; r kosong', () => {
  const { sent } = run('https://altora.id/contact', { referrer: 'bukan url' });
  assert.equal(sent.length, 1);
  assert.equal(JSON.parse(sent[0].body).r, '');
});

test('vt.js: utm_source sangat panjang dipotong sehingga body tetap <= 1024 byte', () => {
  const { sent } = run('https://altora.id/?utm_source=' + 'a'.repeat(3000));
  assert.equal(sent.length, 1);
  assert.ok(Buffer.byteLength(sent[0].body) <= 1024);
});

test('vt.js: /admin dan /admin/* tidak dikirim', () => {
  for (const p of ['/admin', '/admin/', '/admin/statistik', '/admin/statistik.html', '/ADMIN/meeting', '/admin.html']) {
    assert.equal(run('https://altora.id' + p).sent.length, 0, p);
  }
  // awalan mirip bukan admin
  assert.equal(run('https://altora.id/administrasi-sekolah').sent.length, 1);
});

test('vt.js: navigator.webdriver === true tidak dikirim', () => {
  assert.equal(run('https://altora.id/', { webdriver: true }).sent.length, 0);
});

test('vt.js: host selain altora.id/www/localhost (mis. altora-landing.pages.dev) tidak dikirim', () => {
  for (const h of ['https://altora-landing.pages.dev/', 'https://abc123.altora-landing.pages.dev/about',
    'https://evil-altora.id/', 'https://altora.id.evil.com/']) {
    assert.equal(run(h).sent.length, 0, h);
  }
});

test('vt.js: dikirim setelah load bila halaman belum selesai dimuat, dan hanya sekali', () => {
  const r = run('https://altora.id/about', { readyState: 'interactive' });
  assert.equal(r.sent.length, 0, 'tidak boleh dikirim sebelum load');
  assert.ok(r.listeners.some((l) => l.type === 'load'), 'harus menunggu event load');
  r.fire('load');
  assert.equal(r.sent.length, 1);
  r.fire('load');
  assert.equal(r.sent.length, 1, 'load kedua tidak mengirim lagi');
  assert.deepEqual(JSON.parse(r.sent[0].body), { p: '/about', r: '', u: '' });
});

test('vt.js: tanpa sendBeacon memakai fetch keepalive POST dengan body string', () => {
  const { sent } = run('https://altora.id/aplikasi/erp?utm_source=whatsapp', { beacon: false, referrer: 'https://wa.me/' });
  assert.equal(sent.length, 1);
  const [f] = sent;
  assert.equal(f.via, 'fetch');
  assert.equal(f.url, '/api/vt');
  assert.equal(f.init.method, 'POST');
  assert.equal(f.init.keepalive, true);
  assert.equal(typeof f.init.body, 'string');
  assert.equal(f.init.headers, undefined, 'tanpa header kustom (supaya tidak ada preflight)');
  assert.deepEqual(JSON.parse(f.init.body), { p: '/aplikasi/erp', r: 'wa.me', u: 'whatsapp' });
});

test('vt.js: sendBeacon menolak antre (false) -> fallback fetch satu kali', () => {
  const { sent } = run('https://altora.id/', { beaconOk: false });
  assert.deepEqual(sent.map((s) => s.via), ['beacon', 'fetch']);
});

// ---------- jalur "tidak melempar": statistik tidak boleh merusak halaman ----------
test('vt.js: sendBeacon melempar dan fetch reject -> tidak ada exception maupun unhandled rejection', async () => {
  let r;
  const seen = await unhandledDuring(() => {
    assert.doesNotThrow(() => { r = run('https://altora.id/about', { beaconThrows: true, fetchMode: 'reject' }); });
  });
  assert.deepEqual(r.sent.map((s) => s.via), ['beacon', 'fetch'], 'beacon dicoba, lalu fallback fetch');
  assert.deepEqual(seen, [], 'promise fetch yang reject harus ditangkap');
});

test('vt.js: sendBeacon melempar dan fetch melempar langsung -> tidak ada exception', async () => {
  let r;
  const seen = await unhandledDuring(() => {
    assert.doesNotThrow(() => { r = run('https://altora.id/about', { beaconThrows: true, fetchMode: 'throw' }); });
  });
  assert.deepEqual(r.sent.map((s) => s.via), ['beacon', 'fetch']);
  assert.deepEqual(seen, []);
});

test('vt.js: galat yang sama saat dikirim dari handler load -> handler tidak melempar', async () => {
  for (const fetchMode of ['reject', 'throw']) {
    const r = run('https://altora.id/about', { readyState: 'interactive', beaconThrows: true, fetchMode });
    assert.equal(r.sent.length, 0);
    const seen = await unhandledDuring(() => {
      assert.doesNotThrow(() => r.fire('load'), `fetch ${fetchMode}: exception lolos dari handler load`);
    });
    assert.deepEqual(r.sent.map((s) => s.via), ['beacon', 'fetch'], fetchMode);
    assert.deepEqual(seen, [], fetchMode);
  }
});

// ---------- halaman 404: path tetap dari data-vt-path, bukan URL rusak ----------
test('vt.js: data-vt-path="/404" dikirim sebagai p, bukan path rusak yang diminta', () => {
  const { sent } = run('https://altora.id/aplikasi/salah-ketik?utm_source=wa', { vtPath: '/404', referrer: 'https://wa.me/' });
  assert.equal(sent.length, 1);
  assert.deepEqual(JSON.parse(sent[0].body), { p: '/404', r: 'wa.me', u: 'wa' });
  assert.doesNotMatch(sent[0].body, /salah-ketik/);
});

test('vt.js: data-vt-path yang tidak diawali "/" diabaikan (path asli dipakai)', () => {
  for (const v of ['', '404', 'https://evil.example/x', ' /404']) {
    const { sent } = run('https://altora.id/contact', { vtPath: v });
    assert.equal(sent.length, 1, JSON.stringify(v));
    assert.equal(JSON.parse(sent[0].body).p, '/contact', JSON.stringify(v));
  }
});

test('vt.js: path asli /admin* atau terlalu panjang tetap tidak dikirim walau ada data-vt-path', () => {
  assert.equal(run('https://altora.id/admin/tidak-ada', { vtPath: '/404' }).sent.length, 0);
  assert.equal(run('https://altora.id/' + 'x'.repeat(250), { vtPath: '/404' }).sent.length, 0);
});

test('vt.js: querySelector melempar -> path asli tetap dikirim', () => {
  const { sent } = run('https://altora.id/contact', { qsThrows: true });
  assert.equal(sent.length, 1);
  assert.equal(JSON.parse(sent[0].body).p, '/contact');
});

test('404.html: <main id="main"> membawa data-vt-path="/404", vt.js mengirimnya, dan server mencatatnya apa adanya', async () => {
  const main = read('404.html').match(/<main\b[^>]*>/);
  assert.ok(main, '404.html tanpa <main>');
  assert.match(main[0], /\bid="main"/);
  const v = (main[0].match(/\bdata-vt-path="([^"]*)"/) || [])[1];
  assert.equal(v, '/404', `penanda di 404.html: ${main[0]}`);
  const { sent } = run('https://altora.id/halaman-yang-tidak-ada.html', { vtPath: v });
  assert.equal(JSON.parse(sent[0].body).p, '/404');
  const { cleanPath } = await import('../lib/stats.js');
  assert.equal(cleanPath('/404'), '/404', 'server harus menyimpan /404 apa adanya (titik tetap cleanPath)');
});

test('hanya 404.html yang memakai data-vt-path (halaman lain mencatat path aslinya)', () => {
  const users = htmlFiles().filter((p) => !p.startsWith('dist/') && !p.startsWith('node_modules/') && /data-vt-path=/.test(read(p)));
  assert.deepEqual(users, ['404.html']);
});

// ---------- prerender Chrome: hanya dihitung bila halaman benar-benar ditampilkan ----------
test('vt.js: document.prerendering -> tidak dikirim sampai prerenderingchange, lalu sekali', () => {
  const r = run('https://altora.id/aplikasi/erp', { prerendering: true, readyState: 'complete' });
  assert.equal(r.sent.length, 0, 'halaman prerender (belum dilihat) tidak boleh dihitung');
  assert.ok(r.docListeners.some((l) => l.type === 'prerenderingchange'), 'harus menunggu prerenderingchange di document');
  r.document.prerendering = false;
  r.fireDoc('prerenderingchange');
  assert.equal(r.sent.length, 1, 'dikirim saat halaman diaktifkan');
  assert.deepEqual(JSON.parse(r.sent[0].body), { p: '/aplikasi/erp', r: '', u: '' });
  r.fireDoc('prerenderingchange');
  r.fire('load');
  assert.equal(r.sent.length, 1, 'tetap sekali');
});

test('vt.js: prerender yang diaktifkan sebelum load selesai -> menunggu load', () => {
  const r = run('https://altora.id/about', { prerendering: true, readyState: 'interactive' });
  r.fire('load');                                   // load selama prerender belum boleh mengirim
  assert.equal(r.sent.length, 0);
  r.document.prerendering = false;
  r.fireDoc('prerenderingchange');
  assert.equal(r.sent.length, 0, 'aktif, tetapi halaman belum selesai dimuat');
  r.fire('load');
  assert.equal(r.sent.length, 1);
});

test('vt.js: document.prerendering false -> langsung seperti biasa', () => {
  const r = run('https://altora.id/about', { prerendering: false });
  assert.equal(r.sent.length, 1);
  assert.equal(r.docListeners.length, 0);
});

// ---------- pemasangan di halaman ----------
const VT_TAG = /<script defer(?:="")? src="\/assets\/js\/vt\.js"><\/script>/g;
// Folder yang dilewati scripts/apply_shell.py (bukan halaman publik) ditambah folder tersembunyi/cache.
const SKIP = ['id/', 'admin/', 'leads/', 'outreach/', 'design/', 'partials/', 'ops/', 'dist/', 'node_modules/', 'scripts/'];
const htmlFiles = () => readdirSync(ROOT, { recursive: true })
  .map((p) => p.split('\\').join('/'))
  .filter((p) => p.endsWith('.html') && !p.split('/').some((seg) => seg.startsWith('.')));

test('footer partial memuat vt.js tepat sekali, sebelum </footer>', () => {
  const f = read('partials/footer.html');
  assert.equal((f.match(VT_TAG) || []).length, 1);
  assert.match(f, /<script defer src="\/assets\/js\/vt\.js"><\/script><\/footer>\s*$/);
});

test('semua halaman publik yang memuat footer partial juga memuat vt.js (tepat sekali, di dalam footer)', () => {
  const pages = htmlFiles().filter((p) => !SKIP.some((s) => p.startsWith(s)) && !p.startsWith('google'));
  const withFooter = pages.filter((p) => /<footer class="ft">/.test(read(p)));
  assert.ok(withFooter.length >= 290, `hanya ${withFooter.length} halaman berfooter, pencarian salah?`);
  const missing = [];
  const NO_REF_META = /<meta(?=[^>]*\bname="referrer")(?=[^>]*\bcontent="no-referrer")[^>]*>/i;
  for (const p of withFooter) {
    const s = read(p);
    if (NO_REF_META.test(s)) missing.push(`${p} (meta referrer no-referrer: Origin null = 403)`);
    const n = (s.match(VT_TAG) || []).length;
    const foot = s.match(/<footer class="ft">[\s\S]*?<\/footer>/)[0];
    if (n !== 1 || !VT_TAG.test(foot)) missing.push(`${p} (${n}x)`);
    VT_TAG.lastIndex = 0;
  }
  assert.deepEqual(missing, [], `${missing.length} halaman tanpa vt.js yang benar, mis. ${missing.slice(0, 5).join(', ')}`);
});

test('tidak ada berkas di admin/ yang memuat vt.js', () => {
  const adminFiles = readdirSync(join(ROOT, 'admin'), { recursive: true }).map(String);
  assert.ok(adminFiles.length > 0);
  for (const p of adminFiles) {
    const full = join(ROOT, 'admin', p);
    let s;
    try { s = readFileSync(full, 'utf8'); } catch { continue; }   // folder
    assert.doesNotMatch(s, /vt\.js/, `admin/${p} memuat vt.js`);
  }
});
