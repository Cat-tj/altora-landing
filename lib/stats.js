// Statistik kunjungan altora.id (view tracker): aturan bersama untuk functions/api/vt.js dan functions/api/admin/stats.js.
// Tanpa cookie, tanpa menyimpan IP. Pengunjung unik = sha256(garam_harian | IP | UA): garam acak per hari WITA,
// hanya garam hari ini dan kemarin yang disimpan, jadi vhash di baris lama tidak bisa dikaitkan lagi ke IP.
// Hari dihitung WITA (UTC+8). Dedupe: vhash + path yang sama dalam 1800 detik dicatat sekali. Retensi hits 400 hari:
// hit yang lebih tua dihapus pada hit pertama setiap hari WITA (saat garam hari itu dibuat, sekali per hari) dan setiap
// kali halaman admin dibuka, jadi janji "paling lama 400 hari" di privacy.html berlaku walau admin tidak pernah dibuka.
//
// Database D1 "altora-stats" (binding STATS_DB di proyek Pages altora-landing): 8a3a9f91-b4d7-40c5-9b1a-7ffdff80ad8e
//
// Produksi: SUDAH dipasang 15 Des 2026 (izin user): D1 di atas, binding STATS_DB (Production saja, MEET_DB tetap),
// rate-limit zona altora.id path /api/vt 5 req/10 s per IP -> block 10 s (ruleset http_ratelimit efa730f5...).
// Kill switch: hapus binding STATS_DB; /api/vt tetap 204 tanpa mencatat, halaman admin menampilkan 503.
// Langkah awal (sebagai catatan):
//   1. Buat database D1:   cf d1 create --name altora-stats
//   2. Hubungkan ke Pages: dashboard Cloudflare > Workers & Pages > altora-landing > Settings > Bindings >
//      Add > D1 database, nama variabel STATS_DB -> altora-stats (Production, dan Preview bila perlu),
//      berdampingan dengan MEET_DB.
//   3. Tidak perlu migrasi manual: ensureSchema() menjalankan CREATE TABLE/INDEX IF NOT EXISTS sekali per isolate.
// Uji lokal: npx wrangler pages dev . --d1 STATS_DB=altora-stats-local (data lokal di .wrangler/, tidak di-commit).
import { ymd, nowWita, sha256, TZ_OFFSET_H } from './meeting.js';

export const DEDUPE_SECONDS = 1800;
export const RETENTION_DAYS = 400;
const MAX_RANGE_DAYS = 400;

// hits: satu baris per kunjungan.
//   ts = waktu UTC 'YYYY-MM-DD HH:MM:SS'; day = tanggal WITA 'YYYY-MM-DD'; path = path bersih tanpa query/hash;
//   ref_host = host perujuk saja (tanpa www dan port); source = google|search|whatsapp|sosmed|internal|langsung|lain;
//   utm = utm_source huruf kecil; country/city = request.cf; device = mobile|tablet|desktop;
//   vhash = ID pengunjung harian (tidak bisa dibalik ke IP setelah garamnya dihapus).
// salts: garam acak per hari WITA, hanya hari ini dan kemarin.
// (Tanpa komentar di dalam SQL supaya aman untuk parser D1.)
export const SCHEMA = [
  `CREATE TABLE IF NOT EXISTS hits (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ts TEXT NOT NULL,
    day TEXT NOT NULL,
    path TEXT NOT NULL,
    ref_host TEXT,
    source TEXT NOT NULL,
    utm TEXT,
    country TEXT,
    city TEXT,
    device TEXT,
    vhash TEXT NOT NULL
  )`,
  'CREATE INDEX IF NOT EXISTS hits_day ON hits(day)',
  'CREATE INDEX IF NOT EXISTS hits_dedupe ON hits(vhash, path, ts)',
  `CREATE TABLE IF NOT EXISTS salts (
    day TEXT PRIMARY KEY,
    salt TEXT NOT NULL
  )`,
];

const ready = new WeakSet();
export async function ensureSchema(db) {
  if (ready.has(db)) return;
  await db.batch(SCHEMA.map((sql) => db.prepare(sql)));
  ready.add(db);
}

// ---- bot & perangkat ----
// UA browser sungguhan selalu diawali "Mozilla/" (atau "Opera/" lama); selain itu (curl, WhatsApp, facebookexternalhit,
// python-requests, TelegramBot, ...) dianggap bot. Untuk UA ber-"Mozilla/": pola bot, perayap, headless, pratinjau tautan,
// dan alat audit. "(?<!cu)bot" supaya ponsel merek CUBOT tidak ikut tersaring.
const BOT_RE = new RegExp([
  '(?<!cu)bot', 'crawl', 'spider', 'slurp', 'scrap',
  'headless', 'phantomjs', 'selenium', 'puppeteer', 'playwright', 'webdriver',
  'preview', 'facebookexternalhit', 'facebookcatalog', 'meta-external', 'embedly', 'iframely', 'vkshare',
  'lighthouse', 'page ?speed', 'gtmetrix', 'pingdom', 'uptime',
  'google-(?:inspectiontool|read-aloud|pagerenderer|safety|site-verification)', 'googleother',
  'mediapartners-google', 'apis-google', 'feedfetcher', 'ia_archiver', 'archive\\.org',
  'curl', 'wget', 'python', 'httpclient', 'okhttp', 'go-http', 'axios', 'node-fetch', 'undici', 'libwww', 'java/',
].join('|'), 'i');

export function isBot(ua) {
  if (typeof ua !== 'string' || !ua.trim()) return true;
  if (!/^(?:mozilla|opera)\//i.test(ua.trim())) return true;
  return BOT_RE.test(ua);
}

const DEVICES = ['mobile', 'tablet', 'desktop'];
export function deviceOf(ua) {
  const s = typeof ua === 'string' ? ua : '';
  if (/iPad|Tablet|PlayBook|Kindle|Silk/i.test(s)) return 'tablet';   // iPad memuat "Mobile/", jadi dicek dulu
  if (/Mobi|iPhone|iPod|Windows Phone|BlackBerry|BB10|Opera Mini|IEMobile/i.test(s)) return 'mobile';
  if (/Android/i.test(s)) return 'tablet';                            // Android tanpa "Mobile" = tablet
  return 'desktop';
}

// ---- sumber kunjungan ----
const INTERNAL_HOSTS = ['altora.id', 'altora-landing.pages.dev', 'localhost', '127.0.0.1'];
const SEARCH_HOSTS = [
  'bing.com', 'duckduckgo.com', 'search.yahoo.com', 'yandex.com', 'yandex.ru', 'baidu.com', 'ecosia.org',
  'search.brave.com', 'startpage.com', 'qwant.com', 'naver.com', 'sogou.com', 'so.com', 'petalsearch.com',
  'seznam.cz', 'ask.com', 'search.aol.com',
];
const WHATSAPP_HOSTS = ['wa.me', 'whatsapp.com', 'whatsapp.net', 'l.wl.co', 'com.whatsapp', 'com.whatsapp.w4b'];
const SOSMED_HOSTS = [
  'facebook.com', 'fb.com', 'fb.me', 'messenger.com', 'instagram.com', 't.co', 'twitter.com', 'x.com',
  'linkedin.com', 'lnkd.in', 'tiktok.com', 'youtube.com', 'youtu.be', 'threads.net', 'threads.com',
  'pinterest.com', 'pin.it', 'reddit.com', 't.me', 'telegram.me', 'telegram.org', 'line.me', 'snapchat.com',
  // perujuk aplikasi Android (android-app://<paket>/)
  'com.facebook.katana', 'com.facebook.lite', 'com.facebook.orca', 'com.instagram.android',
  'com.zhiliaoapp.musically', 'com.ss.android.ugc.trill', 'com.linkedin.android', 'com.twitter.android',
  'org.telegram.messenger', 'com.google.android.youtube',
];
const UTM_SOURCES = {
  google: 'google',
  bing: 'search', yahoo: 'search', duckduckgo: 'search', ddg: 'search', yandex: 'search', baidu: 'search',
  ecosia: 'search', brave: 'search',
  whatsapp: 'whatsapp', wa: 'whatsapp',
  facebook: 'sosmed', fb: 'sosmed', meta: 'sosmed', messenger: 'sosmed', instagram: 'sosmed', ig: 'sosmed',
  twitter: 'sosmed', x: 'sosmed', linkedin: 'sosmed', tiktok: 'sosmed', youtube: 'sosmed', yt: 'sosmed',
  threads: 'sosmed', pinterest: 'sosmed', reddit: 'sosmed', telegram: 'sosmed', line: 'sosmed', snapchat: 'sosmed',
};

const inHosts = (host, list) => list.some((d) => host === d || host.endsWith('.' + d));
const isInternalHost = (host) => inHosts(host, INTERNAL_HOSTS);

function hostSource(host) {
  if (isInternalHost(host)) return 'internal';
  if (/(?:^|\.)google(?:\.[a-z]{2,3}){1,2}$/.test(host) || host === 'com.google.android.googlequicksearchbox') return 'google';
  if (inHosts(host, SEARCH_HOSTS)) return 'search';
  if (inHosts(host, WHATSAPP_HOSTS)) return 'whatsapp';
  if (inHosts(host, SOSMED_HOSTS)) return 'sosmed';
  return 'lain';
}

// utm_source (bila ada) menang atas perujuk; utm yang tidak dikenal = 'lain'.
export function sourceOf(refHost, utm) {
  const u = typeof utm === 'string' ? utm.trim().toLowerCase() : '';
  if (u) {
    const byName = UTM_SOURCES[u.split(/[^a-z0-9]+/)[0]];
    if (byName) return byName;
    if (u.includes('.')) {                         // utm berupa host, mis. "wa.me" atau "l.facebook.com"
      const s = hostSource(u.replace(/^www\./, ''));
      if (s !== 'internal') return s;
    }
    return 'lain';
  }
  const h = typeof refHost === 'string' ? refHost.trim().toLowerCase().replace(/:\d+$/, '') : '';
  if (!h) return 'langsung';
  return hostSource(h);
}

// ---- pembersih masukan ----
// Path: harus diawali satu "/", tanpa query/hash, maks 200 karakter, ASCII cetak (pathname browser sudah percent-encoded).
// ".html" dan segmen akhir "index" dibuang, garis miring akhir dibuang (kecuali "/"). /admin dan /admin/* ditolak.
export function cleanPath(p) {
  if (typeof p !== 'string') return null;
  let s = p.split(/[?#]/)[0];
  if (!s || s.length > 200) return null;
  if (s[0] !== '/' || s[1] === '/' || s[1] === '\\') return null;
  if (!/^\/[\x21-\x7e]*$/.test(s)) return null;
  s = s.replace(/\/+$/, '').replace(/\.html$/i, '').replace(/\/index$/i, '').replace(/\/+$/, '') || '/';
  const low = s.toLowerCase();
  if (low === '/admin' || low.startsWith('/admin/')) return null;
  return s;
}

// Host perujuk: huruf kecil, tanpa port, tanpa titik akhir, tanpa awalan "www.". URL utuh atau karakter asing = null.
const LABEL = '[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?';
const HOST_RE = new RegExp(`^${LABEL}(?:\\.${LABEL})*$`);
export function cleanHost(h) {
  if (typeof h !== 'string') return null;
  const m = h.trim().toLowerCase().match(/^([^:]{1,254})(?::\d{1,5})?$/);
  if (!m) return null;
  const s = m[1].replace(/\.$/, '');
  if (!s || s.length > 253 || !HOST_RE.test(s)) return null;
  return s.replace(/^www\.(?=[^.]+\..)/, '');
}

const ORIGINS = ['https://altora.id', 'https://www.altora.id'];
export function allowedOrigin(origin) {
  if (typeof origin !== 'string') return false;
  return ORIGINS.includes(origin) || /^http:\/\/(?:localhost|127\.0\.0\.1):\d{1,5}$/.test(origin);
}

function cleanUtm(u) {
  if (typeof u !== 'string') return null;
  const s = u.trim().toLowerCase().slice(0, 40);
  return /^[a-z0-9][a-z0-9._ +-]*$/.test(s) ? s : null;
}
const cleanCountry = (c) => (typeof c === 'string' && /^[a-z0-9]{2}$/i.test(c.trim()) ? c.trim().toUpperCase() : null);
const cleanCity = (c) => (typeof c === 'string' && c.trim() ? c.trim().slice(0, 80) : null);

// ---- waktu ----
// Tanggal WITA dari epoch ms (eksplisit supaya bisa diuji).
export const witaDay = (ms) => ymd(new Date(ms + TZ_OFFSET_H * 3600e3));
const DAY_RE = /^\d{4}-\d{2}-\d{2}$/;
const addDays = (day, n) => {
  const [y, m, d] = day.split('-').map(Number);
  return ymd(new Date(Date.UTC(y, m - 1, d) + n * 864e5));
};
const utcTs = (ms) => new Date(ms).toISOString().slice(0, 19).replace('T', ' ');

const randomHex = (n) => [...crypto.getRandomValues(new Uint8Array(n))].map((b) => b.toString(16).padStart(2, '0')).join('');

// ---- retensi ----
// Satu sumber batas retensi untuk prune (halaman admin) dan recordHit (hit pertama hari WITA baru):
// hit dengan hari WITA lebih tua dari 400 hari dihapus (tepat 400 hari disimpan); garam lebih tua dari kemarin dihapus.
const retentionStatements = (db, today) => [
  db.prepare('DELETE FROM hits WHERE day < ?1').bind(addDays(today, -RETENTION_DAYS)),
  db.prepare('DELETE FROM salts WHERE day < ?1').bind(addDays(today, -1)),
];

// Garam hari WITA `day`. INSERT OR IGNORE lalu SELECT (satu batch), jadi dua permintaan bersamaan memakai garam yang sama.
// created = garam hari ini baru saja dibuat oleh permintaan ini (hanya satu permintaan per hari WITA).
async function saltFor(db, day) {
  const [ins, sel] = await db.batch([
    db.prepare('INSERT OR IGNORE INTO salts (day, salt) VALUES (?1, ?2)').bind(day, randomHex(16)),
    db.prepare('SELECT salt FROM salts WHERE day = ?1').bind(day),
  ]);
  return { salt: sel.results[0].salt, created: !!(ins.meta && ins.meta.changes) };
}

// ---- pencatatan ----
// Mengembalikan 'saved' atau 'duplicate'. Melempar TypeError bila path tidak boleh dicatat (handler membalas 204).
// Dedupe dan insert dalam satu pernyataan, jadi aman bila dua kiriman yang sama datang bersamaan.
export async function recordHit(db, { path, refHost = null, utm = null, country = null, city = null, device = null, ip = '', ua = '', now = Date.now() } = {}) {
  const p = cleanPath(path);
  if (!p) throw new TypeError('Path tidak dicatat.');
  await ensureSchema(db);
  const host = cleanHost(refHost);
  const u = cleanUtm(utm);
  const day = witaDay(now);
  const { salt, created } = await saltFor(db, day);
  if (created) {
    // Hit pertama hari WITA ini: jalankan retensi sekali per hari (Pages tidak punya cron). Gagal = hit tetap dicatat;
    // dicoba lagi besok atau saat halaman admin dibuka.
    try {
      await db.batch(retentionStatements(db, day));
    } catch (e) {
      console.error('stats: retensi harian gagal', e && e.message);
    }
  }
  const vhash = await sha256(`${salt}|${ip ?? ''}|${ua ?? ''}`);
  const r = await db.prepare(
    `INSERT INTO hits (ts, day, path, ref_host, source, utm, country, city, device, vhash)
     SELECT ?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10
     WHERE NOT EXISTS (SELECT 1 FROM hits WHERE vhash = ?10 AND path = ?3 AND ts > ?11)`
  ).bind(
    utcTs(now), day, p, host, sourceOf(host, u), u, cleanCountry(country), cleanCity(city),
    DEVICES.includes(device) ? device : deviceOf(ua), vhash, utcTs(now - DEDUPE_SECONDS * 1000),
  ).run();
  return r.meta && r.meta.changes ? 'saved' : 'duplicate';
}

// ---- ringkasan (hanya angka agregat; tidak pernah mengembalikan vhash atau baris mentah) ----
const NOT_INTERNAL_SQL = INTERNAL_HOSTS.map((h) => `ref_host <> '${h}' AND ref_host NOT LIKE '%.${h}'`).join(' AND ');

export async function summary(db, { from, to, today = ymd(nowWita()) } = {}) {
  for (const d of [from, to, today]) if (typeof d !== 'string' || !DAY_RE.test(d)) throw new TypeError('Tanggal harus YYYY-MM-DD.');
  if (from > to) throw new RangeError('Tanggal awal setelah tanggal akhir.');
  if (addDays(from, MAX_RANGE_DAYS) <= to) throw new RangeError(`Rentang maksimal ${MAX_RANGE_DAYS} hari.`);
  await ensureSchema(db);
  const R = 'day >= ?1 AND day <= ?2';
  const q = (sql) => db.prepare(sql).bind(from, to);
  const res = await db.batch([
    q(`SELECT COUNT(*) AS views, COUNT(DISTINCT vhash) AS visitors FROM hits WHERE ${R}`),
    db.prepare('SELECT COUNT(*) AS views, COUNT(DISTINCT vhash) AS visitors FROM hits WHERE day = ?1').bind(today),
    q(`SELECT day, COUNT(*) AS views, COUNT(DISTINCT vhash) AS visitors FROM hits WHERE ${R} GROUP BY day`),
    q(`SELECT path, COUNT(*) AS views, COUNT(DISTINCT vhash) AS visitors FROM hits WHERE ${R}
       GROUP BY path ORDER BY views DESC, visitors DESC, path LIMIT 20`),
    q(`SELECT source, COUNT(*) AS views FROM hits WHERE ${R} AND source <> 'internal'
       GROUP BY source ORDER BY views DESC, source`),
    q(`SELECT ref_host AS host, COUNT(*) AS views FROM hits WHERE ${R} AND ref_host IS NOT NULL AND ${NOT_INTERNAL_SQL}
       GROUP BY ref_host ORDER BY views DESC, host LIMIT 10`),
    q(`SELECT country, COUNT(*) AS views FROM hits WHERE ${R} AND country IS NOT NULL
       GROUP BY country ORDER BY views DESC, country`),
    q(`SELECT city, country, COUNT(*) AS views FROM hits WHERE ${R} AND city IS NOT NULL
       GROUP BY city, country ORDER BY views DESC, city LIMIT 10`),
    q(`SELECT device, COUNT(*) AS views FROM hits WHERE ${R} AND device IS NOT NULL
       GROUP BY device ORDER BY views DESC, device`),
  ]);
  const [tot, tod, perDay, pages, sources, refs, countries, cities, devices] = res.map((r) => r.results || []);
  const pair = (row) => ({ views: Number(row && row.views) || 0, visitors: Number(row && row.visitors) || 0 });
  const byDay = new Map(perDay.map((r) => [r.day, r]));
  const daily = [];
  for (let d = from; d <= to; d = addDays(d, 1)) daily.push({ day: d, ...pair(byDay.get(d)) });
  return {
    totals: pair(tot[0]),
    today: pair(tod[0]),
    daily,
    pages: pages.map((r) => ({ path: r.path, views: r.views, visitors: r.visitors })),
    sources: sources.map((r) => ({ source: r.source, views: r.views })),
    refs: refs.map((r) => ({ host: r.host, views: r.views })),
    countries: countries.map((r) => ({ country: r.country, views: r.views })),
    cities: cities.map((r) => ({ city: r.city, country: r.country, views: r.views })),
    devices: devices.map((r) => ({ device: r.device, views: r.views })),
  };
}

// ---- pembersihan (dipanggil saat halaman admin dibuka; recordHit menjalankan retensi yang sama sekali per hari) ----
// Hit dengan hari WITA lebih tua dari 400 hari dihapus (tepat 400 hari disimpan); garam lebih tua dari kemarin dihapus.
export async function prune(db, now = Date.now()) {
  await ensureSchema(db);
  await db.batch(retentionStatements(db, witaDay(now)));
}
