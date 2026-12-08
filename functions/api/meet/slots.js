// GET /api/meet/slots -> hari & jam yang bisa dipesan (WITA), 30 hari ke depan.
import { schedule, json, DAYS_AHEAD, OFFLINE_CITIES, TOPICS } from '../../../lib/meeting.js';

export async function onRequestGet({ env }) {
  if (!env.MEET_DB) return json({ ok: false, error: 'Jadwal belum aktif. Silakan hubungi kami lewat WhatsApp.' }, 503);
  const days = await schedule(env.MEET_DB);
  return json({ ok: true, tz: 'WITA', daysAhead: DAYS_AHEAD, offlineCities: OFFLINE_CITIES, topics: TOPICS, days });
}
