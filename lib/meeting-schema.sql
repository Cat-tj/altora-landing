-- Database D1 "altora-meeting" (binding MEET_DB di proyek Pages altora-landing).
-- Terapkan ulang: cf d1 query 2508b0f5-8932-4a8b-b730-b83478e798cb --sql "$(cat lib/meeting-schema.sql)"
CREATE TABLE IF NOT EXISTS bookings (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  code        TEXT NOT NULL UNIQUE,              -- kode booking untuk klien, mis. MT-7K2Q
  slot        TEXT NOT NULL,                     -- awal slot WITA, 'YYYY-MM-DD HH:00'
  status      TEXT NOT NULL DEFAULT 'pending',   -- pending | approved | rejected | cancelled
  mode        TEXT NOT NULL,                     -- online | offline
  city        TEXT,                              -- offline: Balikpapan | Samarinda
  address     TEXT,                              -- offline: alamat pertemuan
  name        TEXT NOT NULL,
  company     TEXT,
  whatsapp    TEXT NOT NULL,
  email       TEXT,
  topic       TEXT NOT NULL,
  notes       TEXT,
  meet_link   TEXT,                              -- diisi admin saat menyetujui meeting online
  admin_note  TEXT,
  ip_hash     TEXT,
  created_at  TEXT NOT NULL DEFAULT (datetime('now')),
  updated_at  TEXT NOT NULL DEFAULT (datetime('now'))
);
-- satu slot hanya boleh dipegang satu booking yang masih aktif (menunggu atau disetujui)
CREATE UNIQUE INDEX IF NOT EXISTS bookings_slot_aktif ON bookings(slot) WHERE status IN ('pending','approved');
CREATE INDEX IF NOT EXISTS bookings_slot ON bookings(slot);
CREATE INDEX IF NOT EXISTS bookings_ip ON bookings(ip_hash, created_at);
-- tanggal yang ditutup manual oleh admin (cuti kantor, acara, libur daerah)
CREATE TABLE IF NOT EXISTS blocked_dates (
  date  TEXT PRIMARY KEY,                        -- 'YYYY-MM-DD'
  note  TEXT
);
