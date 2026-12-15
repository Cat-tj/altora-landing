// Tes handler Pages Functions view tracker: POST /api/vt (beacon publik) dan GET /api/admin/stats (agregat admin),
// plus keketatan adaptor tes D1 (jumlah parameter bind harus pas, seperti D1 asli).
// Jalankan: node --test tests/
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { makeD1 } from './d1-sqlite.mjs';
import { ensureSchema } from '../lib/stats.js';
import { onRequest as vt } from '../functions/api/vt.js';
import { onRequest as adminStats } from '../functions/api/admin/stats.js';

// ---------- adaptor D1: jumlah bind harus sama dengan jumlah parameter SQL ----------
const D1_COUNT_ERR = /Wrong number of parameter bindings/;

test('adaptor D1: ?N kurang atau lebih dari nomor tertinggi = error, pas = jalan', async () => {
  const db = makeD1();
  await db.prepare('CREATE TABLE t (a, b, c)').run();
  const ins = db.prepare('INSERT INTO t VALUES (?1, ?2, ?3)');
  await assert.rejects(ins.bind(1, 2).run(), D1_COUNT_ERR);          // kurang: dulu diam-diam NULL
  await assert.rejects(ins.bind(1, 2, 3, 4).run(), D1_COUNT_ERR);    // lebih
  await assert.rejects(ins.run(), D1_COUNT_ERR);                     // tanpa bind sama sekali
  await ins.bind(1, 2, 3).run();
  // ?N boleh berulang dan tidak berurutan: yang dihitung nomor tertinggi
  await db.prepare('INSERT INTO t VALUES (?2, ?1, ?2)').bind('x', 'y').run();
  await assert.rejects(db.prepare('SELECT * FROM t WHERE a = ?3').bind(1).all(), D1_COUNT_ERR);
  const rows = (await db.prepare('SELECT a, b, c FROM t ORDER BY rowid').all()).results;
  assert.deepEqual(rows, [{ a: 1, b: 2, c: 3 }, { a: 'y', b: 'x', c: 'y' }]);
});

test('adaptor D1: ? polos dihitung satu per satu; tanda tanya di dalam literal tidak dihitung', async () => {
  const db = makeD1();
  await db.prepare('CREATE TABLE t (a, b)').run();
  await assert.rejects(db.prepare('INSERT INTO t VALUES (?, ?)').bind(1).run(), D1_COUNT_ERR);
  await assert.rejects(db.prepare('INSERT INTO t VALUES (?, ?)').bind(1, 2, 3).run(), D1_COUNT_ERR);
  await db.prepare('INSERT INTO t VALUES (?, ?)').bind(1, 2).run();
  await db.prepare("INSERT INTO t VALUES ('apa?', ?1)").bind('ya').run();
  await assert.rejects(db.prepare("SELECT * FROM t WHERE a = 'x?'").bind(1).all(), D1_COUNT_ERR);
  assert.equal((await db.prepare("SELECT COUNT(*) AS n FROM t WHERE a = 'apa?'").first('n')), 1);
});

test('adaptor D1: batch dengan satu pernyataan salah jumlah = error dan semua dibatalkan', async () => {
  const db = makeD1();
  await db.prepare('CREATE TABLE t (a)').run();
  await assert.rejects(db.batch([
    db.prepare('INSERT INTO t VALUES (?1)').bind(1),
    db.prepare('INSERT INTO t VALUES (?1)').bind(2, 3),
  ]), D1_COUNT_ERR);
  assert.equal(await db.prepare('SELECT COUNT(*) AS n FROM t').first('n'), 0);
});

// ---------- POST /api/vt ----------
const UA_IPHONE = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Mobile/15E148 Safari/604.1';
const UA_WIN = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36';
const UA_GOOGLEBOT = 'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)';

// Beacon tiruan. body: objek (di-JSON-kan) atau string mentah; origin/ua/ip/cf: null = header atau request.cf tidak ada.
function beacon({
  origin = 'https://altora.id', ua = UA_IPHONE, ip = '203.0.113.7', method = 'POST',
  body = { p: '/aplikasi/erp', r: 'www.google.com', u: '' }, cf = { country: 'ID', city: 'Balikpapan' }, headers = {},
} = {}) {
  const h = { 'content-type': 'text/plain;charset=UTF-8', ...headers };
  if (origin !== null) h.origin = origin;
  if (ua !== null) h['user-agent'] = ua;
  if (ip !== null) h['cf-connecting-ip'] = ip;
  const init = { method, headers: h };
  if (!['GET', 'HEAD'].includes(method)) init.body = typeof body === 'string' ? body : JSON.stringify(body);
  const req = new Request('https://altora.id/api/vt', init);
  if (cf !== null) Object.defineProperty(req, 'cf', { value: cf });
  return req;
}
const hits = async (db) => {
  await ensureSchema(db);
  return (await db.prepare('SELECT path, ref_host, source, utm, country, city, device FROM hits ORDER BY id').all()).results;
};

test('/api/vt: kiriman sah = 204 tanpa body, satu baris dengan sumber, perangkat, negara, kota', async () => {
  const env = { STATS_DB: makeD1() };
  const res = await vt({ request: beacon(), env });
  assert.equal(res.status, 204);
  assert.equal(await res.text(), '');
  assert.equal(res.headers.get('cache-control'), 'no-store');
  assert.deepEqual(await hits(env.STATS_DB), [{
    path: '/aplikasi/erp', ref_host: 'google.com', source: 'google', utm: null, country: 'ID', city: 'Balikpapan', device: 'mobile',
  }]);
});

test('/api/vt: refresh berulang dalam 30 menit = satu baris; IP lain = baris baru; IP tidak tersimpan', async () => {
  const env = { STATS_DB: makeD1() };
  for (let i = 0; i < 5; i++) assert.equal((await vt({ request: beacon(), env })).status, 204);
  assert.equal((await hits(env.STATS_DB)).length, 1);
  await vt({ request: beacon({ ip: '198.51.100.9' }), env });
  assert.equal((await hits(env.STATS_DB)).length, 2);
  const all = JSON.stringify((await env.STATS_DB.prepare('SELECT * FROM hits').all()).results)
    + JSON.stringify((await env.STATS_DB.prepare('SELECT * FROM salts').all()).results);
  assert.ok(!all.includes('203.0.113.7') && !all.includes('198.51.100.9'), 'IP tersimpan');
});

test('/api/vt: Origin asing atau tanpa Origin (curl) = 403, tanpa baris', async () => {
  const env = { STATS_DB: makeD1() };
  for (const origin of ['https://evil.com', null, 'https://altora-landing.pages.dev', 'null', 'https://altora.id.evil.com']) {
    const res = await vt({ request: beacon({ origin }), env });
    assert.equal(res.status, 403, String(origin));
  }
  assert.equal((await hits(env.STATS_DB)).length, 0);
  // origin yang diizinkan lainnya
  for (const origin of ['https://www.altora.id', 'http://localhost:8788', 'http://127.0.0.1:4399']) {
    assert.equal((await vt({ request: beacon({ origin, body: { p: '/o', r: '', u: '' }, ip: origin }), env })).status, 204, origin);
  }
  assert.equal((await hits(env.STATS_DB)).length, 3);
});

test('/api/vt: JSON rusak, body kosong, bukan objek, atau lebih dari 1024 byte = 400, tanpa baris', async () => {
  const env = { STATS_DB: makeD1() };
  const big = JSON.stringify({ p: '/aplikasi/erp', r: '', u: 'x'.repeat(2000) });
  for (const body of ['{"p":"/a"', '', 'null', '[]', '"teks"', '42', big]) {
    const res = await vt({ request: beacon({ body }), env });
    assert.equal(res.status, 400, body.slice(0, 30));
  }
  // Content-Length yang mengaku besar ditolak tanpa membaca body
  assert.equal((await vt({ request: beacon({ headers: { 'content-length': '5000' } }), env })).status, 400);
  // 2000 byte multibita (karakter < 1024, byte > 1024)
  assert.equal((await vt({ request: beacon({ body: { p: '/a', r: '', u: 'é'.repeat(700) } }), env })).status, 400);
  // byte bukan UTF-8 sah
  const bad = new Request('https://altora.id/api/vt', {
    method: 'POST', headers: { origin: 'https://altora.id', 'user-agent': UA_IPHONE },
    body: new Uint8Array([0x7b, 0x22, 0x70, 0x22, 0x3a, 0x22, 0xff, 0xfe, 0x22, 0x7d]), // {"p":"\xff\xfe"}
  });
  assert.equal((await vt({ request: bad, env })).status, 400);
  assert.equal((await hits(env.STATS_DB)).length, 0);
});

test('/api/vt: batas body tepat 1024 byte diterima, 1025 byte ditolak', async () => {
  const env = { STATS_DB: makeD1() };
  const base = JSON.stringify({ p: '/batas', r: '', u: '' });
  const pad = (n) => base + ' '.repeat(n - base.length); // spasi di akhir tetap JSON sah
  assert.equal(new TextEncoder().encode(pad(1024)).length, 1024);
  assert.equal((await vt({ request: beacon({ body: pad(1025) }), env })).status, 400);
  assert.equal((await vt({ request: beacon({ body: pad(1024) }), env })).status, 204);
  assert.deepEqual((await hits(env.STATS_DB)).map((r) => r.path), ['/batas']);
});

test('/api/vt: bot dan pratinjau tautan = 204 tanpa baris', async () => {
  const env = { STATS_DB: makeD1() };
  for (const ua of [
    UA_GOOGLEBOT,
    // Googlebot perender (menjalankan JS)
    'Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.6099.71 Mobile Safari/537.36 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)',
    'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) HeadlessChrome/120.0.0.0 Safari/537.36',
    'facebookexternalhit/1.1 (+http://www.facebook.com/externalhit_uatext.php)',
    'WhatsApp/2.23.20.0 A',
    null, // tanpa User-Agent
  ]) {
    const res = await vt({ request: beacon({ ua }), env });
    assert.equal(res.status, 204, String(ua));
    assert.equal(await res.text(), '');
  }
  assert.equal((await hits(env.STATS_DB)).length, 0);
});

test('/api/vt: path admin, path asing, atau p bukan string = 204 tanpa baris', async () => {
  const env = { STATS_DB: makeD1() };
  for (const p of ['/admin/statistik', '/admin', '/admin/', '/admin.html', '/admin.html/index', '/admin.html/index/index',
    '/Admin.HTML/Index/INDEX', '/admin.html/index/index/index', 'https://evil.com/x', '//evil.com', '', 42, null]) {
    const res = await vt({ request: beacon({ body: { p, r: '', u: '' } }), env });
    assert.equal(res.status, 204, String(p));
  }
  assert.equal((await vt({ request: beacon({ body: { r: '', u: '' } }), env })).status, 204); // tanpa p
  assert.equal((await hits(env.STATS_DB)).length, 0);
});

test('/api/vt: path normal tetap tersimpan dalam bentuk bersih', async () => {
  const env = { STATS_DB: makeD1() };
  for (const p of ['/aplikasi/erp/', '/about.html', '/blog/index.html', '/index.html', '/layanan?utm_source=x#atas', '/']) {
    assert.equal((await vt({ request: beacon({ body: { p, r: '', u: '' } }), env })).status, 204, p);
  }
  assert.deepEqual((await hits(env.STATS_DB)).map((r) => r.path), ['/aplikasi/erp', '/about', '/blog', '/', '/layanan']);
});

test('/api/vt: tanpa binding STATS_DB atau D1 error = 204 (halaman tidak pernah rusak)', async () => {
  const res = await vt({ request: beacon(), env: {} });
  assert.equal(res.status, 204);
  const broken = {
    prepare() { throw new Error('D1_ERROR: database unavailable'); },
    async batch() { throw new Error('D1_ERROR: database unavailable'); },
  };
  const res2 = await vt({ request: beacon(), env: { STATS_DB: broken } });
  assert.equal(res2.status, 204);
});

test('/api/vt: penolakan biasa (bot, path admin termasuk rekayasa, tanpa binding) tidak mencatat log error; D1 error mencatat', async (t) => {
  const logged = t.mock.method(console, 'error', () => {});
  const env = { STATS_DB: makeD1() };
  await vt({ request: beacon({ ua: UA_GOOGLEBOT }), env });
  for (const p of ['/admin/statistik', '/admin', '/admin.html/index', '/admin.html/index/index', 'https://evil.com/x', 42]) {
    await vt({ request: beacon({ body: { p, r: '', u: '' } }), env });
  }
  await vt({ request: beacon(), env: {} });
  assert.equal(logged.mock.callCount(), 0);
  const broken = { prepare() { throw new Error('D1_ERROR: x'); }, async batch() { throw new Error('D1_ERROR: x'); } };
  assert.equal((await vt({ request: beacon(), env: { STATS_DB: broken } })).status, 204);
  assert.equal(logged.mock.callCount(), 1);
});

test('/api/vt: tanpa request.cf dan tanpa CF-Connecting-IP tetap tercatat (negara/kota kosong)', async () => {
  const env = { STATS_DB: makeD1() };
  assert.equal((await vt({ request: beacon({ cf: null, ip: null, ua: UA_WIN }), env })).status, 204);
  assert.deepEqual(await hits(env.STATS_DB), [{
    path: '/aplikasi/erp', ref_host: 'google.com', source: 'google', utm: null, country: null, city: null, device: 'desktop',
  }]);
});

test('/api/vt: utm, perujuk aneh, dan field bukan string dibersihkan', async () => {
  const env = { STATS_DB: makeD1() };
  await vt({ request: beacon({ body: { p: '/a?x=1#h', r: 'https://evil.com/p?q=rahasia', u: 'WhatsApp' } }), env });
  await vt({ request: beacon({ body: { p: '/b.html', r: 12, u: { x: 1 } } }), env });
  assert.deepEqual((await hits(env.STATS_DB)).map(({ path, ref_host, source, utm }) => ({ path, ref_host, source, utm })), [
    { path: '/a', ref_host: null, source: 'whatsapp', utm: 'whatsapp' },
    { path: '/b', ref_host: null, source: 'langsung', utm: null },
  ]);
});

test('/api/vt: metode selain POST = 405', async () => {
  const env = { STATS_DB: makeD1() };
  for (const method of ['GET', 'PUT', 'DELETE', 'OPTIONS']) {
    const res = await vt({ request: beacon({ method }), env });
    assert.equal(res.status, 405, method);
    assert.equal(res.headers.get('allow'), 'POST');
  }
  assert.equal((await hits(env.STATS_DB)).length, 0);
});

test('/api/vt: urutan pemeriksaan metode > Origin > body > bot > path > binding', async () => {
  const env = { STATS_DB: makeD1() };
  assert.equal((await vt({ request: beacon({ method: 'GET', origin: 'https://evil.com' }), env })).status, 405);
  assert.equal((await vt({ request: beacon({ origin: 'https://evil.com', body: '{rusak', ua: UA_GOOGLEBOT }), env })).status, 403);
  assert.equal((await vt({ request: beacon({ body: '{rusak', ua: UA_GOOGLEBOT }), env: {} })).status, 400);
  assert.equal((await hits(env.STATS_DB)).length, 0);
});

// ---------- GET /api/admin/stats ----------
const devEnv = (over = {}) => ({ MEET_DEV_ADMIN: '1', STATS_DB: makeD1(), ...over });
const adminReq = (query = '?days=7', { host = 'http://localhost', method = 'GET', headers = {} } = {}) =>
  new Request(`${host}/api/admin/stats${query}`, { method, headers });
const witaToday = () => new Date(Date.now() + 8 * 3600e3).toISOString().slice(0, 10);
const witaDaysAgo = (n) => new Date(Date.now() + 8 * 3600e3 - n * 864e5).toISOString().slice(0, 10);

test('/api/admin/stats: admin dev localhost = 200, ok, rentang 7 hari WITA, ringkasan lengkap', async () => {
  const res = await adminStats({ request: adminReq('?days=7'), env: devEnv() });
  assert.equal(res.status, 200);
  assert.equal(res.headers.get('cache-control'), 'no-store');
  const b = await res.json();
  assert.equal(b.ok, true);
  assert.equal(b.user, 'dev@localhost');
  assert.equal(b.days, 7);
  assert.equal(b.daily.length, 7);
  assert.deepEqual(b.range, { from: witaDaysAgo(6), to: witaToday() });
  assert.equal(b.daily[0].day, b.range.from);
  assert.equal(b.daily.at(-1).day, b.range.to);
  for (const k of ['totals', 'today', 'daily', 'pages', 'sources', 'refs', 'countries', 'cities', 'devices']) assert.ok(k in b, k);
  // database baru (tabel belum ada) = semua nol, bukan error
  assert.deepEqual(b.totals, { views: 0, visitors: 0 });
  assert.deepEqual(b.today, { views: 0, visitors: 0 });
  assert.deepEqual(b.pages, []);
});

test('/api/admin/stats: tanpa login = 401; dev flag hanya berlaku di localhost', async () => {
  const res = await adminStats({ request: adminReq('?days=7', { host: 'https://altora.id' }), env: devEnv() });
  assert.equal(res.status, 401);
  const b = await res.json();
  assert.equal(b.ok, false);
  assert.ok(!('totals' in b));
  // header Access palsu tanpa konfigurasi Access tetap ditolak
  const res2 = await adminStats({ request: adminReq('?days=7', { host: 'https://altora.id', headers: { 'cf-access-jwt-assertion': 'a.b.c' } }), env: devEnv() });
  assert.equal(res2.status, 401);
  // localhost tanpa flag dev = 401
  const res3 = await adminStats({ request: adminReq('?days=7'), env: { STATS_DB: makeD1() } });
  assert.equal(res3.status, 401);
  // tanpa login, tanpa binding: tetap 401 (tidak membocorkan status binding)
  assert.equal((await adminStats({ request: adminReq('?days=7', { host: 'https://altora.id' }), env: {} })).status, 401);
});

test('/api/admin/stats: tanpa binding STATS_DB = 503 dengan pesan Indonesia', async () => {
  const res = await adminStats({ request: adminReq('?days=7'), env: { MEET_DEV_ADMIN: '1' } });
  assert.equal(res.status, 503);
  assert.deepEqual(await res.json(), { ok: false, error: 'Database statistik belum terhubung.' });
});

test('/api/admin/stats: days 1|7|30|90, nilai lain jatuh ke 7', async () => {
  const env = devEnv();
  const daily = async (q) => (await (await adminStats({ request: adminReq(q), env })).json());
  for (const [q, n] of [['?days=1', 1], ['?days=7', 7], ['?days=30', 30], ['?days=90', 90],
    ['?days=abc', 7], ['', 7], ['?days=', 7], ['?days=0', 7], ['?days=-7', 7], ['?days=365', 7], ['?days=7.0', 7], ['?days=1e1', 7]]) {
    const b = await daily(q);
    assert.equal(b.daily.length, n, q);
    assert.equal(b.days, n, q);
  }
  const one = await daily('?days=1');
  assert.deepEqual(one.range, { from: witaToday(), to: witaToday() }); // days=1 = hari ini saja
});

test('/api/admin/stats: metode selain GET = 405', async () => {
  const res = await adminStats({ request: adminReq('?days=7', { method: 'POST' }), env: devEnv() });
  assert.equal(res.status, 405);
});

test('/api/admin/stats: data dari /api/vt terhitung, tanpa vhash atau data mentah di respons', async () => {
  const env = devEnv();
  await vt({ request: beacon(), env });
  await vt({ request: beacon({ ip: '198.51.100.9', ua: UA_WIN, body: { p: '/', r: '', u: '' } }), env });
  const res = await adminStats({ request: adminReq('?days=1'), env });
  const text = await res.text();
  const b = JSON.parse(text);
  assert.deepEqual(b.totals, { views: 2, visitors: 2 });
  assert.deepEqual(b.today, { views: 2, visitors: 2 });
  const keys = new Set();
  (function walk(v) {
    if (Array.isArray(v)) v.forEach(walk);
    else if (v && typeof v === 'object') for (const [k, x] of Object.entries(v)) { keys.add(k); walk(x); }
  })(b);
  assert.ok(!keys.has('vhash'), 'kunci vhash ada di respons');
  assert.ok(!text.includes('vhash'));
  for (const { vhash } of (await env.STATS_DB.prepare('SELECT vhash FROM hits').all()).results) assert.ok(!text.includes(vhash));
  for (const ip of ['203.0.113.7', '198.51.100.9']) assert.ok(!text.includes(ip));
  assert.ok(!/\b[0-9a-f]{64}\b/.test(text), 'ada nilai mirip hash');
});

test('/api/admin/stats: memanggil prune setiap permintaan (hit > 400 hari dan garam lama dihapus)', async () => {
  const env = devEnv();
  const db = env.STATS_DB;
  await ensureSchema(db);
  const ins = db.prepare(`INSERT INTO hits (ts, day, path, ref_host, source, utm, country, city, device, vhash)
    VALUES (?1, ?2, '/', NULL, 'langsung', NULL, 'ID', NULL, 'desktop', ?3)`);
  await ins.bind(`${witaDaysAgo(401)} 02:00:00`, witaDaysAgo(401), 'lama').run();
  await ins.bind(`${witaDaysAgo(400)} 02:00:00`, witaDaysAgo(400), 'batas').run();
  await db.prepare('INSERT INTO salts (day, salt) VALUES (?1, ?2)').bind(witaDaysAgo(5), 'x').run();
  assert.equal((await adminStats({ request: adminReq('?days=7'), env })).status, 200);
  const left = (await db.prepare('SELECT vhash FROM hits ORDER BY day').all()).results.map((r) => r.vhash);
  assert.deepEqual(left, ['batas']);
  assert.equal(await db.prepare('SELECT COUNT(*) AS n FROM salts').first('n'), 0);
});

test('/api/admin/stats: D1 error saat membaca = 500 JSON berpesan Indonesia, bukan crash', async () => {
  const broken = {
    prepare() { throw new Error('D1_ERROR: database unavailable'); },
    async batch() { throw new Error('D1_ERROR: database unavailable'); },
  };
  const res = await adminStats({ request: adminReq('?days=7'), env: devEnv({ STATS_DB: broken }) });
  assert.equal(res.status, 500);
  const b = await res.json();
  assert.equal(b.ok, false);
  assert.equal(typeof b.error, 'string');
  assert.ok(!b.error.includes('D1_ERROR'), 'pesan internal bocor');
});
