// Logika bersama jadwal meeting (dipakai functions/api/meet/* dan functions/api/admin/meet.js).
// Aturan: slot 60 menit, 09:00–22:00 WITA (slot terakhir 21:00), Senin–Jumat, tanpa tanggal merah & cuti bersama,
// plus tanggal yang ditutup admin (tabel blocked_dates). Booking menunggu persetujuan admin; slot yang menunggu
// atau disetujui tidak bisa dipesan orang lain (indeks unik bookings_slot_aktif).

export const TZ_OFFSET_H = 8;              // WITA = UTC+8
export const FIRST_HOUR = 9;               // slot pertama 09:00
export const LAST_HOUR = 21;               // slot terakhir 21:00 (selesai 22:00)
export const DAYS_AHEAD = 30;              // bisa dipesan sampai 30 hari ke depan
export const LEAD_MINUTES = 180;           // paling cepat 3 jam dari sekarang
export const OFFLINE_CITIES = ['Balikpapan', 'Samarinda'];
export const TOPICS = {
  software: 'Software / aplikasi',
  website: 'Website & SEO',
  hardware: 'CCTV, jaringan & perangkat',
  pengadaan: 'Pengadaan perangkat',
  support: 'IT support',
  lainnya: 'Lainnya',
};
export const WA_ADMIN = '6285190911170';

const HOLIDAY_ICS = 'https://calendar.google.com/calendar/ical/id.indonesian%23holiday%40group.v.calendar.google.com/public/basic.ics';

export const json = (data, status = 200) =>
  Response.json(data, { status, headers: { 'cache-control': 'no-store' } });

const pad = (n) => String(n).padStart(2, '0');
export const ymd = (d) => `${d.getUTCFullYear()}-${pad(d.getUTCMonth() + 1)}-${pad(d.getUTCDate())}`;

// "sekarang" dalam jam dinding WITA, disimpan di objek Date yang dibaca dengan getUTC*
export const nowWita = () => new Date(Date.now() + TZ_OFFSET_H * 3600e3);

// slot 'YYYY-MM-DD HH:00' (WITA) -> epoch ms
export const slotEpoch = (slot) => {
  const [d, t] = slot.split(' ');
  const [y, m, dd] = d.split('-').map(Number);
  return Date.UTC(y, m - 1, dd, Number(t.slice(0, 2)) - TZ_OFFSET_H, 0);
};

// ---- tanggal merah (Google Calendar publik "Hari libur di Indonesia", termasuk cuti bersama) ----
let memo = null; // { at, map }
export async function holidays() {
  if (memo && Date.now() - memo.at < 6 * 3600e3) return memo.map;
  const key = new Request('https://altora.id/__cache/libur-nasional.json');
  const cache = typeof caches !== 'undefined' ? caches.default : null;
  try {
    const hit = cache && (await cache.match(key));
    if (hit) { memo = { at: Date.now(), map: await hit.json() }; return memo.map; }
  } catch (e) {}
  const map = {};
  try {
    const res = await fetch(HOLIDAY_ICS, { cf: { cacheTtl: 43200, cacheEverything: true } });
    if (!res.ok) throw new Error('ics ' + res.status);
    const txt = (await res.text()).replace(/\r?\n[ \t]/g, '');
    for (const ev of txt.split('BEGIN:VEVENT').slice(1)) {
      if (!/DESCRIPTION:Hari libur nasional/.test(ev)) continue;          // lewati "Perayaan" (bukan hari libur)
      const s = ev.match(/DTSTART;VALUE=DATE:(\d{8})/);
      if (!s) continue;
      const e = ev.match(/DTEND;VALUE=DATE:(\d{8})/);
      const name = ((ev.match(/SUMMARY:(.*)/) || [])[1] || 'Libur nasional').replace(/\\,/g, ',').trim();
      const toD = (v) => new Date(Date.UTC(+v.slice(0, 4), +v.slice(4, 6) - 1, +v.slice(6, 8)));
      const start = toD(s[1]);
      const end = e ? toD(e[1]) : new Date(start.getTime() + 864e5);
      for (let d = start; d < end; d = new Date(d.getTime() + 864e5)) map[ymd(d)] = name;
    }
    memo = { at: Date.now(), map };
    try {
      if (cache) await cache.put(key, new Response(JSON.stringify(map), {
        headers: { 'content-type': 'application/json', 'cache-control': 'public, max-age=43200' } }));
    } catch (e) {}
  } catch (e) {
    // kalender tidak bisa diambil: tetap buka hari kerja; admin tetap menyetujui satu per satu
    if (memo) return memo.map;
  }
  return map;
}

// ---- daftar hari & slot ----
export async function schedule(db) {
  const now = nowWita();
  const today = new Date(Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate()));
  const last = new Date(today.getTime() + DAYS_AHEAD * 864e5);
  const [libur, blocked, taken] = await Promise.all([
    holidays(),
    db.prepare('SELECT date, note FROM blocked_dates WHERE date >= ?1 AND date <= ?2').bind(ymd(today), ymd(last)).all(),
    db.prepare("SELECT slot FROM bookings WHERE status IN ('pending','approved') AND slot >= ?1").bind(ymd(today)).all(),
  ]);
  const closedByAdmin = Object.fromEntries((blocked.results || []).map((r) => [r.date, r.note || 'Kantor tutup']));
  const busy = new Set((taken.results || []).map((r) => r.slot));
  const earliest = Date.now() + LEAD_MINUTES * 60e3;
  const days = [];
  for (let d = today; d <= last; d = new Date(d.getTime() + 864e5)) {
    const date = ymd(d);
    const dow = d.getUTCDay();
    let closed = null;
    if (dow === 0 || dow === 6) closed = 'Akhir pekan';
    else if (libur[date]) closed = libur[date];
    else if (closedByAdmin[date]) closed = closedByAdmin[date];
    const slots = [];
    if (!closed) {
      for (let h = FIRST_HOUR; h <= LAST_HOUR; h++) {
        const slot = `${date} ${pad(h)}:00`;
        const past = slotEpoch(slot) < earliest;
        const isBusy = busy.has(slot);
        if (past) continue;
        slots.push({ time: `${pad(h)}:00`, free: !isBusy });
      }
      if (!slots.length) closed = 'Sudah lewat';
    }
    days.push({ date, dow, closed, slots });
  }
  return days;
}

export async function slotOpen(db, slot) {
  if (!/^\d{4}-\d{2}-\d{2} (0[9]|1\d|2[01]):00$/.test(slot)) return 'Jam tidak valid.';
  const date = slot.slice(0, 10);
  const days = await schedule(db);
  const day = days.find((d) => d.date === date);
  if (!day) return `Tanggal harus dalam ${DAYS_AHEAD} hari ke depan.`;
  if (day.closed) return `Tanggal ini tidak tersedia (${day.closed}).`;
  const s = day.slots.find((x) => x.time === slot.slice(11));
  if (!s) return 'Jam ini sudah lewat atau terlalu dekat. Pilih jam lain.';
  if (!s.free) return 'Jam ini baru saja dipesan orang lain. Pilih jam lain.';
  return null;
}

export async function sha256(s) {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('');
}

export function newCode() {
  const abc = '23456789ABCDEFGHJKLMNPQRSTUVWXYZ';
  const r = crypto.getRandomValues(new Uint8Array(5));
  return 'MT-' + [...r].map((b) => abc[b % abc.length]).join('');
}

const HARI = ['Minggu', 'Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu'];
const BULAN = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember'];
export function slotLabel(slot) {
  const [y, m, d] = slot.slice(0, 10).split('-').map(Number);
  const dt = new Date(Date.UTC(y, m - 1, d));
  const h = Number(slot.slice(11, 13));
  return `${HARI[dt.getUTCDay()]}, ${d} ${BULAN[m - 1]} ${y}, ${pad(h)}.00–${pad(h + 1)}.00 WITA`;
}

// ---- Cloudflare Access: verifikasi JWT di header Cf-Access-Jwt-Assertion ----
// Dicek di dalam fungsi juga (bukan hanya di tepi), supaya URL *.pages.dev yang tidak diproteksi Access tetap tertutup.
let certMemo = null;
const b64u = (s) => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/') + '==='.slice((s.length + 3) % 4)), (c) => c.charCodeAt(0));
export async function accessUser(request, env) {
  if (env.MEET_DEV_ADMIN === '1' && new URL(request.url).hostname === 'localhost') return 'dev@localhost';
  const team = env.ACCESS_TEAM_DOMAIN, aud = env.ACCESS_AUD;
  if (!team || !aud) return null;
  const token = request.headers.get('cf-access-jwt-assertion');
  if (!token) return null;
  const [h, p, s] = token.split('.');
  if (!h || !p || !s) return null;
  try {
    const header = JSON.parse(new TextDecoder().decode(b64u(h)));
    const payload = JSON.parse(new TextDecoder().decode(b64u(p)));
    if (!certMemo || Date.now() - certMemo.at > 3600e3) {
      const r = await fetch(`https://${team}/cdn-cgi/access/certs`);
      certMemo = { at: Date.now(), keys: (await r.json()).keys || [] };
    }
    const jwk = certMemo.keys.find((k) => k.kid === header.kid);
    if (!jwk || header.alg !== 'RS256') return null;
    const key = await crypto.subtle.importKey('jwk', jwk, { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['verify']);
    const ok = await crypto.subtle.verify('RSASSA-PKCS1-v1_5', key, b64u(s), new TextEncoder().encode(`${h}.${p}`));
    if (!ok) return null;
    const auds = Array.isArray(payload.aud) ? payload.aud : [payload.aud];
    if (!auds.includes(aud)) return null;
    if (payload.iss !== `https://${team}`) return null;
    if (!payload.exp || payload.exp * 1000 < Date.now()) return null;
    return payload.email || payload.sub || 'admin';
  } catch (e) {
    return null;
  }
}
