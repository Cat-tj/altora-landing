// /api/vt: beacon statistik kunjungan dari assets/js/vt.js. Lapisan tipis di atas lib/stats.js.
// Body teks JSON {p: path, r: host perujuk, u: utm_source}, maksimal 1024 byte. Tanpa cookie; IP hanya dipakai
// di dalam hash harian (lib/stats.js) dan tidak pernah disimpan.
// Balasan: 204 (tersimpan, duplikat, bot, path ditolak, binding tidak ada, D1 error), 403 (Origin tidak diizinkan),
// 400 (body bukan objek JSON atau lebih dari 1024 byte), 405 (selain POST). Halaman tidak pernah rusak karena beacon.
import { allowedOrigin, isBot, cleanPath, recordHit } from '../../lib/stats.js';

const MAX_BODY = 1024;

const reply = (status, error, extra = {}) => {
  const headers = { 'cache-control': 'no-store', ...extra };
  return error ? Response.json({ ok: false, error }, { status, headers }) : new Response(null, { status, headers });
};

// Body sebagai teks UTF-8, berhenti membaca begitu lewat `max` byte. null = terlalu besar, bukan UTF-8, atau putus.
async function readText(request, max) {
  if (Number(request.headers.get('content-length')) > max) return null;
  if (!request.body) return '';
  const reader = request.body.getReader();
  const chunks = [];
  let size = 0;
  try {
    for (;;) {
      const { done, value } = await reader.read();
      if (done) break;
      size += value.byteLength;
      if (size > max) {
        reader.cancel().catch(() => {});
        return null;
      }
      chunks.push(value);
    }
    const buf = new Uint8Array(size);
    let off = 0;
    for (const c of chunks) { buf.set(c, off); off += c.byteLength; }
    return new TextDecoder('utf-8', { fatal: true }).decode(buf);
  } catch (e) {
    return null;
  }
}

export async function onRequest({ request, env }) {
  if (request.method !== 'POST') return reply(405, 'Metode tidak didukung.', { allow: 'POST' });
  if (!allowedOrigin(request.headers.get('origin'))) return reply(403, 'Asal permintaan tidak diizinkan.');

  const text = await readText(request, MAX_BODY);
  if (text === null) return reply(400, 'Data terlalu besar atau tidak valid.');
  let b;
  try { b = JSON.parse(text); } catch (e) { return reply(400, 'Format data tidak valid.'); }
  if (!b || typeof b !== 'object' || Array.isArray(b)) return reply(400, 'Format data tidak valid.');

  const ua = request.headers.get('user-agent') || '';
  if (isBot(ua)) return reply(204);
  // cleanPath tidak idempoten untuk path rekayasa: "/admin.html/index/index" -> "/admin.html/index" -> "/admin.html",
  // dan tiap lapis "/index" membuka satu lapis lagi, jadi saringan dua kali pun bisa lolos. Hanya path yang tidak
  // berubah bila dibersihkan lagi (titik tetap) yang dicatat; path asli dari browser selalu memenuhi ini, dan
  // recordHit yang membersihkan sekali lagi menyimpan persis path ini.
  const path = cleanPath(b.p);
  if (!path || cleanPath(path) !== path) return reply(204);
  const db = env.STATS_DB;
  if (!db) return reply(204);

  const cf = request.cf || {};
  try {
    await recordHit(db, {
      path,
      refHost: typeof b.r === 'string' ? b.r : null,
      utm: typeof b.u === 'string' ? b.u : null,
      country: cf.country ?? null,
      city: cf.city ?? null,
      ip: request.headers.get('cf-connecting-ip') || '',
      ua,
      now: Date.now(),
    });
  } catch (e) {
    // D1 error: beacon tetap 204 supaya halaman tidak terganggu.
    console.error('vt: kunjungan tidak dicatat', e && e.message);
  }
  return reply(204);
}
