// /api/admin/meet: daftar & kelola booking. Diproteksi Cloudflare Access (altora.id/admin*, altora.id/api/admin*)
// DAN dicek ulang di sini (JWT Access), jadi tetap tertutup bila dibuka lewat *.pages.dev.
import { json, accessUser, slotLabel, TOPICS, ymd, nowWita } from '../../../lib/meeting.js';

const STATUSES = ['pending', 'approved', 'rejected', 'cancelled'];

export async function onRequest({ request, env }) {
  const user = await accessUser(request, env);
  if (!user) return json({ ok: false, error: 'Perlu login admin.' }, 401);
  const db = env.MEET_DB;
  if (!db) return json({ ok: false, error: 'Database belum terhubung.' }, 503);

  if (request.method === 'GET') {
    const url = new URL(request.url);
    const past = url.searchParams.get('past') === '1';
    const today = ymd(nowWita());
    const rows = await db.prepare(
      past
        ? 'SELECT * FROM bookings WHERE slot < ?1 ORDER BY slot DESC LIMIT 200'
        : 'SELECT * FROM bookings WHERE slot >= ?1 ORDER BY slot ASC LIMIT 500'
    ).bind(today).all();
    const blocked = await db.prepare('SELECT date, note FROM blocked_dates WHERE date >= ?1 ORDER BY date').bind(today).all();
    const bookings = (rows.results || []).map((r) => ({ ...r, ip_hash: undefined, when: slotLabel(r.slot), topicLabel: TOPICS[r.topic] || r.topic }));
    return json({ ok: true, user, bookings, blocked: blocked.results || [] });
  }

  if (request.method !== 'POST') return json({ ok: false, error: 'Metode tidak didukung.' }, 405);
  let b;
  try { b = await request.json(); } catch (e) { return json({ ok: false, error: 'Format data tidak valid.' }, 400); }
  const s = (v, n) => (typeof v === 'string' ? v.trim().slice(0, n) : '');

  if (b.action === 'status') {
    const status = s(b.status, 12);
    if (!STATUSES.includes(status)) return json({ ok: false, error: 'Status tidak valid.' }, 400);
    const link = s(b.meet_link, 300);
    if (link && !/^https:\/\//.test(link)) return json({ ok: false, error: 'Link meeting harus diawali https://' }, 400);
    try {
      const r = await db.prepare(`UPDATE bookings SET status = ?1, meet_link = COALESCE(NULLIF(?2,''), meet_link),
          admin_note = COALESCE(NULLIF(?3,''), admin_note), updated_at = datetime('now') WHERE id = ?4`)
        .bind(status, link, s(b.admin_note, 500), Number(b.id) || 0).run();
      if (!r.meta || !r.meta.changes) return json({ ok: false, error: 'Booking tidak ditemukan.' }, 404);
    } catch (e) {
      if (/UNIQUE/i.test(String(e && e.message))) return json({ ok: false, error: 'Slot ini sudah dipegang booking lain yang aktif.' }, 409);
      throw e;
    }
    return json({ ok: true });
  }

  if (b.action === 'block' || b.action === 'unblock') {
    const date = s(b.date, 10);
    if (!/^\d{4}-\d{2}-\d{2}$/.test(date)) return json({ ok: false, error: 'Tanggal tidak valid.' }, 400);
    if (b.action === 'block') await db.prepare('INSERT OR REPLACE INTO blocked_dates (date, note) VALUES (?1, ?2)').bind(date, s(b.note, 120) || 'Kantor tutup').run();
    else await db.prepare('DELETE FROM blocked_dates WHERE date = ?1').bind(date).run();
    return json({ ok: true });
  }

  return json({ ok: false, error: 'Aksi tidak dikenal.' }, 400);
}
