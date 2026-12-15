// Tes lib/stats.js: aturan bot, sumber, path, hari WITA, pencatatan + dedupe, ringkasan, pembersihan.
// Jalankan: node --test tests/
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { makeD1 } from './d1-sqlite.mjs';
import {
  SCHEMA, ensureSchema, isBot, deviceOf, sourceOf, cleanPath, cleanHost, allowedOrigin,
  witaDay, recordHit, summary, prune,
} from '../lib/stats.js';

const UA_IPHONE = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Mobile/15E148 Safari/604.1';
const UA_WIN = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36';
const UA_ANDROID_PHONE = 'Mozilla/5.0 (Linux; Android 14; Mobile; rv:121.0) Gecko/121.0 Firefox/121.0';
const UA_ANDROID_PHONE_CHROME = 'Mozilla/5.0 (Linux; Android 14; SM-S918B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36';
const UA_IPAD = 'Mozilla/5.0 (iPad; CPU OS 17_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Mobile/15E148 Safari/604.1';
const UA_ANDROID_TAB = 'Mozilla/5.0 (Linux; Android 13; SM-X700) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36';

const MIN = 60e3;
const DAY = 864e5;
// 15 Des 2026 10:00 WITA = 02:00 UTC
const T0 = Date.UTC(2026, 11, 15, 2, 0);

// ---------- isBot ----------
test('isBot: bot, pratinjau tautan, headless, alat baris perintah, UA kosong', () => {
  for (const ua of [
    'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)',
    'facebookexternalhit/1.1',
    'WhatsApp/2.23.20.0 A',
    'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 HeadlessChrome/120.0',
    'curl/8.4.0',
    '',
    // tambahan: Googlebot perender (menjalankan JS), pratinjau tautan lain, perayap AI, audit
    'Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.6099.71 Mobile Safari/537.36 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)',
    'Mozilla/5.0 (compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)',
    'TelegramBot (like TwitterBot)',
    'Slackbot-LinkExpanding 1.0 (+https://api.slack.com/robots)',
    'Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; GPTBot/1.2; +https://openai.com/gptbot)',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Chrome-Lighthouse',
    'python-requests/2.31.0',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 SkypeUriPreview Preview/0.5',
  ]) {
    assert.equal(isBot(ua), true, ua);
  }
  assert.equal(isBot(null), true);
  assert.equal(isBot(undefined), true);
});

test('isBot: browser biasa dan peramban dalam aplikasi bukan bot', () => {
  for (const ua of [
    UA_IPHONE,
    UA_WIN,
    UA_ANDROID_PHONE_CHROME,
    UA_IPAD,
    // peramban dalam aplikasi Facebook/Instagram/LinkedIn: manusia, bukan pratinjau
    'Mozilla/5.0 (iPhone; CPU iPhone OS 17_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 [FBAN/FBIOS;FBAV/440.0.0.0;FBBV/1;FBDV/iPhone15,2;FBMD/iPhone;FBSN/iOS;FBSV/17.1;FBSS/3;FBCR/;FBID/phone;FBLC/id_ID;FBOP/5]',
    'Mozilla/5.0 (Linux; Android 14; SM-S918B Build/UP1A; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/120.0.0.0 Mobile Safari/537.36 Instagram 310.0.0.0 Android',
    'Mozilla/5.0 (iPhone; CPU iPhone OS 17_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 [LinkedInApp]/9.29',
    // ponsel merek Cubot: "CUBOT" memuat "bot" tetapi manusia
    'Mozilla/5.0 (Linux; Android 11; CUBOT X50) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36',
  ]) {
    assert.equal(isBot(ua), false, ua);
  }
});

// ---------- deviceOf ----------
test('deviceOf: HP, tablet, desktop', () => {
  assert.equal(deviceOf(UA_IPHONE), 'mobile');
  assert.equal(deviceOf('Android 14; Mobile'), 'mobile');
  assert.equal(deviceOf(UA_ANDROID_PHONE), 'mobile');
  assert.equal(deviceOf(UA_ANDROID_PHONE_CHROME), 'mobile');
  assert.equal(deviceOf(UA_IPAD), 'tablet');
  assert.equal(deviceOf(UA_ANDROID_TAB), 'tablet');
  assert.equal(deviceOf(UA_WIN), 'desktop');
  assert.equal(deviceOf(''), 'desktop');
});

// ---------- sourceOf ----------
test('sourceOf: kategori dari host perujuk', () => {
  assert.equal(sourceOf(null, null), 'langsung');
  assert.equal(sourceOf('', ''), 'langsung');
  assert.equal(sourceOf('www.google.co.id', null), 'google');
  assert.equal(sourceOf('google.com', null), 'google');
  assert.equal(sourceOf('www.bing.com', null), 'search');
  assert.equal(sourceOf('duckduckgo.com', null), 'search');
  assert.equal(sourceOf('wa.me', null), 'whatsapp');
  assert.equal(sourceOf('web.whatsapp.com', null), 'whatsapp');
  for (const h of ['l.facebook.com', 'lm.facebook.com', 'www.instagram.com', 't.co', 'www.linkedin.com', 'www.tiktok.com', 'www.youtube.com']) {
    assert.equal(sourceOf(h, null), 'sosmed', h);
  }
  assert.equal(sourceOf('altora.id', null), 'internal');
  assert.equal(sourceOf('www.altora.id', null), 'internal');
  assert.equal(sourceOf('kompas.com', null), 'lain');
  // bukan google: domain yang hanya memuat kata google
  assert.equal(sourceOf('notgoogle.com', null), 'lain');
});

test('sourceOf: utm_source menang atas perujuk', () => {
  assert.equal(sourceOf(null, 'whatsapp'), 'whatsapp');
  assert.equal(sourceOf('kompas.com', 'instagram'), 'sosmed');
  assert.equal(sourceOf(null, 'newsletter'), 'lain');
  assert.equal(sourceOf(null, 'Google'), 'google');
  assert.equal(sourceOf('altora.id', 'wa_blast'), 'whatsapp');
});

// ---------- cleanPath / cleanHost / allowedOrigin ----------
test('cleanPath: buang query/hash/.html/garis miring akhir, tolak admin dan URL asing', () => {
  assert.equal(cleanPath('/aplikasi/erp?x=1#a'), '/aplikasi/erp');
  assert.equal(cleanPath('/about.html'), '/about');
  assert.equal(cleanPath('/index.html'), '/');
  assert.equal(cleanPath('/blog/index.html'), '/blog');
  assert.equal(cleanPath('/beranda/'), '/beranda');
  assert.equal(cleanPath('/index/'), '/');
  assert.equal(cleanPath('/blog/index/'), '/blog');
  assert.equal(cleanPath('/admin/index.html'), null);
  assert.equal(cleanPath('/'), '/');
  assert.equal(cleanPath('https://evil.com/x'), null);
  assert.equal(cleanPath('//evil.com/x'), null);
  assert.equal(cleanPath('/admin'), null);
  assert.equal(cleanPath('/admin/statistik'), null);
  assert.equal(cleanPath('/admin/'), null);
  assert.equal(cleanPath('/admin.html'), null);
  assert.equal(cleanPath('/administrasi'), '/administrasi');
  assert.equal(cleanPath('/' + 'a'.repeat(200)), null); // 201 karakter
  assert.equal(cleanPath('/' + 'a'.repeat(199)), '/' + 'a'.repeat(199)); // 200 karakter
  assert.equal(cleanPath('/a b'), null);
  assert.equal(cleanPath(''), null);
  assert.equal(cleanPath(123), null);
  assert.equal(cleanPath(null), null);
});

test('cleanHost: hanya nama host, huruf kecil, tanpa port dan www', () => {
  assert.equal(cleanHost('www.Google.co.id'), 'google.co.id');
  assert.equal(cleanHost('localhost:8788'), 'localhost');
  assert.equal(cleanHost('l.facebook.com'), 'l.facebook.com');
  assert.equal(cleanHost('https://evil.com/path?q=1'), null);
  assert.equal(cleanHost('evil.com/path'), null);
  assert.equal(cleanHost(''), null);
  assert.equal(cleanHost(null), null);
  assert.equal(cleanHost(42), null);
  assert.equal(cleanHost('a'.repeat(260) + '.com'), null);
});

test('allowedOrigin: hanya altora.id, www.altora.id, localhost/127.0.0.1 berport', () => {
  for (const o of ['https://altora.id', 'https://www.altora.id', 'http://localhost:8788', 'http://127.0.0.1:4399']) {
    assert.equal(allowedOrigin(o), true, o);
  }
  for (const o of ['https://altora-landing.pages.dev', 'https://evil.com', null, '', 'http://altora.id', 'https://altora.id.evil.com', 'http://localhost.evil.com:80']) {
    assert.equal(allowedOrigin(o), false, String(o));
  }
});

// ---------- witaDay ----------
test('witaDay: pergantian hari pukul 00.00 WITA', () => {
  assert.equal(witaDay(Date.UTC(2026, 11, 15, 15, 59)), '2026-12-15'); // 23.59 WITA
  assert.equal(witaDay(Date.UTC(2026, 11, 15, 16, 0)), '2026-12-16');  // 00.00 WITA
});

// ---------- schema ----------
test('ensureSchema: membuat tabel sekali per objek db', async () => {
  assert.ok(Array.isArray(SCHEMA) && SCHEMA.every((s) => typeof s === 'string'));
  const db = makeD1();
  let batches = 0;
  const orig = db.batch;
  db.batch = (stmts) => { batches++; return orig(stmts); };
  await ensureSchema(db);
  await ensureSchema(db);
  assert.equal(batches, 1);
  const tables = (await db.prepare("SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name").all()).results.map((r) => r.name);
  assert.ok(tables.includes('hits') && tables.includes('salts'));
  const idx = (await db.prepare("SELECT sql FROM sqlite_master WHERE type = 'index' AND tbl_name = 'hits'").all()).results.map((r) => r.sql.replace(/\s+/g, ''));
  assert.ok(idx.some((s) => s.endsWith('(day)')), 'index (day)');
  assert.ok(idx.some((s) => s.endsWith('(vhash,path,ts)')), 'index (vhash, path, ts)');
});

// ---------- recordHit ----------
const hit = (over = {}) => ({
  path: '/aplikasi/erp', refHost: 'www.google.com', utm: null, country: 'ID', city: 'Balikpapan',
  device: 'mobile', ip: '203.0.113.7', ua: UA_IPHONE, now: T0, ...over,
});
const count = async (db) => (await db.prepare('SELECT COUNT(*) AS n FROM hits').first()).n;

test('recordHit: simpan, dedupe 30 menit per pengunjung+path', async () => {
  const db = makeD1();
  assert.equal(await recordHit(db, hit()), 'saved');
  assert.equal(await recordHit(db, hit({ now: T0 + 29 * MIN })), 'duplicate');
  assert.equal(await count(db), 1);
  assert.equal(await recordHit(db, hit({ now: T0 + 31 * MIN })), 'saved');
  assert.equal(await recordHit(db, hit({ now: T0 + 31 * MIN, path: '/about' })), 'saved');
  // pengunjung lain di path yang sama tidak terhalang dedupe
  assert.equal(await recordHit(db, hit({ now: T0 + 31 * MIN, ip: '198.51.100.9' })), 'saved');
  assert.equal(await count(db), 4);
});

test('recordHit: kolom hits persis, IP tidak tersimpan, isi baris benar', async () => {
  const db = makeD1();
  await recordHit(db, hit({ path: '/aplikasi/erp.html', refHost: 'www.Google.com', utm: null }));
  const cols = (await db.prepare('PRAGMA table_info(hits)').all()).results.map((r) => r.name);
  assert.deepEqual(cols, ['id', 'ts', 'day', 'path', 'ref_host', 'source', 'utm', 'country', 'city', 'device', 'vhash']);
  const rows = (await db.prepare('SELECT * FROM hits').all()).results;
  assert.equal(rows.length, 1);
  const r = rows[0];
  assert.equal(r.ts, '2026-12-15 02:00:00');
  assert.equal(r.day, '2026-12-15');
  assert.equal(r.path, '/aplikasi/erp');
  assert.equal(r.ref_host, 'google.com');
  assert.equal(r.source, 'google');
  assert.equal(r.utm, null);
  assert.equal(r.country, 'ID');
  assert.equal(r.city, 'Balikpapan');
  assert.equal(r.device, 'mobile');
  assert.match(r.vhash, /^[0-9a-f]{64}$/);
  for (const table of ['hits', 'salts']) {
    for (const row of (await db.prepare(`SELECT * FROM ${table}`).all()).results) {
      for (const v of Object.values(row)) assert.ok(!String(v).includes('203.0.113.7'), `${table} memuat IP`);
    }
  }
});

test('recordHit: utm menang, perujuk URL utuh tidak disimpan, path admin ditolak', async () => {
  const db = makeD1();
  await recordHit(db, hit({ refHost: 'kompas.com', utm: ' Instagram ' }));
  await recordHit(db, hit({ path: '/x', refHost: 'https://evil.com/p?q=rahasia', utm: '' }));
  const rows = (await db.prepare('SELECT path, ref_host, source, utm FROM hits ORDER BY id').all()).results;
  assert.deepEqual(rows, [
    { path: '/aplikasi/erp', ref_host: 'kompas.com', source: 'sosmed', utm: 'instagram' },
    { path: '/x', ref_host: null, source: 'langsung', utm: null },
  ]);
  await assert.rejects(recordHit(db, hit({ path: '/admin/statistik' })));
  await assert.rejects(recordHit(db, hit({ path: 'https://evil.com/' })));
  assert.equal(await count(db), 2);
});

test('recordHit: hari WITA berikutnya = garam baru, vhash berbeda, dihitung lagi', async () => {
  const db = makeD1();
  const a = Date.UTC(2026, 11, 15, 15, 59); // 23.59 WITA
  const b = Date.UTC(2026, 11, 15, 16, 0);  // 00.00 WITA esoknya, 1 menit kemudian
  assert.equal(await recordHit(db, hit({ now: a })), 'saved');
  assert.equal(await recordHit(db, hit({ now: b })), 'saved');
  const rows = (await db.prepare('SELECT day, vhash FROM hits ORDER BY id').all()).results;
  assert.deepEqual(rows.map((r) => r.day), ['2026-12-15', '2026-12-16']);
  assert.notEqual(rows[0].vhash, rows[1].vhash);
});

test('recordHit: hanya garam hari ini dan kemarin yang disimpan', async () => {
  const db = makeD1();
  for (let i = 3; i >= 0; i--) await recordHit(db, hit({ now: T0 - i * DAY }));
  const days = (await db.prepare('SELECT day FROM salts ORDER BY day').all()).results.map((r) => r.day);
  assert.deepEqual(days, ['2026-12-14', '2026-12-15']);
  // hari yang sama memakai garam yang sama: vhash stabil sepanjang hari
  const v = (await db.prepare("SELECT DISTINCT vhash FROM hits WHERE day = '2026-12-15'").all()).results;
  assert.equal(v.length, 1);
});

// ---------- summary ----------
const A = { ip: '203.0.113.1', ua: UA_IPHONE, device: 'mobile', country: 'ID', city: 'Balikpapan' };
const B = { ip: '203.0.113.2', ua: UA_WIN, device: 'desktop', country: 'ID', city: 'Samarinda' };
const C = { ip: '203.0.113.3', ua: UA_ANDROID_PHONE_CHROME, device: 'mobile', country: 'SG', city: 'Singapore' };
const D = { ip: '203.0.113.4', ua: UA_IPAD, device: 'tablet', country: 'ID', city: 'Jakarta' };
const at = (y, m, d, hWita, min = 0) => Date.UTC(y, m - 1, d, hWita - 8, min);

async function seed(db) {
  const rec = (who, path, refHost, utm, now) => recordHit(db, { ...who, path, refHost, utm, now });
  // 1 Des (di luar rentang)
  await rec(A, '/', 'www.google.com', null, at(2026, 12, 1, 9));
  // 10 Des: 3 kunjungan, 2 pengunjung
  await rec(A, '/', 'www.google.com', null, at(2026, 12, 10, 9));
  await rec(A, '/about', null, null, at(2026, 12, 10, 9, 5));
  await rec(B, '/', 'wa.me', null, at(2026, 12, 10, 14));
  // 12 Des: 4 kunjungan, 3 pengunjung (+1 duplikat yang tidak dihitung)
  await rec(A, '/', 'altora.id', null, at(2026, 12, 12, 8));
  await rec(C, '/aplikasi/erp', 'l.facebook.com', null, at(2026, 12, 12, 10));
  await rec(C, '/', null, 'whatsapp', at(2026, 12, 12, 10, 2));
  await rec(C, '/', null, 'whatsapp', at(2026, 12, 12, 10, 20)); // duplikat
  await rec(D, '/aplikasi/erp', 'kompas.com', null, at(2026, 12, 12, 20));
  // 15 Des (hari ini): 3 kunjungan, 2 pengunjung
  await rec(A, '/', 'www.google.co.id', null, at(2026, 12, 15, 7));
  await rec(A, '/aplikasi/erp', 'www.altora.id', null, at(2026, 12, 15, 7, 1));
  await rec(B, '/', null, null, at(2026, 12, 15, 9));
}

test('summary: total, harian kontinu, halaman, sumber, perujuk, lokasi, perangkat', async () => {
  const db = makeD1();
  await seed(db);
  const s = await summary(db, { from: '2026-12-09', to: '2026-12-15', today: '2026-12-15' });
  assert.deepEqual(s.totals, { views: 10, visitors: 7 });
  assert.deepEqual(s.today, { views: 3, visitors: 2 });
  assert.deepEqual(s.daily, [
    { day: '2026-12-09', views: 0, visitors: 0 },
    { day: '2026-12-10', views: 3, visitors: 2 },
    { day: '2026-12-11', views: 0, visitors: 0 },
    { day: '2026-12-12', views: 4, visitors: 3 },
    { day: '2026-12-13', views: 0, visitors: 0 },
    { day: '2026-12-14', views: 0, visitors: 0 },
    { day: '2026-12-15', views: 3, visitors: 2 },
  ]);
  assert.equal(s.daily.reduce((n, d) => n + d.views, 0), s.totals.views);
  assert.equal(s.daily.reduce((n, d) => n + d.visitors, 0), s.totals.visitors);
  assert.deepEqual(s.pages, [
    { path: '/', views: 6, visitors: 6 },
    { path: '/aplikasi/erp', views: 3, visitors: 3 },
    { path: '/about', views: 1, visitors: 1 },
  ]);
  assert.deepEqual(s.sources, [
    { source: 'google', views: 2 },
    { source: 'langsung', views: 2 },
    { source: 'whatsapp', views: 2 },
    { source: 'lain', views: 1 },
    { source: 'sosmed', views: 1 },
  ]);
  assert.ok(!s.sources.some((x) => x.source === 'internal'));
  assert.deepEqual(s.refs, [
    { host: 'google.co.id', views: 1 },
    { host: 'google.com', views: 1 },
    { host: 'kompas.com', views: 1 },
    { host: 'l.facebook.com', views: 1 },
    { host: 'wa.me', views: 1 },
  ]);
  assert.deepEqual(s.countries, [{ country: 'ID', views: 8 }, { country: 'SG', views: 2 }]);
  assert.deepEqual(s.cities, [
    { city: 'Balikpapan', country: 'ID', views: 5 },
    { city: 'Samarinda', country: 'ID', views: 2 },
    { city: 'Singapore', country: 'SG', views: 2 },
    { city: 'Jakarta', country: 'ID', views: 1 },
  ]);
  assert.deepEqual(s.devices, [
    { device: 'mobile', views: 7 },
    { device: 'desktop', views: 2 },
    { device: 'tablet', views: 1 },
  ]);
  assert.ok(!JSON.stringify(s).includes('vhash'));
});

test('summary: batas 20 halaman, 10 perujuk, 10 kota', async () => {
  const db = makeD1();
  for (let i = 0; i < 25; i++) {
    await recordHit(db, { ...A, ip: `198.51.100.${i}`, city: `Kota${String(i).padStart(2, '0')}`, path: `/p${i}`, refHost: `situs${i}.com`, utm: null, now: T0 });
  }
  const s = await summary(db, { from: '2026-12-15', to: '2026-12-15', today: '2026-12-15' });
  assert.equal(s.pages.length, 20);
  assert.equal(s.refs.length, 10);
  assert.equal(s.cities.length, 10);
});

test('summary: db kosong (tabel belum ada) = nol, harian penuh nol', async () => {
  const db = makeD1();
  const s = await summary(db, { from: '2026-12-09', to: '2026-12-15', today: '2026-12-15' });
  assert.deepEqual(s.totals, { views: 0, visitors: 0 });
  assert.deepEqual(s.today, { views: 0, visitors: 0 });
  assert.equal(s.daily.length, 7);
  assert.ok(s.daily.every((d) => d.views === 0 && d.visitors === 0));
  assert.deepEqual(s.daily.map((d) => d.day)[0], '2026-12-09');
  for (const k of ['pages', 'sources', 'refs', 'countries', 'cities', 'devices']) assert.deepEqual(s[k], [], k);
});

// ---------- prune ----------
test('prune: hapus hit lebih tua dari 400 hari, simpan yang tepat 400 hari, hapus garam lama', async () => {
  const db = makeD1();
  await ensureSchema(db);
  const ins = db.prepare(`INSERT INTO hits (ts, day, path, ref_host, source, utm, country, city, device, vhash)
    VALUES (?1, ?2, '/', NULL, 'langsung', NULL, 'ID', NULL, 'desktop', ?3)`);
  // hari ini 15 Des 2026 WITA; 400 hari sebelumnya = 10 Nov 2025
  await ins.bind('2025-11-09 02:00:00', '2025-11-09', 'h401').run();
  await ins.bind('2025-11-10 02:00:00', '2025-11-10', 'h400').run();
  await ins.bind('2026-12-15 02:00:00', '2026-12-15', 'h0').run();
  await db.prepare("INSERT INTO salts (day, salt) VALUES ('2026-12-10', 'x'), ('2026-12-14', 'y'), ('2026-12-15', 'z')").run();
  await prune(db, T0);
  const left = (await db.prepare('SELECT vhash FROM hits ORDER BY day').all()).results.map((r) => r.vhash);
  assert.deepEqual(left, ['h400', 'h0']);
  const salts = (await db.prepare('SELECT day FROM salts ORDER BY day').all()).results.map((r) => r.day);
  assert.deepEqual(salts, ['2026-12-14', '2026-12-15']);
});

// ---------- retensi otomatis di recordHit (tanpa menunggu halaman admin dibuka) ----------
// Pembungkus adaptor yang mencatat setiap SQL yang benar-benar dijalankan (run/all/first dan isi batch).
// failOn: regex; batch yang memuat SQL cocok dilempar D1_ERROR (simulasi D1 gagal).
function spyD1(db, { failOn = null } = {}) {
  const ran = [];
  const wrap = (st) => ({
    ...st,
    bind: (...a) => wrap(st.bind(...a)),
    run: () => { ran.push(st.sql); return st.run(); },
    all: () => { ran.push(st.sql); return st.all(); },
    first: (c) => { ran.push(st.sql); return st.first(c); },
  });
  const spy = {
    prepare: (sql) => wrap(db.prepare(sql)),
    async batch(stmts) {
      ran.push(...stmts.map((s) => s.sql));
      if (failOn && stmts.some((s) => failOn.test(s.sql))) throw new Error('D1_ERROR: simulasi gagal');
      return db.batch(stmts);
    },
  };
  return { ran, db: spy };
}
const hitDeletes = (ran) => ran.filter((sql) => /^DELETE FROM hits\b/.test(sql.trim())).length;

test('recordHit: hit pertama hari WITA baru menghapus hit > 400 hari, yang tepat 400 hari tetap, garam lama dibuang', async () => {
  const raw = makeD1();
  await ensureSchema(raw);
  const ins = raw.prepare(`INSERT INTO hits (ts, day, path, ref_host, source, utm, country, city, device, vhash)
    VALUES (?1, ?2, '/', NULL, 'langsung', NULL, 'ID', NULL, 'desktop', ?3)`);
  // hari ini 15 Des 2026 WITA; 400 hari sebelumnya = 10 Nov 2025 (batas sama dengan prune)
  await ins.bind('2025-11-08 02:00:00', '2025-11-08', 'h402').run();
  await ins.bind('2025-11-09 15:59:59', '2025-11-09', 'h401').run();
  await ins.bind('2025-11-10 02:00:00', '2025-11-10', 'h400').run();
  await ins.bind('2026-12-14 02:00:00', '2026-12-14', 'h1').run();
  await raw.prepare("INSERT INTO salts (day, salt) VALUES ('2026-12-10', 'x'), ('2026-12-14', 'y')").run();
  assert.equal(await recordHit(raw, hit()), 'saved');
  const left = (await raw.prepare('SELECT vhash FROM hits ORDER BY day, id').all()).results.map((r) => r.vhash);
  assert.equal(left.length, 3);
  assert.deepEqual(left.slice(0, 2), ['h400', 'h1']);
  const salts = (await raw.prepare('SELECT day FROM salts ORDER BY day').all()).results.map((r) => r.day);
  assert.deepEqual(salts, ['2026-12-14', '2026-12-15']);
});

test('recordHit: retensi hanya sekali per hari WITA (bukan setiap hit), lalu lagi pada hari berikutnya', async () => {
  const { ran, db } = spyD1(makeD1());
  assert.equal(await recordHit(db, hit()), 'saved');
  assert.equal(hitDeletes(ran), 1, 'hit pertama hari ini menjalankan retensi');
  assert.equal(await recordHit(db, hit({ now: T0 + 5 * MIN })), 'duplicate');
  assert.equal(await recordHit(db, hit({ now: T0 + 6 * MIN, ip: '198.51.100.9' })), 'saved');
  assert.equal(await recordHit(db, hit({ now: T0 + 10 * 60 * MIN, path: '/about' })), 'saved');
  assert.equal(hitDeletes(ran), 1, 'hit lain di hari yang sama tidak menjalankan retensi lagi');
  assert.equal(await recordHit(db, hit({ now: T0 + DAY })), 'saved');
  assert.equal(hitDeletes(ran), 2, 'hari WITA berikutnya menjalankan retensi sekali lagi');
});

test('recordHit: retensi gagal (D1 error) -> hit tetap tersimpan', async () => {
  const raw = makeD1();
  const { ran, db } = spyD1(raw, { failOn: /^DELETE FROM hits\b/ });
  const origError = console.error;
  const logged = [];
  console.error = (...a) => logged.push(a.join(' '));
  try {
    assert.equal(await recordHit(db, hit()), 'saved');
  } finally {
    console.error = origError;
  }
  assert.equal(hitDeletes(ran), 1, 'retensi dicoba');
  assert.equal(await count(raw), 1, 'hit tersimpan walau retensi gagal');
  assert.equal(await recordHit(db, hit({ now: T0 + 31 * MIN })), 'saved');
  assert.equal(hitDeletes(ran), 1, 'tidak diulang di setiap hit hari yang sama');
  assert.ok(logged.some((l) => /retensi/i.test(l)), 'kegagalan dicatat di log');
});
