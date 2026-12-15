#!/usr/bin/env node
/**
 * Pembantu database demo Altora ERP (sinergisupply_demo).
 *
 * DATABASE_URL dibaca dari backend/.env proyek sinergi-supply DI DALAM proses ini, nama database
 * diganti menjadi sinergisupply_demo, lalu dipakai sebagai env proses anak. Nilai URL/kredensial
 * tidak pernah dicetak; keluaran proses anak disaring (baris berisi "password"/"login:" dan nilai
 * URL disensor). Tidak ada file di proyek sinergi-supply yang diubah.
 *
 *   node demo-db.mjs rebuild                      # drop + create + migrate + seed standar + sanitasi + seed dummy + persiapan rekaman
 *   node demo-db.mjs create                       # CREATE DATABASE sinergisupply_demo (bila belum ada)
 *   node demo-db.mjs drop                         # DROP DATABASE sinergisupply_demo (hanya database demo)
 *   node demo-db.mjs sanitize                     # ganti data pribadi asli dari seed standar dengan data "(Demo)"
 *   node demo-db.mjs seed-dummy                   # scripts/seed-dummy-2y.ts dengan dua tambalan (lihat README)
 *   node demo-db.mjs prep-recording               # Master Satuan + teks produk huruf campuran (untuk rekaman)
 *   node demo-db.mjs run <cwd> -- <cmd> [args...] # jalankan perintah dengan DATABASE_URL demo
 *   node demo-db.mjs sql demo "<SQL>"             # SQL ke database demo
 *   node demo-db.mjs sql main "<SELECT ...>"      # SQL HANYA-BACA ke database asli (read-only session)
 *   node demo-db.mjs counts                       # jumlah customer/invoice kedua database
 *
 * Env opsional: SINERGI_DIR (default /Volumes/SSD ICat/Projects/sinergi-supply),
 * DEMO_UPLOAD_DIR (default <tmpdir>/sinergi-demo-uploads), DEMO_EXTRA_ENV (JSON objek env tambahan).
 */
import { spawn } from 'node:child_process'
import { readFileSync, writeFileSync, mkdirSync, mkdtempSync, rmSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { dirname, join } from 'node:path'

export const SINERGI_DIR = process.env.SINERGI_DIR || '/Volumes/SSD ICat/Projects/sinergi-supply'
export const MAIN_DB = 'sinergisupply'
export const DEMO_DB = 'sinergisupply_demo'
export const UPLOAD_DIR = process.env.DEMO_UPLOAD_DIR || join(tmpdir(), 'sinergi-demo-uploads')

function readMainUrl() {
  const text = readFileSync(join(SINERGI_DIR, 'backend/.env'), 'utf8')
  const m = text.match(/^\s*DATABASE_URL\s*=\s*(.*)$/m)
  if (!m) throw new Error('DATABASE_URL tidak ada di backend/.env')
  const raw = m[1].trim().replace(/^['"]|['"]$/g, '')
  const u = new URL(raw)
  if (!['localhost', '127.0.0.1', '::1', '[::1]'].includes(u.hostname)) throw new Error('DATABASE_URL bukan localhost; dibatalkan')
  if (u.pathname !== `/${MAIN_DB}`) throw new Error(`nama database di backend/.env bukan ${MAIN_DB}; dibatalkan`)
  return u
}

export function demoUrl() {
  const u = readMainUrl()
  u.pathname = `/${DEMO_DB}`
  return u.toString()
}

/** Env PG* untuk psql (kredensial lewat env, bukan argumen, agar tidak tampak di `ps`). */
function pgEnv(dbName, readOnly) {
  const u = readMainUrl()
  const env = { ...process.env, PGHOST: u.hostname, PGPORT: u.port || '5432', PGDATABASE: dbName }
  if (u.username) env.PGUSER = decodeURIComponent(u.username)
  if (u.password) env.PGPASSWORD = decodeURIComponent(u.password)
  if (readOnly) env.PGOPTIONS = '-c default_transaction_read_only=on'
  return env
}

function secrets() {
  const u = readMainUrl()
  const s = [u.toString(), demoUrl()]
  if (u.password) s.push(decodeURIComponent(u.password), u.password)
  return s.filter(Boolean)
}

function makeFilter(out) {
  const hide = secrets()
  let buf = ''
  const emit = (line) => {
    if (line.startsWith('prisma:query')) return
    if (/password|login\s*:/i.test(line)) { out.write('[baris kredensial disensor]\n'); return }
    for (const h of hide) line = line.split(h).join('[disensor]')
    out.write(line + '\n')
  }
  return {
    write(chunk) { buf += chunk.toString(); let i; while ((i = buf.indexOf('\n')) >= 0) { emit(buf.slice(0, i)); buf = buf.slice(i + 1) } },
    end() { if (buf) emit(buf); buf = '' },
  }
}

export function demoEnv(extra = {}) {
  mkdirSync(UPLOAD_DIR, { recursive: true })
  const more = process.env.DEMO_EXTRA_ENV ? JSON.parse(process.env.DEMO_EXTRA_ENV) : {}
  return { ...process.env, DATABASE_URL: demoUrl(), UPLOAD_DIR, ...more, ...extra }
}

export function runFiltered(cmd, args, { cwd, env, detached = false } = {}) {
  const child = spawn(cmd, args, { cwd, env, stdio: ['ignore', 'pipe', 'pipe'], detached })
  const o = makeFilter(process.stdout); const e = makeFilter(process.stderr)
  child.stdout.on('data', (d) => o.write(d)); child.stderr.on('data', (d) => e.write(d))
  return new Promise((resolve) => child.on('close', (code) => { o.end(); e.end(); resolve(code ?? 1) }))
}

function psql(dbName, sql, readOnly) {
  return new Promise((resolve) => {
    const child = spawn('psql', ['-v', 'ON_ERROR_STOP=1', '-X', '-At', '-F', '\t', '-c', sql], { env: pgEnv(dbName, readOnly), stdio: ['ignore', 'pipe', 'pipe'] })
    let out = ''; let err = ''
    child.stdout.on('data', (d) => { out += d }); child.stderr.on('data', (d) => { err += d })
    child.on('close', (code) => {
      for (const h of secrets()) { out = out.split(h).join('[disensor]'); err = err.split(h).join('[disensor]') }
      resolve({ code, out: out.trim(), err: err.trim() })
    })
  })
}

const BACKEND = () => join(SINERGI_DIR, 'backend')

/** Data pribadi asli yang ikut dari seed standar (prisma/seed.ts) diganti data fiktif, HANYA di database demo. */
const SANITIZE_SQL = `BEGIN;
UPDATE "Company" SET name='PT Contoh Usaha Nusantara (Demo)', email='info@contoh-usaha.example', address='Jl. Contoh Raya No. 1', city='Jakarta', phone='021-0000-0000', "defaultSignerName"=NULL;
UPDATE "User" SET name='Owner (Demo)', email='owner@demo.local' WHERE role='OWNER' AND email NOT LIKE '%@demo.local';
UPDATE "Director" SET name = CASE position WHEN 'Direktur' THEN 'Hartono Wijaya (Demo)' ELSE 'Lestari Kusuma (Demo)' END,
  nik = CASE position WHEN 'Direktur' THEN 'DMY-NIK-01' ELSE 'DMY-NIK-02' END, npwp = NULL, notes = 'DATA DUMMY';
DELETE FROM "Shareholder";
COMMIT;`

/**
 * Persiapan rekaman (HANYA database demo), dijalankan sesudah seed dummy:
 * - Master Satuan diisi dari satuan teks yang dipakai produk demo (seed dummy tidak mengisi tabel Uom), supaya draf
 *   "Buat produk" Raphael di klip punya satuan yang memang ada di master, sama seperti perilaku nyata.
 * - Teks produk tidak dikapitalkan otomatis (produk demo bernama huruf campuran, berakhiran "(Demo)").
 * - Satu Jenis Layanan + item contoh untuk Kontrak demo (Sales Order wajib punya Kontrak aktif; layanan bawaan seed
 *   bertema industri client sehingga tidak dipakai). Kontrak & SO dibuat lewat API: `node record.mjs seed-so`.
 */
const RECORDING_PREP_SQL = `BEGIN;
INSERT INTO "Uom" (id, code, name, "isActive", "createdAt", "updatedAt")
SELECT 'demo-uom-' || lower(v.code), v.code, v.name, true, now(), now()
FROM (VALUES ('UNIT','Unit'),('M','Meter'),('BTG','Batang'),('PAIL','Pail'),('PKT','Paket'),('JAM','Jam'),('HARI','Hari'),('BLN','Bulan'),('SESI','Sesi'),('TRIP','Trip'),('KJG','Kunjungan')) AS v(code, name)
WHERE NOT EXISTS (SELECT 1 FROM "Uom" u WHERE u.code = v.code);
UPDATE "Company" SET "productTextUppercase" = false;
INSERT INTO "Service" (id, code, label, name, "isActive", "sortOrder", "createdAt", "updatedAt")
SELECT 'demo-svc-pemeliharaan', 'DMY-L01', 'Pemeliharaan Fasilitas (Demo)', 'Pemeliharaan Fasilitas (Demo)', true, 90, now(), now()
WHERE NOT EXISTS (SELECT 1 FROM "Service" WHERE id = 'demo-svc-pemeliharaan');
INSERT INTO "ServiceItem" (id, "serviceId", name, "uomId", "isActive", "sortOrder", "createdAt", "updatedAt")
SELECT 'demo-sitem-kunjungan', 'demo-svc-pemeliharaan', 'Kunjungan Teknisi (Demo)', 'demo-uom-kjg', true, 1, now(), now()
WHERE NOT EXISTS (SELECT 1 FROM "ServiceItem" WHERE id = 'demo-sitem-kunjungan');
-- Semua nama yang tampil di rekaman berakhiran "(Demo)": Project/Site, gudang, pengguna admin.
UPDATE "Project" SET name = name || ' (Demo)' WHERE name NOT LIKE '%(Demo)';
UPDATE "Warehouse" SET name = name || ' (Demo)' WHERE name NOT LIKE '%(Demo)';
UPDATE "Warehouse" SET name = regexp_replace(name, '^Gudang Gudang ', 'Gudang ') WHERE name LIKE 'Gudang Gudang %';
-- Inisial avatar = huruf pertama dua kata pertama, jadi "Admin Sistem (Demo)" -> "AS".
UPDATE "User" SET name = 'Admin Sistem (Demo)' WHERE name IN ('Admin Demo', 'Admin (Demo)');
-- Hapus penanda "DATA DUMMY" (dari seed dummy) di semua kolom teks: terlihat di daftar Produk, PDF invoice, dll.
-- "(DATA DUMMY)" / "DATA DUMMY - " dibuang; bila sisa kosong menjadi NULL (atau '' bila kolom NOT NULL).
DO $do$
DECLARE r record;
BEGIN
  FOR r IN SELECT c.table_name, c.column_name, c.is_nullable FROM information_schema.columns c
           JOIN information_schema.tables t ON t.table_schema = c.table_schema AND t.table_name = c.table_name AND t.table_type = 'BASE TABLE'
           WHERE c.table_schema = 'public' AND c.data_type IN ('text', 'character varying') LOOP
    EXECUTE format(
      'UPDATE %I SET %I = %s WHERE %I ILIKE %L', r.table_name, r.column_name,
      CASE WHEN r.is_nullable = 'YES'
        THEN format('NULLIF(btrim(regexp_replace(%I, ''\\s*\\(?DATA DUMMY\\)?\\s*(-\\s*)?'', '' '', ''gi'')), '''')', r.column_name)
        ELSE format('btrim(regexp_replace(%I, ''\\s*\\(?DATA DUMMY\\)?\\s*(-\\s*)?'', '' '', ''gi''))', r.column_name) END,
      r.column_name, '%DATA DUMMY%');
  END LOOP;
END $do$;
-- Pengganti approver belum live di aplikasi produksi: kosongkan bila tersimpan dari rekaman sebelumnya.
DELETE FROM "ApprovalStepSubstitute";
DELETE FROM "ApprovalRuleSubstitute";
COMMIT;`

/**
 * scripts/seed-dummy-2y.ts per 15 Des 2026 gagal pada service invoice terbaru: customer dengan >= 2 Site aktif
 * wajib memilih Project/Site, sedangkan skrip memilih "tanpa project" untuk 35% quotation. Salinan sementara
 * (di tmpdir, bukan di proyek) memaksa pemilihan Site untuk customer multi-site; import relatif diarahkan ke
 * file asli proyek. Isi skrip lainnya tidak diubah.
 */
function patchedDummySeed() {
  const b = BACKEND()
  let src = readFileSync(join(b, 'scripts/seed-dummy-2y.ts'), 'utf8')
  const rep = (from, to) => { if (!src.includes(from)) throw new Error(`tambalan seed tidak cocok: ${from}`); src = src.split(from).join(to) }
  rep("const useProject = c.projectIds.length > 0 && rnd() < 0.65", "const useProject = c.projectIds.length > 0 && (c.projectIds.length >= 2 || rnd() < 0.65)")
  // Tambalan 2 (hanya proses seed): klien Prisma bersama dibuat lebih dulu dengan batas transaksi interaktif 60 detik
  // (bawaan 5 detik) dan extension stampUpdatedBy yang sama dengan src/config/database.ts, supaya seed tidak gagal
  // P2028 saat mesin sibuk. Hasil datanya sama.
  rep("  const { prisma } = await import('../src/config/database')", [
    "  {",
    "    const { PrismaClient } = await import('@prisma/client')",
    "    const { stampUpdatedBy } = await import('../src/shared/utils/actor-context')",
    "    const c: any = new PrismaClient({ log: ['error'], transactionOptions: { timeout: 60_000, maxWait: 20_000 } })",
    "    ;(globalThis as any).prismaBase = c.$extends({ query: { $allModels: {",
    "      update({ model, args, query }: any) { return query(stampUpdatedBy(model, args)) },",
    "      updateMany({ model, args, query }: any) { return query(stampUpdatedBy(model, args)) },",
    "    } } })",
    "  }",
    "  const { prisma } = await import('../src/config/database')",
  ].join('\n'))
  rep("await import('@prisma/client')", `await import(${JSON.stringify(join(b, 'node_modules/@prisma/client/index.js'))})`)
  rep("import 'dotenv/config'", `import ${JSON.stringify(join(b, 'node_modules/dotenv/config.js'))}`)
  rep("from './", `from '${join(b, 'scripts')}/`)
  rep("import('../src/", `import('${join(b, 'src')}/`)
  const dir = mkdtempSync(join(tmpdir(), 'sinergi-demo-seed-'))
  const file = join(dir, 'seed-dummy-2y.demo.ts')
  writeFileSync(file, src)
  return file
}

const npx = (args, extra = {}) => runFiltered('npx', args, { cwd: BACKEND(), env: demoEnv(extra) })
// NODE_ENV=test untuk seed dummy: tanpa log query Prisma (src/config/database.ts) yang memperlambat transaksi.
const SEED_ENV = { NODE_ENV: 'test' }

async function runDummySeed() {
  const file = patchedDummySeed()
  try { return await npx(['tsx', file], SEED_ENV) } finally { rmSync(dirname(file), { recursive: true, force: true }) }
}

async function create() {
  const ex = await psql('postgres', `SELECT 1 FROM pg_database WHERE datname='${DEMO_DB}'`, true)
  if (ex.code) throw new Error(ex.err)
  if (ex.out === '1') { console.log(`${DEMO_DB} sudah ada, dilewati`); return }
  const r = await psql('postgres', `CREATE DATABASE ${DEMO_DB}`, false)
  if (r.code) throw new Error(r.err)
  console.log(`${DEMO_DB} dibuat`)
}

async function drop() {
  const r = await psql('postgres', `DROP DATABASE IF EXISTS ${DEMO_DB}`, false)
  if (r.code) throw new Error(r.err)
  console.log(`${DEMO_DB} dihapus`)
}

async function sanitize() {
  const r = await psql(DEMO_DB, SANITIZE_SQL, false)
  if (r.code) throw new Error(r.err)
  console.log('sanitasi data demo selesai')
}

async function prepRecording() {
  const r = await psql(DEMO_DB, RECORDING_PREP_SQL, false)
  if (r.code) throw new Error(r.err)
  console.log('persiapan rekaman selesai (Master Satuan, teks produk, nama berakhiran (Demo))')
}

async function step(label, fn, attempts = 1) {
  for (let i = 1; ; i++) {
    console.log(`==> ${label}${i > 1 ? ` (percobaan ${i})` : ''}`)
    const code = await fn()
    if (typeof code !== 'number' || code === 0) return
    if (i >= attempts) throw new Error(`${label} gagal (exit ${code})`)
  }
}

async function main() {
  const [cmd, ...rest] = process.argv.slice(2)
  if (cmd === 'rebuild') {
    await step('drop', drop)
    await step('create', create)
    await step('prisma migrate deploy', () => npx(['prisma', 'migrate', 'deploy']))
    await step('seed.ts', () => npx(['tsx', 'prisma/seed.ts']), 3)
    await step('seed-coa.ts', () => npx(['tsx', 'prisma/seed-coa.ts']), 3)
    await step('seed-warehouse.ts', () => npx(['tsx', 'prisma/seed-warehouse.ts']), 3)
    await step('sanitize', sanitize)
    await step('seed-dummy-2y (tambalan)', runDummySeed)
    await step('persiapan rekaman', prepRecording)
  } else if (cmd === 'prep-recording') {
    await prepRecording()
  } else if (cmd === 'drop') {
    await drop()
  } else if (cmd === 'sanitize') {
    await sanitize()
  } else if (cmd === 'seed-dummy') {
    process.exit(await runDummySeed())
  } else if (cmd === 'create') {
    await create()
  } else if (cmd === 'run') {
    const sep = rest.indexOf('--')
    if (sep !== 1) { console.error('pemakaian: run <cwd> -- <cmd> [args...]'); process.exit(1) }
    const cwd = rest[0]; const [bin, ...args] = rest.slice(2)
    const code = await runFiltered(bin, args, { cwd, env: demoEnv() })
    process.exit(code)
  } else if (cmd === 'sql') {
    const [which, sql] = rest
    if (!['demo', 'main'].includes(which) || !sql) { console.error('pemakaian: sql demo|main "<SQL>"'); process.exit(1) }
    const r = await psql(which === 'demo' ? DEMO_DB : MAIN_DB, sql, which === 'main')
    if (r.out) console.log(r.out)
    if (r.code) { console.error(r.err); process.exit(1) }
  } else if (cmd === 'counts') {
    const q = `SELECT (SELECT count(*) FROM "Customer"), (SELECT count(*) FROM "Customer" WHERE code LIKE 'DMY-%'), (SELECT count(*) FROM "Invoice")`
    for (const [label, db] of [['sinergisupply', MAIN_DB], ['sinergisupply_demo', DEMO_DB]]) {
      const r = await psql(db, q, true)
      if (r.code) { console.log(`${label}: gagal (${r.err.split('\n')[0]})`); continue }
      const [c, d, i] = r.out.split('\t')
      console.log(`${label}: customer=${c} (DMY-: ${d}) invoice=${i}`)
    }
  } else {
    console.error('perintah: rebuild | create | drop | sanitize | seed-dummy | prep-recording | run | sql | counts'); process.exit(1)
  }
}

if (import.meta.url === `file://${process.argv[1]}`) main().catch((e) => { console.error(String(e?.message || e)); process.exit(1) })
