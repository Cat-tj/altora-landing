#!/usr/bin/env node
/**
 * Server ERP demo TERISOLASI untuk rekaman (backend :3510, frontend :5510) dari SALINAN kode sinergi-supply.
 * Server dev user (3500/5500) dan folder proyek tidak disentuh: kode disalin ke DEMO_WORK_DIR, node_modules
 * di-symlink (hanya dibaca), semua direktori tulis (upload, backup, draf Raphael, cache Vite) ada di DEMO_WORK_DIR.
 *
 *   DEMO_WORK_DIR=/tmp/altora-erp-demo node demo-servers.mjs prepare   # salin backend & frontend, siapkan config
 *   node demo-servers.mjs build      # vite build salinan frontend (outDir di salinan)
 *   node demo-servers.mjs start [api|web|all]  # jalankan backend dan/atau vite preview; PID di DEMO_WORK_DIR/pids.json
 *   node demo-servers.mjs check      # cek path tulis salinan tidak menunjuk ke proyek
 *   node demo-servers.mjs stop       # hentikan HANYA PID yang dimulai skrip ini
 *   node demo-servers.mjs clean      # hapus seluruh DEMO_WORK_DIR (termasuk salinan .env)
 */
import { spawn, spawnSync } from 'node:child_process'
import { chmodSync, existsSync, mkdirSync, openSync, readFileSync, rmSync, symlinkSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { DEMO_DB, SINERGI_DIR, demoUrl } from './demo-db.mjs'

export const WORK = process.env.DEMO_WORK_DIR || join(tmpdir(), 'altora-erp-demo')
export const API_PORT = 3510
export const WEB_PORT = 5510
const B = join(WORK, 'backend')
const F = join(WORK, 'frontend')
const DIRS = {
  uploads: join(WORK, 'data/uploads'),
  backups: join(WORK, 'data/backups'),
  plans: join(WORK, 'data/raphael-plans'),
  exports: join(WORK, 'data/raphael-exports'),
  tmp: join(WORK, 'data/tmp'),
  viteCache: join(WORK, 'data/vite-cache'),
  logs: join(WORK, 'logs'),
}

function rsync(from, to, excludes) {
  const args = ['-a', '--delete', ...excludes.flatMap((e) => ['--exclude', e]), `${from}/`, `${to}/`]
  const r = spawnSync('rsync', args, { stdio: 'inherit' })
  if (r.status !== 0) throw new Error(`rsync ${from} gagal`)
}

function replaceStrict(src, from, to, label) {
  if (!src.includes(from)) throw new Error(`pola tidak ditemukan (${label}): ${from}`)
  return src.split(from).join(to)
}

function setEnvLine(text, key, value) {
  const re = new RegExp(`^\\s*${key}\\s*=.*$`, 'm')
  return re.test(text) ? text.replace(re, `${key}=${value}`) : `${text.trimEnd()}\n${key}=${value}\n`
}

/** Env proses backend salinan. Kunci Raphael hanya placeholder (tidak ada model AI; chat disadap di rekaman). */
export function backendEnv() {
  return {
    ...process.env,
    DATABASE_URL: demoUrl(),
    PORT: String(API_PORT),
    FRONTEND_URL: `http://localhost:${WEB_PORT}`,
    UPLOAD_DIR: DIRS.uploads,
    BACKUP_DIR: DIRS.backups,
    RAPHAEL_PLAN_DIR: DIRS.plans,
    RAPHAEL_EXPORT_DIR: DIRS.exports,
    TMPDIR: DIRS.tmp,
    RAPHAEL_ENABLED: 'true',
    RAPHAEL_API_KEY: 'placeholder-no-model',
    RAPHAEL_BASE_URL: 'https://model-not-configured.invalid/v1',
    NODE_ENV: 'development',
  }
}

function prepare() {
  for (const d of Object.values(DIRS)) mkdirSync(d, { recursive: true })
  // Backend: tanpa node_modules/.backup-store/uploads/dist/log/pdf. .env disalin (JWT_SECRET dsb.) lalu baris path/DB diganti.
  rsync(join(SINERGI_DIR, 'backend'), B, ['node_modules', '.backup-store', 'uploads', 'dist', '*.log', '*.pdf', 'tsconfig.tsbuildinfo', '.DS_Store'])
  if (!existsSync(join(B, 'node_modules'))) symlinkSync(join(SINERGI_DIR, 'backend/node_modules'), join(B, 'node_modules'))
  let env = readFileSync(join(B, '.env'), 'utf8')
  for (const [k, v] of Object.entries({ DATABASE_URL: demoUrl(), PORT: API_PORT, FRONTEND_URL: `http://localhost:${WEB_PORT}`, UPLOAD_DIR: DIRS.uploads })) env = setEnvLine(env, k, v)
  writeFileSync(join(B, '.env'), env); chmodSync(join(B, '.env'), 0o600)
  // Hanya dengarkan localhost (aslinya semua antarmuka): akun admin bawaan tidak terbuka ke jaringan.
  const server = readFileSync(join(B, 'src/server.ts'), 'utf8')
  writeFileSync(join(B, 'src/server.ts'), server.includes("app.listen(env.PORT, 'localhost',") ? server : replaceStrict(server, 'app.listen(env.PORT, () => {', "app.listen(env.PORT, 'localhost', () => {", 'listen'))
  // Mesin pengembang sering sangat sibuk: batas transaksi interaktif Prisma 5 s -> 60 s dan log query dimatikan (salinan saja).
  const dbFile = join(B, 'src/config/database.ts')
  const db = readFileSync(dbFile, 'utf8')
  if (!db.includes('transactionOptions')) writeFileSync(dbFile, replaceStrict(db, "log: process.env.NODE_ENV === 'development' ? ['query', 'error', 'warn'] : ['error'],", "log: ['error', 'warn'], transactionOptions: { timeout: 60_000, maxWait: 20_000 },", 'prisma'))
  // Backup terjadwal & susulan mati: config.json di .backup-store SALINAN (lokasi dari __dirname salinan).
  mkdirSync(join(B, '.backup-store'), { recursive: true })
  writeFileSync(join(B, '.backup-store/config.json'), JSON.stringify({ enabled: false, schedule: 'disabled', backupDir: DIRS.backups, filenamePrefix: 'demo-backup', retentionCount: 1, scheduleTime: '21:00', weeklyDay: 0, monthlyDay: 1, rclone: { enabled: false, remote: '', remotePath: '' } }, null, 2))

  // Frontend: tanpa node_modules/dist/test-results/e2e/.env; vite.config salinan diarahkan ke 3510/5510 dan cache di WORK.
  rsync(join(SINERGI_DIR, 'frontend'), F, ['node_modules', 'dist', 'test-results', 'e2e', '.env', '.DS_Store', '.lint-*'])
  if (!existsSync(join(F, 'node_modules'))) symlinkSync(join(SINERGI_DIR, 'frontend/node_modules'), join(F, 'node_modules'))
  let cfg = readFileSync(join(F, 'vite.config.ts'), 'utf8')
  cfg = replaceStrict(cfg, "target: 'http://localhost:3500'", `target: 'http://localhost:${API_PORT}'`, 'proxy')
  cfg = replaceStrict(cfg, 'port: 5500,', `port: ${WEB_PORT}, strictPort: true,`, 'port')
  cfg = replaceStrict(cfg, "path.resolve(__dirname, './src')", JSON.stringify(join(F, 'src')), 'alias')
  cfg = replaceStrict(cfg, 'export default defineConfig({', `export default defineConfig({\n  cacheDir: ${JSON.stringify(DIRS.viteCache)},`, 'cacheDir')
  writeFileSync(join(F, 'vite.config.ts'), cfg)
  rebrand()
  console.log(`salinan siap di ${WORK}`)
}

/**
 * Rekaman untuk halaman "Altora ERP": di SALINAN, logo & wordmark "Abixell One" pada kepala aplikasi diganti simbol
 * Altora + "Altora ERP" (rename di aplikasi asli adalah pekerjaan terpisah; kata "Abixell" dilarang di halaman ERP).
 */
const LANDING = new URL('../../..', import.meta.url).pathname
function rebrand() {
  writeFileSync(join(F, 'public/altora-symbol.svg'), readFileSync(join(LANDING, 'assets/img/altora-symbol.svg')))
  const file = join(F, 'src/components/shared/BrandMark.tsx')
  let src = readFileSync(join(SINERGI_DIR, 'frontend/src/components/shared/BrandMark.tsx'), 'utf8')
  src = src.replace(/^import logo[123]x from .*\r?\n/gm, '')
  src = replaceStrict(src, 'src={logo1x}', 'src="/altora-symbol.svg"', 'logo')
  src = replaceStrict(src, 'srcSet={`${logo1x} 1x, ${logo2x} 2x, ${logo3x} 3x`}', '', 'srcSet')
  src = replaceStrict(src, 'alt="Abixell One"', 'alt="Altora ERP"', 'alt')
  src = replaceStrict(src, '>Abixell One</span>', '>Altora ERP</span>', 'wordmark')
  writeFileSync(file, src)
  // Teks lain yang tampil (judul tab browser, header Home, panduan): ganti nama produk pada salinan saja.
  for (const rel of ['index.html', 'src/hooks/usePageTitle.ts', 'src/pages/erp/tabs/HomeTab.tsx', 'src/content/panduan/00-index.md', 'src/pages/settings/RaphaelSettingsPanel.tsx']) {
    const from = join(SINERGI_DIR, 'frontend', rel)
    if (!existsSync(from)) continue
    writeFileSync(join(F, rel), readFileSync(from, 'utf8').replaceAll('Abixell One', 'Altora ERP'))
  }
}

/** Tidak ada path tulis yang menunjuk ke folder proyek. */
function check() {
  const env = backendEnv()
  const bad = []
  for (const k of ['UPLOAD_DIR', 'BACKUP_DIR', 'RAPHAEL_PLAN_DIR', 'RAPHAEL_EXPORT_DIR', 'TMPDIR']) if (env[k].startsWith(SINERGI_DIR)) bad.push(k)
  const envFile = readFileSync(join(B, '.env'), 'utf8')
  if (envFile.includes(SINERGI_DIR)) bad.push('backend/.env salinan')
  if (!envFile.includes(`/${DEMO_DB}`)) bad.push('DATABASE_URL salinan bukan demo')
  const cfg = JSON.parse(readFileSync(join(B, '.backup-store/config.json'), 'utf8'))
  if (cfg.enabled || cfg.backupDir.startsWith(SINERGI_DIR)) bad.push('.backup-store/config.json')
  const vite = readFileSync(join(F, 'vite.config.ts'), 'utf8')
  if (vite.includes(':3500') || vite.includes(SINERGI_DIR)) bad.push('vite.config.ts salinan')
  if (bad.length) { console.error('TIDAK AMAN:', bad.join(', ')); process.exit(1) }
  console.log('cek path: aman (semua path tulis di', WORK + ')')
}

function run(cmd, args, cwd, env, log) {
  const fd = openSync(join(DIRS.logs, log), 'a')
  const child = spawn(cmd, args, { cwd, env, stdio: ['ignore', fd, fd], detached: true })
  child.unref()
  return child.pid
}

function build() {
  const r = spawnSync(join(F, 'node_modules/.bin/vite'), ['build', '--configLoader', 'runner', '--logLevel', 'warn'], {
    cwd: F, stdio: 'inherit', env: { ...process.env, VITE_API_URL: '/api/v1', TMPDIR: DIRS.tmp },
  })
  if (r.status !== 0) throw new Error('vite build gagal')
}

function portBusy(port) {
  return spawnSync('lsof', ['-nP', `-iTCP:${port}`, '-sTCP:LISTEN'], { encoding: 'utf8' }).stdout.trim().length > 0
}

function readPids() {
  const file = join(WORK, 'pids.json')
  return existsSync(file) ? JSON.parse(readFileSync(file, 'utf8')) : {}
}

/** which: api | web | all. PID tiap server disimpan di pids.json (dipakai `stop`). */
function start(which = 'all') {
  const pids = readPids()
  if (which === 'api' || which === 'all') {
    if (portBusy(API_PORT)) throw new Error(`port ${API_PORT} sudah dipakai; berhenti`)
    check()
    pids.api = run(join(B, 'node_modules/.bin/tsx'), ['src/server.ts'], B, backendEnv(), 'backend.log')
    console.log(`dimulai: backend pid ${pids.api} (:${API_PORT})`)
  }
  if (which === 'web' || which === 'all') {
    if (portBusy(WEB_PORT)) throw new Error(`port ${WEB_PORT} sudah dipakai; berhenti`)
    pids.web = run(join(F, 'node_modules/.bin/vite'), ['preview', '--configLoader', 'runner', '--host', 'localhost', '--port', String(WEB_PORT), '--strictPort'], F, { ...process.env, TMPDIR: DIRS.tmp }, 'frontend.log')
    console.log(`dimulai: frontend pid ${pids.web} (:${WEB_PORT})`)
  }
  writeFileSync(join(WORK, 'pids.json'), JSON.stringify(pids))
  console.log(`log di ${DIRS.logs}`)
}

function stop(which = 'all') {
  const file = join(WORK, 'pids.json')
  if (!existsSync(file)) { console.log('tidak ada pids.json'); return }
  const pids = readPids()
  for (const [name, pid] of Object.entries(pids)) {
    if (which !== 'all' && which !== name) continue
    // detached: PID = pemimpin grup proses; hentikan grupnya (tsx/vite memunculkan anak).
    try { process.kill(-pid, 'SIGTERM'); console.log(`berhenti: ${name} (grup ${pid})`) } catch (e) { console.log(`${name} (${pid}): ${e.code}`) }
    delete pids[name]
  }
  if (Object.keys(pids).length) writeFileSync(file, JSON.stringify(pids)); else rmSync(file)
}

const cmd = process.argv[2]
if (import.meta.url === `file://${process.argv[1]}`) {
  try {
    if (cmd === 'prepare') prepare()
    else if (cmd === 'check') check()
    else if (cmd === 'rebrand') rebrand()
    else if (cmd === 'build') build()
    else if (cmd === 'start') start(process.argv[3] || 'all')
    else if (cmd === 'stop') stop(process.argv[3])
    else if (cmd === 'clean') { rmSync(WORK, { recursive: true, force: true }); console.log(`dihapus: ${WORK}`) }
    else { console.error('perintah: prepare | check | rebrand | build | start [api|web] | stop [api|web] | clean'); process.exit(1) }
  } catch (e) { console.error(String(e?.message || e)); process.exit(1) }
}
