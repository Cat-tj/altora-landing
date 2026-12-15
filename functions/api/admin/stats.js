// /api/admin/stats: ringkasan statistik kunjungan untuk admin/statistik.html. Lapisan tipis di atas lib/stats.js.
// Diproteksi Cloudflare Access (altora.id/api/admin*) DAN dicek ulang di sini lewat accessUser, jadi tetap tertutup
// bila dibuka lewat *.pages.dev. Hanya angka agregat: tanpa vhash, tanpa baris mentah.
// GET ?days=1|7|30|90 (lain -> 7; 1 = hari ini saja), rentang dihitung per tanggal WITA.
// Pembersihan retensi (prune) dijalankan setiap permintaan karena Pages tidak punya cron.
import { json, accessUser } from '../../../lib/meeting.js';
import { summary, prune, witaDay } from '../../../lib/stats.js';

const PERIODS = { 1: 1, 7: 7, 30: 30, 90: 90 };
const DEFAULT_DAYS = 7;

export async function onRequest({ request, env }) {
  const user = await accessUser(request, env);
  if (!user) return json({ ok: false, error: 'Perlu login admin.' }, 401);
  if (request.method !== 'GET') return json({ ok: false, error: 'Metode tidak didukung.' }, 405);
  const db = env.STATS_DB;
  if (!db) return json({ ok: false, error: 'Database statistik belum terhubung.' }, 503);

  const raw = new URL(request.url).searchParams.get('days');
  const days = Object.hasOwn(PERIODS, raw) ? PERIODS[raw] : DEFAULT_DAYS;
  const now = Date.now();
  const to = witaDay(now);
  const from = witaDay(now - (days - 1) * 864e5);

  try {
    await prune(db, now);
  } catch (e) {
    // retensi gagal sekali tidak boleh menutup halaman statistik; dicoba lagi pada permintaan berikutnya
    console.error('stats: prune gagal', e && e.message);
  }
  try {
    const s = await summary(db, { from, to, today: to });
    return json({ ok: true, user, days, range: { from, to }, ...s });
  } catch (e) {
    console.error('stats: ringkasan gagal', e && e.message);
    return json({ ok: false, error: 'Gagal membaca statistik. Coba lagi.' }, 500);
  }
}
