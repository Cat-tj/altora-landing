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
// Mengembalikan daftar kiriman (beacon/fetch) dan fungsi untuk memicu event 'load'.
function run(href, { referrer = '', readyState = 'complete', webdriver = false, beacon = true, beaconOk = true } = {}) {
  const sent = [];
  const listeners = [];
  const u = new URL(href);
  const location = {
    href: u.href, protocol: u.protocol, host: u.host, hostname: u.hostname, port: u.port,
    pathname: u.pathname, search: u.search, hash: u.hash, origin: u.origin,
  };
  const navigator = { webdriver, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) Chrome/140.0 Safari/537.36' };
  if (beacon) navigator.sendBeacon = (url, body) => { sent.push({ via: 'beacon', url, body }); return beaconOk; };
  const fetch = (url, init) => { sent.push({ via: 'fetch', url, init, body: init && init.body }); return Promise.resolve({ status: 204 }); };
  const window = {
    addEventListener: (type, fn, opts) => listeners.push({ type, fn, once: !!(opts && (opts === true || opts.once)) }),
  };
  const document = { referrer, readyState };
  const ctx = { window, location, navigator, document, fetch, URL, URLSearchParams, JSON, Promise, console };
  window.window = window;
  window.location = location;
  window.navigator = navigator;
  window.document = document;
  window.fetch = fetch;
  vm.createContext(ctx);
  vm.runInContext(VT_SRC(), ctx, { filename: 'vt.js' });
  const fire = (type) => {
    for (const l of listeners.filter((x) => x.type === type)) {
      l.fn.call(window, { type });
      if (l.once) listeners.splice(listeners.indexOf(l), 1);
    }
  };
  return { sent, fire, listeners };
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
