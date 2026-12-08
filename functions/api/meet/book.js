// POST /api/meet/book -> simpan permintaan meeting (status "pending", menunggu persetujuan admin).
import { json, slotOpen, sha256, newCode, slotLabel, OFFLINE_CITIES, TOPICS, WA_ADMIN } from '../../../lib/meeting.js';

const clean = (v, max) => (typeof v === 'string' ? v.replace(/[\u0000-\u001f\u007f]/g, ' ').trim().slice(0, max) : '');

export async function onRequestPost({ request, env }) {
  const db = env.MEET_DB;
  if (!db) return json({ ok: false, error: 'Jadwal belum aktif. Silakan hubungi kami lewat WhatsApp.' }, 503);
  let b;
  try { b = await request.json(); } catch (e) { return json({ ok: false, error: 'Format data tidak valid.' }, 400); }

  // honeypot: bot mengisi kolom tersembunyi "website" -> pura-pura berhasil
  if (clean(b.website, 200)) return json({ ok: true, code: 'MT-OK', pending: true });

  const f = {
    slot: clean(b.slot, 16),
    mode: b.mode === 'offline' ? 'offline' : 'online',
    city: clean(b.city, 40),
    address: clean(b.address, 300),
    name: clean(b.name, 100),
    company: clean(b.company, 120),
    whatsapp: clean(b.whatsapp, 32),
    email: clean(b.email, 254),
    topic: clean(b.topic, 20),
    notes: clean(b.notes, 1500),
  };
  const err = {};
  if (f.name.length < 2) err.name = 'Isi nama Anda.';
  const wa = f.whatsapp.replace(/[^\d+]/g, '');
  if (!/^(\+?62|0)8\d{7,12}$/.test(wa)) err.whatsapp = 'Nomor WhatsApp tidak valid (contoh: 0812…).';
  if (f.email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.email)) err.email = 'Email tidak valid.';
  if (!TOPICS[f.topic]) err.topic = 'Pilih topik meeting.';
  if (f.mode === 'offline') {
    if (!OFFLINE_CITIES.includes(f.city)) err.city = 'Meeting tatap muka hanya untuk Balikpapan dan Samarinda.';
    if (f.address.length < 5) err.address = 'Isi alamat atau tempat pertemuan.';
  } else { f.city = ''; f.address = ''; }
  if (Object.keys(err).length) return json({ ok: false, error: 'Periksa kembali isian Anda.', fields: err }, 400);

  const slotErr = await slotOpen(db, f.slot);
  if (slotErr) return json({ ok: false, error: slotErr, fields: { slot: slotErr } }, 409);

  // batas wajar: 3 permintaan per IP per 24 jam, 2 booking aktif per nomor WhatsApp
  const ip = request.headers.get('cf-connecting-ip') || '';
  const ipHash = await sha256('altora-meet|' + ip);
  const waNorm = wa.replace(/^\+?62/, '0');
  const [{ n: byIp }, { n: byWa }] = await Promise.all([
    db.prepare("SELECT COUNT(*) AS n FROM bookings WHERE ip_hash = ?1 AND created_at > datetime('now','-1 day')").bind(ipHash).first(),
    db.prepare("SELECT COUNT(*) AS n FROM bookings WHERE whatsapp = ?1 AND status IN ('pending','approved') AND slot >= ?2")
      .bind(waNorm, new Date(Date.now() + 8 * 3600e3).toISOString().slice(0, 10)).first(),
  ]);
  if (byIp >= 3) return json({ ok: false, error: 'Terlalu banyak permintaan dari jaringan ini. Coba lagi besok atau hubungi kami lewat WhatsApp.' }, 429);
  if (byWa >= 2) return json({ ok: false, error: 'Nomor ini sudah punya 2 jadwal aktif. Hubungi kami lewat WhatsApp untuk mengubah jadwal.' }, 429);

  const code = newCode();
  try {
    await db.prepare(`INSERT INTO bookings (code, slot, mode, city, address, name, company, whatsapp, email, topic, notes, ip_hash)
      VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11, ?12)`)
      .bind(code, f.slot, f.mode, f.city || null, f.address || null, f.name, f.company || null, waNorm, f.email || null, f.topic, f.notes || null, ipHash)
      .run();
  } catch (e) {
    if (/UNIQUE/i.test(String(e && e.message))) return json({ ok: false, error: 'Jam ini baru saja dipesan orang lain. Pilih jam lain.', fields: { slot: 'Sudah dipesan.' } }, 409);
    return json({ ok: false, error: 'Gagal menyimpan. Coba lagi atau hubungi kami lewat WhatsApp.' }, 500);
  }

  const when = slotLabel(f.slot);
  const msg = `Halo Altora, saya ${f.name}${f.company ? ' dari ' + f.company : ''}. Saya baru mengajukan jadwal meeting ${code}: ${when}, ` +
    (f.mode === 'offline' ? `tatap muka di ${f.city}` : 'online') + `, topik ${TOPICS[f.topic]}.`;
  return json({ ok: true, pending: true, code, when, mode: f.mode, wa: `https://wa.me/${WA_ADMIN}?text=${encodeURIComponent(msg)}` });
}
