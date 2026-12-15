#!/usr/bin/env node
/**
 * Perekam klip & gambar halaman Altora ERP dari ERP lokal (salinan terisolasi, database demo).
 * Prasyarat: `node demo-servers.mjs prepare && build && start` sudah jalan (frontend :5510 -> backend :3510).
 *
 *   node record.mjs session                 # login sekali (akun admin bawaan dari seed proyek), simpan sesi di folder kerja
 *   node record.mjs seed-demo               # data tambahan lewat API demo: kontrak + Sales Order, persetujuan aktif
 *   node record.mjs clip <tabs|draft|raphael|search|guide|all>
 *   node record.mjs encode <nama|all>       # susun ulang MP4 + poster dari bingkai yang sudah direkam
 *   node record.mjs stills <hero|table|filter|import|print|approval|coretax|all>
 *   node record.mjs explore <nama>          # tangkapan layar bantu di <WORK>/shots (tidak dipakai di situs)
 *
 * Rekaman memakai jam virtual (stop-motion): setiap bingkai diambil eksplisit (CDP Page.captureScreenshot) dan diberi
 * durasi tetap, jadi gerak kursor & ketikan tetap halus walau mesin sangat sibuk. Waktu tunggu memuat data tidak
 * diambil bingkainya (otomatis terpotong). ffmpeg menyusun MP4 H.264 30 fps dari daftar bingkai + durasi.
 * Respons Raphael (chat + apply + riwayat sesudah apply) disadap dengan page.route; lihat README.
 * Kredensial dibaca dari file seed proyek di dalam proses dan tidak pernah dicetak.
 */
import { spawnSync } from 'node:child_process'
import { existsSync, mkdirSync, readFileSync, readdirSync, rmSync, statSync, writeFileSync } from 'node:fs'
import { homedir, tmpdir } from 'node:os'
import { join } from 'node:path'
import { SINERGI_DIR } from './demo-db.mjs'

const WORK = process.env.DEMO_WORK_DIR || join(tmpdir(), 'altora-erp-demo')
const BASE = process.env.DEMO_WEB_URL || 'http://localhost:5510'
const LANDING = new URL('../../..', import.meta.url).pathname
const OUT_VIDEO = join(LANDING, 'assets/video')
const OUT_IMG = join(LANDING, 'assets/img/apps')
const SESSION = join(WORK, 'data/session.json')
const RAW = join(WORK, 'rec')
const SHOTS = join(WORK, 'shots')
const MAX_BYTES = 1_048_576
const FFMPEG = process.env.FFMPEG || 'ffmpeg'
const CWEBP = process.env.CWEBP || 'cwebp'

const { chromium } = await import(join(SINERGI_DIR, 'frontend/node_modules/playwright/index.mjs'))

// ── Kredensial uji (akun admin bawaan proyek, hanya untuk localhost) ───────────────────────────────────────────
function credentials() {
  const src = readFileSync(join(SINERGI_DIR, 'backend/prisma/seed-default-admin.ts'), 'utf8')
  const email = src.match(/DEFAULT_ADMIN_EMAIL\s*=\s*'([^']+)'/)?.[1]
  const password = src.match(/DEFAULT_ADMIN_PASSWORD\s*=\s*'([^']+)'/)?.[1]
  if (!email || !password) throw new Error('akun admin bawaan tidak ditemukan di seed-default-admin.ts')
  return { email, password }
}

/** Chromium milik Playwright; bila versi yang diharapkan belum terpasang, pakai versi chromium-* lain yang ada (tanpa unduh). */
function chromiumPath() {
  if (process.env.CHROMIUM_PATH) return process.env.CHROMIUM_PATH
  const root = join(homedir(), 'Library/Caches/ms-playwright')
  if (!existsSync(root)) return undefined
  const dirs = readdirSync(root).filter((d) => /^chromium-\d+$/.test(d)).sort((a, b) => Number(b.split('-')[1]) - Number(a.split('-')[1]))
  for (const d of dirs) {
    const exe = join(root, d, 'chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing')
    if (existsSync(exe)) return exe
  }
  return undefined
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms))
const t0 = Date.now()
const log = (m) => console.log(`[${((Date.now() - t0) / 1000).toFixed(1)}s] ${m}`)

// ── Overlay: kursor tiruan + chip tombol (video Playwright/CDP tidak menampilkan kursor) ───────────────────────
const OVERLAY = () => {
  if (window.__altoraOverlay) return
  window.__altoraOverlay = true
  const install = () => {
    const root = document.documentElement
    const style = document.createElement('style')
    style.textContent = `
      #__fc{position:fixed;left:0;top:0;z-index:2147483647;pointer-events:none;will-change:transform}
      #__fc svg{display:block;filter:drop-shadow(0 1px 1.5px rgba(0,0,0,.35))}
      .__fc-ring{position:fixed;z-index:2147483646;pointer-events:none;width:34px;height:34px;margin:-17px 0 0 -17px;border-radius:50%;
        background:rgba(109,40,217,.22);border:2px solid rgba(109,40,217,.55)}
      #__keys{position:fixed;left:50%;bottom:28px;transform:translateX(-50%);z-index:2147483647;pointer-events:none;display:flex;gap:6px;opacity:0}
      #__keys.on{opacity:1}
      #__keys kbd{font:600 15px/1 ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif;color:#fff;background:rgba(15,23,42,.88);
        border-radius:8px;padding:9px 12px;box-shadow:0 4px 14px rgba(15,23,42,.25)}`
    root.appendChild(style)
    const cur = document.createElement('div')
    cur.id = '__fc'
    cur.innerHTML = '<svg width="22" height="24" viewBox="0 0 22 24"><path d="M2 1.5 L2 19.5 L6.6 15.3 L9.9 22.4 L13 21 L9.8 14.1 L16.2 14.1 Z" fill="#0f172a" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>'
    root.appendChild(cur)
    const keys = document.createElement('div')
    keys.id = '__keys'
    root.appendChild(keys)
    const saved = JSON.parse(sessionStorage.getItem('__fc_pos') || '[1180,740]')
    const place = (x, y) => { cur.style.transform = `translate(${x - 2}px, ${y - 1}px)`; sessionStorage.setItem('__fc_pos', JSON.stringify([x, y])) }
    place(saved[0], saved[1])
    addEventListener('mousemove', (e) => place(e.clientX, e.clientY), true)
    // Cincin klik & chip tombol digambar per bingkai oleh perekam (jam virtual), bukan animasi CSS.
    let ring
    window.__ring = (x, y, p) => {
      if (p === null) { ring?.remove(); ring = null; return }
      if (!ring) { ring = document.createElement('div'); ring.className = '__fc-ring'; root.appendChild(ring) }
      ring.style.left = `${x}px`; ring.style.top = `${y}px`
      ring.style.transform = `scale(${0.35 + 0.9 * p})`; ring.style.opacity = String(1 - p)
    }
    window.__showKeys = (labels) => {
      if (!labels) { keys.classList.remove('on'); return }
      keys.innerHTML = labels.map((k) => `<kbd>${k}</kbd>`).join('')
      keys.classList.add('on')
    }
  }
  if (document.documentElement) install()
  else document.addEventListener('readystatechange', install, { once: true })
}

// ── Browser & sesi ──────────────────────────────────────────────────────────────────────────────────────────────
async function launch() {
  return chromium.launch({ executablePath: chromiumPath() })
}

async function newContext(browser, { scale = 1, width = 1280, height = 800, overlay = true } = {}) {
  const saved = existsSync(SESSION) ? JSON.parse(readFileSync(SESSION, 'utf8')) : null
  const ctx = await browser.newContext({
    viewport: { width, height }, deviceScaleFactor: scale, serviceWorkers: 'block', locale: 'id-ID', timezoneId: 'Asia/Makassar',
    reducedMotion: 'no-preference', ...(saved && { storageState: saved.storage }),
  })
  if (saved) await ctx.addInitScript((ss) => { for (const [k, v] of Object.entries(ss)) if (sessionStorage.getItem(k) === null) sessionStorage.setItem(k, v) }, saved.session)
  if (overlay) await ctx.addInitScript(OVERLAY)
  // Mesin sibuk: navigasi & tunggu bisa jauh di atas bawaan 30 detik.
  ctx.setDefaultNavigationTimeout(300_000)
  ctx.setDefaultTimeout(180_000)
  const page = await ctx.newPage()
  page.on('pageerror', (e) => log(`pageerror: ${e.message.slice(0, 160)}`))
  return { ctx, page, saved }
}

/** Menunggu aplikasi siap (melewati Pilih Site bila muncul). */
async function appReady(page, timeout = 240_000) {
  const end = Date.now() + timeout
  while (Date.now() < end) {
    const url = page.url()
    if (url.includes('/pilih-site')) {
      const btn = page.getByRole('button', { name: 'Lanjut' })
      if (await btn.isEnabled().catch(() => false)) { await btn.click(); log('site dipilih (Semua site)') }
    } else if (!url.includes('/login') && await page.locator('[data-raphael-anchor]').count().catch(() => 0)) return
    await sleep(800)
  }
  throw new Error(`aplikasi tidak siap: ${page.url()}`)
}

/** Panggilan API dari dalam halaman, memakai token & site aktif sesi (tanpa mencetak token). */
async function api(page, method, path, body) {
  return page.evaluate(async ({ method, path, body }) => {
    const auth = JSON.parse(localStorage.getItem('auth-storage') || '{}').state || {}
    const site = JSON.parse(sessionStorage.getItem('active-site') || '{}').state?.site?.key
    const res = await fetch(`/api/v1${path}`, {
      method, headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${auth.token}`, ...(site && { 'X-Active-Site': site }) },
      ...(body !== undefined && { body: JSON.stringify(body) }),
    })
    const json = await res.json().catch(() => null)
    return { status: res.status, data: json?.data ?? null, message: json?.message ?? json?.error?.message ?? null, details: json?.errors ?? json?.details ?? null }
  }, { method, path, body })
}

/** Sidebar favorit admin demo: menu yang dipakai klip (disimpan di database demo lewat API preferensi). */
const FAVORITES = ['home.dashboard', 'sales.quotation', 'sales.order', 'sales.invoice', 'md.customer', 'md.product', 'proc.purchase-order', 'inv.stock-ledger', 'tax.vat', 'fin.income-statement']

async function makeSession() {
  mkdirSync(join(WORK, 'data'), { recursive: true })
  if (existsSync(SESSION)) rmSync(SESSION)
  const browser = await launch()
  try {
    const { ctx, page } = await newContext(browser, { overlay: false })
    const { email, password } = credentials()
    await page.goto(`${BASE}/login`, { waitUntil: 'domcontentloaded' })
    await page.fill('#email', email)
    await page.fill('#password', password)
    await page.click('button[type=submit]')
    await page.waitForURL((u) => !u.pathname.startsWith('/login'), { timeout: 180_000 })
    await appReady(page)
    const prefs = await api(page, 'PUT', '/me/preferences', { favorites: FAVORITES })
    log(`favorit sidebar: HTTP ${prefs.status}`)
    const session = await page.evaluate(() => Object.fromEntries(['active-site', 'active-role'].map((k) => [k, sessionStorage.getItem(k)]).filter(([, v]) => v !== null)))
    writeFileSync(SESSION, JSON.stringify({ storage: await ctx.storageState(), session }), { mode: 0o600 })
    log('sesi tersimpan')
  } finally { await browser.close() }
}

async function openApp(browser, opts) {
  if (!existsSync(SESSION)) throw new Error('belum ada sesi: jalankan `node record.mjs session` dulu')
  const { ctx, page } = await newContext(browser, opts)
  await page.goto(`${BASE}/dashboard`, { waitUntil: 'domcontentloaded' })
  if (page.url().includes('/login')) throw new Error('sesi kedaluwarsa: jalankan `node record.mjs session` lagi')
  await appReady(page)
  return { ctx, page }
}

// ── Gerak & ketik ───────────────────────────────────────────────────────────────────────────────────────────────
const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2)

async function pointOf(target) {
  await target.waitFor({ state: 'visible', timeout: 120_000 })
  const box = await target.boundingBox()
  if (!box) throw new Error('elemen tidak terlihat')
  return [box.x + box.width / 2, box.y + box.height / 2]
}

/** Baris tabel berisi data (bukan skeleton) di panel yang terlihat. */
const dataRows = (page) => page.locator('table tbody tr:visible').filter({ hasText: /[A-Za-z0-9]{3}/ }).filter({ hasNotText: /Belum ada|Tidak ada data/ })

// ── Perekam jam virtual ─────────────────────────────────────────────────────────────────────────────────────────
/**
 * Setiap bingkai = satu tangkapan layar eksplisit dengan durasi virtual. Yang tidak ditangkap (menunggu data,
 * reload) otomatis tidak ada di video. Gerak kursor 20 langkah/detik, ketikan satu bingkai per huruf.
 */
class Recorder {
  constructor(page, name) {
    this.page = page; this.name = name; this.frames = []; this.marks = {}; this.t = 0; this.pos = [1180, 740]
    this.dir = join(RAW, name)
    rmSync(this.dir, { recursive: true, force: true }); mkdirSync(this.dir, { recursive: true })
  }
  async start() {
    this.cdp = await this.page.context().newCDPSession(this.page)
    this.pos = await this.page.evaluate(() => JSON.parse(sessionStorage.getItem('__fc_pos') || '[1180,740]'))
    await this.page.mouse.move(...this.pos)
    await this.snap(0.3)
  }
  async snap(dur) {
    const { data } = await this.cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: 92, optimizeForSpeed: true })
    const file = join(this.dir, `f${String(this.frames.length).padStart(5, '0')}.jpg`)
    writeFileSync(file, Buffer.from(data, 'base64'))
    this.frames.push({ file, t: this.t, dur })
    this.t += dur
  }
  /** Diam selama `sec` detik video; tetap ditangkap berkala supaya render yang terlambat ikut terlihat. */
  async hold(sec, step = 0.2) { for (let left = sec; left > 1e-6; left -= step) await this.snap(Math.min(step, left)) }
  /** Tunggu tanpa ikut terekam. */
  async wait(fn, settle = 200) { await fn(); await sleep(settle) }
  mark(name) { this.marks[name] = this.t }
  async move(target, ms = 520) {
    const [x, y] = Array.isArray(target) ? target : await pointOf(target)
    const [fx, fy] = this.pos
    const steps = Math.max(3, Math.round(ms / 50))
    for (let i = 1; i <= steps; i++) {
      const e = ease(i / steps)
      await this.page.mouse.move(fx + (x - fx) * e, fy + (y - fy) * e)
      await this.snap(ms / 1000 / steps)
    }
    this.pos = [x, y]
  }
  async click(target, { ms = 520, hold = 0 } = {}) {
    await this.move(target, ms)
    await this.snap(0.06)
    const [x, y] = this.pos
    await this.page.mouse.down()
    await this.page.evaluate(([x, y]) => window.__ring?.(x, y, 0), [x, y])
    await this.snap(0.05)
    await this.page.mouse.up()
    for (const p of [0.3, 0.6, 0.85]) {
      await this.page.evaluate(([x, y, p]) => window.__ring?.(x, y, p), [x, y, p])
      await this.snap(0.05)
    }
    await this.page.evaluate(() => window.__ring?.(0, 0, null))
    if (hold) await this.hold(hold)
  }
  async type(text, perChar = 0.06) {
    let n = 0
    for (const ch of text) {
      await this.page.keyboard.type(ch)
      await this.snap(perChar * (1 + 0.35 * Math.sin(++n * 2.3)))
    }
  }
  async keys(labels) { await this.page.evaluate((l) => window.__showKeys?.(l), labels) }
  async stop() { await this.cdp.detach().catch(() => {}) }
}

/** Bingkai + durasi -> MP4 H.264 30 fps tanpa audio, faststart; CRF dinaikkan sampai <= 1 MiB. Poster dari tanda. */
function encode(rec, { minLen = 5.0, maxLen = 7.9, posterMark = 'poster' } = {}) {
  if (!rec.frames.length) throw new Error(`${rec.name}: tidak ada bingkai`)
  const length = rec.t
  // Terlalu panjang: percepat seragam (maks 1,35x); terlalu pendek: bingkai akhir ditahan.
  const speed = length > maxLen ? Math.min(1.35, length / maxLen) : 1
  if (length / speed > maxLen + 0.01) throw new Error(`${rec.name}: ${(length / speed).toFixed(2)} s, terlalu panjang`)
  const outLen = Math.max(minLen, length / speed)
  const fps = 30
  const items = rec.frames.map((f) => ({ file: f.file, dur: f.dur / speed }))
  items.at(-1).dur += outLen - length / speed
  const concat = items.map((x) => `file '${x.file}'\nduration ${x.dur.toFixed(5)}`).join('\n') + `\nfile '${items.at(-1).file}'\n`
  const listFile = join(rec.dir, 'list.txt')
  writeFileSync(listFile, concat)
  mkdirSync(OUT_VIDEO, { recursive: true })
  const out = join(OUT_VIDEO, `erp-hl-${rec.name}.mp4`)
  for (let crf = 20; crf <= 34; crf += 2) {
    const r = spawnSync(FFMPEG, ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', listFile,
      // Bingkai JPEG = rentang penuh (pc); video web memakai rentang tv + yuv420p supaya warna sama di semua browser.
      '-vf', `fps=${fps},scale=1280:800:flags=lanczos:in_range=pc:out_range=tv,format=yuv420p`, '-pix_fmt', 'yuv420p', '-color_range', 'tv',
      '-c:v', 'libx264', '-preset', 'slow', '-tune', 'animation',
      '-crf', String(crf), '-profile:v', 'high', '-an', '-movflags', '+faststart', '-t', outLen.toFixed(3), out], { stdio: 'inherit' })
    if (r.status !== 0) throw new Error('ffmpeg gagal')
    const size = statSync(out).size
    log(`${rec.name}: crf ${crf} -> ${size} byte, ${outLen.toFixed(2)} s${speed > 1 ? ` (dipercepat ${speed.toFixed(2)}x)` : ''}`)
    if (size <= MAX_BYTES) break
    if (crf >= 34) throw new Error(`${rec.name}: masih > 1 MiB`)
  }
  // Poster: bingkai 0,5 detik sesudah tanda `poster` (atau bingkai akhir), webp q80 1280x800.
  const at = rec.marks[posterMark] !== undefined ? rec.marks[posterMark] + 0.5 : length
  const frame = rec.frames.filter((f) => f.t <= at).at(-1) ?? rec.frames.at(-1)
  writeWebp(frame.file, join(OUT_IMG, `erp-hl-${rec.name}.webp`), 1280, 800)
}

function writeWebp(src, out, w, h) {
  mkdirSync(OUT_IMG, { recursive: true })
  const r = spawnSync(CWEBP, ['-quiet', '-q', '80', '-m', '6', '-resize', String(w), String(h), src, '-o', out], { stdio: 'inherit' })
  if (r.status !== 0) throw new Error(`cwebp gagal: ${out}`)
  log(`gambar: ${out} (${statSync(out).size} byte)`)
}

// ── Navigasi di workspace ──────────────────────────────────────────────────────────────────────────────────────
const sidebarItem = (page, label) => page.locator('aside').getByRole('link', { name: label, exact: true }).or(page.locator('aside').getByRole('button', { name: label, exact: true })).first()
/** Tab workspace: tombol "Home" atau tab dokumen (atribut title = label; label bisa diawali "*" bila ada isian belum
 *  disimpan). Titik klik = teks label, bukan tombol tutup. */
const tabButton = (page, label) => label === 'Home'
  ? page.getByRole('button', { name: 'Home', exact: true }).first()
  : page.locator(`button[data-tab-id][title="${label}"] > span.truncate`).first()

async function openFromSidebar(page, label) {
  await sidebarItem(page, label).click()
  await dataRows(page).first().waitFor({ timeout: 180_000 })
}

// ── Klip ───────────────────────────────────────────────────────────────────────────────────────────────────────
const CLIPS = {}

/** Dashboard periode Tahun berjalan (data demo bulan berjalan baru setengah, angkanya tidak representatif). */
async function dashboardYear(page) {
  await page.getByTestId('period-mode').selectOption('year')
  await page.getByTestId('period-label').filter({ hasText: /^Tahun/ }).waitFor({ timeout: 60_000 })
  await page.getByText('Omset (DPP)').first().waitFor({ timeout: 180_000 })
  await sleep(8000)
}

CLIPS.tabs = async (page, rec) => {
  await dashboardYear(page)
  await rec.start()
  for (const label of ['Sales Order', 'Invoice', 'Customer']) {
    await rec.click(sidebarItem(page, label), { ms: 450 })
    await rec.wait(() => dataRows(page).first().waitFor({ timeout: 180_000 }), 400)
    await rec.hold(0.35)
  }
  await rec.click(tabButton(page, 'Sales Order'), { ms: 500 })
  await rec.wait(() => dataRows(page).first().waitFor({ timeout: 180_000 }), 300)
  await rec.hold(0.2)
  await rec.keys(['F5', 'muat ulang'])
  await rec.hold(0.5)
  await rec.wait(async () => {
    await page.reload({ waitUntil: 'domcontentloaded' })
    await appReady(page)
    await dataRows(page).first().waitFor({ timeout: 180_000 })
  }, 800)
  await rec.hold(0.6)
  await rec.click(tabButton(page, 'Invoice'), { ms: 500 })
  await rec.wait(() => dataRows(page).first().waitFor({ timeout: 180_000 }), 400)
  rec.mark('poster')
  await rec.hold(1.0)
  await rec.stop()
}

async function openQuotationForm(page) {
  await openFromSidebar(page, 'Quotation')
  await page.getByRole('button', { name: /Buat Quotation/ }).first().click()
  await page.locator('#quotation-customer-search').waitFor({ timeout: 180_000 })
  await sleep(1500)
}

CLIPS.draft = async (page, rec) => {
  await openFromSidebar(page, 'Invoice')
  await openQuotationForm(page)
  await rec.start()
  await rec.click(page.locator('#quotation-customer-search'), { ms: 500 })
  await rec.type('Sentosa', 0.07)
  const option = page.getByRole('option', { name: /Sentosa Karya Mandiri/ }).first()
  await rec.wait(() => option.waitFor({ timeout: 120_000 }), 300)
  await rec.hold(0.2)
  await rec.click(option, { ms: 400 })
  await rec.wait(() => sleep(600), 0)
  await rec.hold(0.2)
  await rec.click(page.locator('#quotation-po-customer-no'), { ms: 450 })
  await rec.type('PO-DMY-0412', 0.05)
  await rec.hold(0.25)
  await rec.click(tabButton(page, 'Invoice'), { ms: 550 })
  await rec.wait(() => dataRows(page).first().waitFor({ timeout: 180_000 }), 600)
  await rec.hold(0.2)
  await rec.keys(['F5', 'muat ulang'])
  await rec.hold(0.45)
  await rec.wait(async () => {
    await page.reload({ waitUntil: 'domcontentloaded' })
    await appReady(page)
    await dataRows(page).first().waitFor({ timeout: 180_000 })
    await sleep(1500)
  }, 0)
  await rec.hold(0.3)
  await rec.click(tabButton(page, 'Quotation'), { ms: 550 })
  await rec.wait(() => page.getByText('Draft dipulihkan').first().waitFor({ timeout: 180_000 }), 1200)
  rec.mark('poster')
  await rec.hold(0.3)
  await rec.move(page.getByText('Draft dipulihkan').first(), 600)
  await rec.hold(0.9)
  await rec.stop()
}

/** Raphael: respons model disadap, bentuknya mengikuti RaphaelChat.tsx + raphael-chat.ts/raphael-plans.ts/raphael-tools.ts. */
async function mockRaphael(page, conversationId) {
  const name = 'Kunci Torsi 1/2 inci (Demo)'
  const planId = '6f1c2b8e-4a7d-4e55-9a3b-2d5f0c7e91a4'
  const messageId = 'demo-msg-assistant-1'
  const now = Date.now()
  const items = [
    { label: 'Nama', after: name },
    { label: 'Tipe', after: 'Item' },
    { label: 'Satuan', after: 'UNIT · Unit' },
    { label: 'Kode produk', after: 'Dibuat otomatis oleh ERP saat disimpan' },
  ]
  const plan = { id: planId, version: 1, title: `Buat produk ${name}`, items, expiresAt: new Date(now + 30 * 60_000).toISOString() }
  const reply = 'Periksa perubahan pada draf di bawah. Data baru disimpan setelah Anda menyetujui.\n\n- Harga beli/DPP tidak saya isi karena belum ada datanya; sebutkan bila mau diisi.'
  const summary = `Draf disiapkan: ${plan.title} (${items.map((i) => `${i.label}: ${i.after}`).join('; ')})`
  const applied = { message: `Produk PRD-001 · ${name} tersimpan.`, links: [{ label: 'Buka produk', url: '/products' }] }
  let state = 'idle'
  let userMessage = ''
  // Gerbang: respons ditahan sampai perekam selesai menangkap keadaan "sedang berpikir".
  const gate = () => { let open; const p = new Promise((r) => { open = r }); return { p, open } }
  const gates = { chat: gate(), apply: gate() }
  const ok = (data) => ({ status: 200, contentType: 'application/json', body: JSON.stringify({ status: 'success', data }) })
  await page.route('**/api/v1/raphael/chat', async (route) => {
    userMessage = JSON.parse(route.request().postData() || '{}').message ?? ''
    await gates.chat.p
    state = 'drafted'
    await route.fulfill(ok({ reply, plan, conversationId, messageId }))
  })
  await page.route(`**/api/v1/raphael/plans/${planId}/apply`, async (route) => {
    await gates.apply.p
    state = 'applied'
    await route.fulfill(ok(applied))
  })
  await page.route('**/api/v1/raphael/history**', async (route) => {
    if (state !== 'applied') return route.continue()
    const at = Date.now()
    await route.fulfill(ok({
      conversationId,
      messages: [
        { id: 'demo-msg-user-1', role: 'user', content: userMessage, at: at - 4000 },
        { id: messageId, role: 'assistant', content: `${reply}\n${summary}`, at: at - 3000, plan: { ...plan, status: 'applied' } },
        { id: 'demo-msg-assistant-2', role: 'assistant', content: applied.message, at, links: applied.links },
      ],
    }))
  })
  return { release: (k) => gates[k].open() }
}

CLIPS.raphael = async (page, rec) => {
  // Percakapan nyata (tanpa model) agar konteks/riwayat tetap dari server; hanya chat/apply/riwayat-sesudah-apply yang disadap.
  const conv = await api(page, 'POST', '/raphael/conversations', {})
  const conversationId = conv.data?.id
  if (!conversationId) throw new Error(`gagal membuat percakapan Raphael (HTTP ${conv.status})`)
  const mock = await mockRaphael(page, conversationId)
  await openFromSidebar(page, 'Produk')
  await sleep(800)
  await rec.start()
  await rec.keys(['Alt', 'R'])
  await rec.hold(0.5)
  await page.keyboard.press('Alt+KeyR')
  const input = page.getByRole('textbox', { name: 'Pesan untuk Raphael', exact: true })
  await rec.wait(() => input.waitFor({ timeout: 120_000 }), 1200)
  await rec.keys(null)
  await rec.hold(0.3)
  await rec.type('Tambah produk Kunci Torsi 1/2 inci (Demo), satuan unit', 0.03)
  await rec.hold(0.25)
  await page.keyboard.press('Enter')
  await rec.wait(() => sleep(500), 0)
  await rec.hold(0.7)
  mock.release('chat')
  const card = page.locator('section[aria-label="Pratinjau tindakan"]').last()
  await rec.wait(() => card.waitFor({ timeout: 60_000 }), 800)
  await rec.hold(1.0)
  await rec.click(card.getByRole('button', { name: 'Apply', exact: true }), { ms: 550 })
  await rec.wait(() => sleep(300), 0)
  await rec.hold(0.3)
  mock.release('apply')
  await rec.wait(() => page.getByText('tersimpan.', { exact: false }).last().waitFor({ timeout: 60_000 }), 800)
  rec.mark('poster')
  await rec.hold(1.3)
  await rec.stop()
}

CLIPS.search = async (page, rec) => {
  await openFromSidebar(page, 'Invoice')
  await sleep(1000)
  await rec.start()
  await rec.keys(['⌘', 'K'])
  await rec.hold(0.45)
  await page.keyboard.press('Meta+KeyK')
  await rec.wait(() => sleep(1200), 0)
  await rec.hold(0.15)
  await rec.type('DMYP01', 0.17)
  await rec.keys(null)
  const hit = page.getByRole('option', { name: /DMY-P01/ }).first()
  await rec.wait(() => hit.waitFor({ timeout: 180_000 }), 800)
  rec.mark('poster')
  await rec.hold(0.6)
  await rec.move(hit, 600)
  await rec.hold(0.5)
  await rec.click(hit, { ms: 150 })
  await rec.wait(async () => {
    await page.getByRole('listbox', { name: 'Hasil pencarian' }).waitFor({ state: 'hidden', timeout: 60_000 }).catch(() => {})
    await sleep(6000)
  }, 0)
  await rec.hold(1.2)
  await rec.stop()
}

CLIPS.guide = async (page, rec) => {
  // Pemanasan: halaman Customer dibuka lalu ditutup dulu (chunk + data sudah dimuat). Tanpa ini, saat mesin
  // tidak sibuk, intent "?new=1&name=" kadang hilang dan form Tambah Customer tidak terbuka (lihat laporan).
  await openFromSidebar(page, 'Customer')
  await page.getByRole('button', { name: 'Tutup tab Customer', exact: true }).click()
  await sleep(800)
  await openQuotationForm(page)
  await rec.start()
  await rec.click(page.locator('#quotation-customer-search'), { ms: 500, hold: 0.1 })
  await rec.type('PT Arunika Sejahtera (Demo)', 0.045)
  const action = page.getByTestId('combo-empty-action').first()
  await rec.wait(() => action.waitFor({ timeout: 120_000 }), 500)
  await rec.hold(0.9)
  await rec.click(action, { ms: 550 })
  const nameField = page.getByRole('dialog').getByRole('textbox').first()
  await rec.wait(async () => {
    await page.getByRole('dialog').first().waitFor({ timeout: 180_000 })
    await page.waitForFunction(() => [...document.querySelectorAll('[role=dialog] input')].some((i) => i.value.includes('Arunika')), null, { timeout: 120_000 })
  }, 1000)
  rec.mark('poster')
  await rec.hold(0.3)
  await rec.move(nameField, 650)
  await rec.hold(1.2)
  await rec.stop()
}

async function recordClip(name) {
  const browser = await launch()
  try {
    const { ctx, page } = await openApp(browser)
    const rec = new Recorder(page, name)
    log(`rekam ${name}`)
    await CLIPS[name](page, rec)
    log(`${name}: ${rec.frames.length} bingkai, panjang ${rec.t.toFixed(2)} s, poster ${rec.marks.poster?.toFixed(2)} s`)
    writeFileSync(join(rec.dir, 'timeline.json'), JSON.stringify({ length: rec.t, marks: rec.marks, frames: rec.frames }, null, 1))
    encode(rec)
    await ctx.close()
  } finally { await browser.close() }
}

// ── Gambar diam ────────────────────────────────────────────────────────────────────────────────────────────────
const STILLS = {}

async function still(name, fn, { width = 1440, height = 900, scale = 1.2, collapse = true } = {}) {
  const browser = await launch()
  try {
    const { ctx, page } = await openApp(browser, { width, height, scale, overlay: false })
    mkdirSync(SHOTS, { recursive: true })
    if (collapse) { await page.getByRole('button', { name: 'Collapse sidebar' }).click(); await sleep(600) }
    await fn(page, join(SHOTS, `still-${name}.png`))
    await ctx.close()
  } finally { await browser.close() }
}

/** Hero: dimensi & kualitas sama dengan teams-overview.webp (1988x1085, webp q80) = viewport 1420x775 pada DPR 1,4. */
STILLS.hero = () => still('hero', async (page, png) => {
  for (const label of ['Sales Order', 'Invoice', 'Customer']) await openFromSidebar(page, label)
  await tabButton(page, 'Home').click()
  await dashboardYear(page)
  await page.mouse.move(1410, 765)
  await page.screenshot({ path: png })
  writeWebp(png, join(OUT_IMG, 'erp-overview.webp'), 1988, 1085)
}, { width: 1420, height: 775, scale: 1.4, collapse: false })

/** Potongan bento: area 800x500 CSS pada DPR 1,2 = 960x600 px (tanpa resample). */
async function crop(page, png, name, x, y) {
  const vp = page.viewportSize()
  const clip = { x: Math.max(0, Math.min(Math.round(x), vp.width - 800)), y: Math.max(0, Math.min(Math.round(y), vp.height - 500)), width: 800, height: 500 }
  await page.mouse.move(vp.width - 2, vp.height - 2)
  await sleep(300)
  await page.screenshot({ path: png, clip })
  writeWebp(png, join(OUT_IMG, `erp-tidy-${name}.webp`), 960, 600)
}

const headerBox = async (page, label) => page.locator('table:visible thead th').filter({ has: page.getByRole('button', { name: label, exact: true }) }).first().boundingBox()

/** Tabel: kolom Tanggal s/d Total daftar Invoice (uang rata kanan, header tetap). */
STILLS.table = () => still('table', async (page, png) => {
  await openFromSidebar(page, 'Invoice')
  await sleep(2500)
  const a = await headerBox(page, 'Tanggal')
  const b = await headerBox(page, 'Total')
  await crop(page, png, 'table', Math.min(a.x, b.x + b.width + 14 - 800), a.y - 1)
})

/** Filter per kolom: popover Status terbuka di daftar Invoice. */
STILLS.filter = () => still('filter', async (page, png) => {
  await openFromSidebar(page, 'Invoice')
  await sleep(2000)
  await page.getByRole('button', { name: 'Filter Status', exact: true }).click()
  const pop = page.getByTestId('col-filter-pop-status')
  await pop.waitFor({ timeout: 60_000 })
  // Centang "Terkirim": daftar tersaring + chip filter aktif tampil, popover tetap terbuka.
  await pop.getByText('Terkirim', { exact: true }).click()
  await dataRows(page).first().waitFor({ timeout: 180_000 })
  await sleep(2500)
  const box = await pop.boundingBox()
  const c = await headerBox(page, 'Customer')
  await crop(page, png, 'filter', Math.max(c.x + 2, box.x + box.width + 20 - 800), c.y - 110)
})

const IMPORT_CSV = `Nama,Alamat,Kota,Telepon,Email,PIC
PT Bintang Laut Perkasa (Demo),Jl. Pelabuhan No. 8,Surabaya,031-0000-111,pengadaan@bintanglaut.example,Rina (Demo)
CV Lembah Hijau Mandiri (Demo),Jl. Raya Lembang No. 21,Bandung,022-0000-212,admin@lembahhijau.example,Dodi (Demo)
PT Gerbang Timur Logistik (Demo),Kawasan Industri Blok C-4,Makassar,0411-000-313,ops@gerbangtimur.example,Sari (Demo)
,Jl. Merdeka No. 5,Semarang,024-0000-414,,Bayu (Demo)
PT Cakrawala Energi Hijau (Demo),Jl. Gatot Subroto Kav. 9,Jakarta,021-0000-515,keuangan@cakrawala.example,Wulan (Demo)
`

/** Import: pratinjau dry-run file contoh (4 valid, 1 error); tidak ada yang disimpan. */
STILLS.import = () => still('import', async (page, png) => {
  const file = join(WORK, 'data/customer-baru.csv')
  writeFileSync(file, IMPORT_CSV)
  await openFromSidebar(page, 'Customer')
  await page.getByRole('button', { name: 'Import Customer' }).click()
  await page.getByTestId('import-file').setInputFiles(file)
  await page.getByRole('button', { name: 'Periksa file (pratinjau)' }).click()
  const dialog = page.getByRole('dialog', { name: 'Import Customer' })
  await dialog.getByText('valid', { exact: false }).first().waitFor({ timeout: 180_000 })
  await sleep(1500)
  const d = await dialog.boundingBox()
  const btn = await dialog.getByRole('button', { name: 'Periksa file (pratinjau)' }).boundingBox()
  await crop(page, png, 'import', d.x + d.width / 2 - 400, btn.y - 70)
})

/** Cetak: PDF invoice asli dari backend (kop + penanda tangan), dirender pdftoppm lalu ditata di kanvas netral. */
STILLS.print = () => still('print', async (page, png) => {
  const [[id]] = demoRows(`SELECT id FROM "Invoice" WHERE number = 'DMY/INV/2026/0096'`)
  const pdf = await page.evaluate(async (invoiceId) => {
    const auth = JSON.parse(localStorage.getItem('auth-storage') || '{}').state || {}
    const site = JSON.parse(sessionStorage.getItem('active-site') || '{}').state?.site?.key
    const res = await fetch(`/api/v1/print/invoice/${invoiceId}`, { headers: { Authorization: `Bearer ${auth.token}`, ...(site && { 'X-Active-Site': site }) } })
    const buf = new Uint8Array(await res.arrayBuffer())
    let bin = ''
    for (let i = 0; i < buf.length; i += 0x8000) bin += String.fromCharCode(...buf.subarray(i, i + 0x8000))
    return { status: res.status, b64: btoa(bin) }
  }, id)
  if (pdf.status !== 200) throw new Error(`cetak invoice gagal: HTTP ${pdf.status}`)
  const pdfFile = join(SHOTS, 'invoice-demo.pdf')
  writeFileSync(pdfFile, Buffer.from(pdf.b64, 'base64'))
  const r = spawnSync('pdftoppm', ['-r', '160', '-png', '-f', '1', '-l', '1', '-singlefile', pdfFile, join(SHOTS, 'invoice-demo')])
  if (r.status !== 0) throw new Error('pdftoppm gagal')
  const img = readFileSync(join(SHOTS, 'invoice-demo.png')).toString('base64')
  await page.setViewportSize({ width: 800, height: 500 })
  await page.setContent(`<!doctype html><html><body style="margin:0;width:800px;height:500px;overflow:hidden;background:#eef1f6">
    <div style="position:absolute;left:140px;top:34px;width:520px;box-shadow:0 1px 2px rgba(15,23,42,.08),0 12px 32px rgba(15,23,42,.14);border-radius:4px;overflow:hidden;background:#fff">
    <img src="data:image/png;base64,${img}" style="display:block;width:520px"></div></body></html>`)
  await sleep(500)
  await crop(page, png, 'print', 0, 0)
}, { collapse: true })

/** Approval berjenjang: Pengaturan -> Persetujuan (langkah, pemberi persetujuan; kolom pengganti disembunyikan). */
STILLS.approval = () => still('approval', async (page, png) => {
  await page.keyboard.press('Meta+KeyK')
  await page.keyboard.type('aturan persetujuan', { delay: 40 })
  const hit = page.getByRole('option', { name: /Persetujuan dokumen/ }).first()
  await hit.waitFor({ timeout: 180_000 })
  await hit.click()
  const po = page.getByRole('heading', { name: /Purchase Order/i }).first()
  await po.waitFor({ timeout: 180_000 })
  await sleep(2500)
  await po.evaluate((el) => el.scrollIntoView({ block: 'start' }))
  await sleep(800)
  // Pengganti approver belum live di aplikasi produksi: sembunyikan kolom "Pengganti" (header + sel) lewat CSS/JS yang
  // disuntikkan ke halaman saat merekam; kode aplikasi salinan tidak diubah. Display none, jadi kolom lain rapat tanpa celah.
  await page.evaluate(() => {
    for (const th of document.querySelectorAll('th')) {
      if (th.textContent?.trim() !== 'Pengganti') continue
      const idx = th.cellIndex
      const table = th.closest('table')
      for (const row of table.rows) { const c = row.cells[idx]; if (c) c.style.display = 'none' }
    }
  })
  await sleep(300)
  const p = await po.boundingBox()
  // Bagian Purchase Order: 2 langkah (General Manager -> Direktur), kolom Pengganti disembunyikan di atas.
  await crop(page, png, 'approval', p.x - 24, p.y - 26)
}, { width: 900, height: 900 })

/** PPN + Coretax: halaman PPN & e-Faktur (alur XML Coretax, daftar faktur keluaran). */
STILLS.coretax = () => still('coretax', async (page, png) => {
  await sidebarItem(page, 'PPN / e-Faktur').click()
  await page.getByRole('button', { name: 'Export XML Bulk' }).waitFor({ timeout: 180_000 })
  await sleep(3500)
  const t = await page.getByRole('heading', { name: 'PPN & e-Faktur' }).boundingBox()
  await crop(page, png, 'coretax', t.x - 12, t.y - 16)
}, { width: 880, height: 900 })

// ── Data tambahan demo (seed dummy tidak membuat SO) ──────────────────────────────────────────────
function demoRows(sql) {
  const r = spawnSync(process.execPath, [join(new URL('.', import.meta.url).pathname, 'demo-db.mjs'), 'sql', 'demo', sql], { encoding: 'utf8' })
  if (r.status !== 0) throw new Error(r.stderr)
  return r.stdout.trim().split('\n').filter(Boolean).map((l) => l.split('\t'))
}

/**
 * Data tambahan lewat API backend demo (validasi service asli; backend salinan memakai DATABASE_URL demo):
 * gudang per site + kontrak aktif per project (syarat SO), 14 Sales Order Nov–Des 2026 (setengahnya disetujui),
 * persetujuan dokumen dinyalakan.
 * Idempoten: bagian yang sudah ada dilewati.
 */
async function seedDemoExtras() {
  const projects = demoRows('SELECT p.id, p."customerId" FROM "Project" p ORDER BY p.code')
  const products = demoRows(`SELECT id, "itemType", "defaultModalPrice" FROM "Product" WHERE code LIKE 'DMY-%' ORDER BY code`)
  const items = products.filter((p) => p[1] === 'ITEM')
  const services = products.filter((p) => p[1] === 'SERVICE')
  const price = (p) => Math.round(Number(p[2]) * 1.25 / 1000) * 1000
  const browser = await launch()
  try {
    const { page } = await openApp(browser, { overlay: false })
    // Gudang per site (syarat kontrak), lalu kontrak aktif per project (syarat SO). Layanan contoh dari `demo-db.mjs prep-recording`.
    const withWarehouse = new Set(demoRows(`SELECT "projectId" FROM "Warehouse" WHERE "projectId" IS NOT NULL AND "isActive"`).map((r) => r[0]))
    const codes = new Map(demoRows('SELECT id, code, name FROM "Project"').map((r) => [r[0], r.slice(1)]))
    for (const [projectId] of projects) {
      if (withWarehouse.has(projectId)) continue
      const [code, name] = codes.get(projectId)
      const base = name.replace(/ \(Demo\)$/, '')
      const w = await api(page, 'POST', '/warehouses', { code: `WH-${code}`, name: `${base.startsWith('Gudang') ? base : `Gudang ${base}`} (Demo)`, projectId })
      if (w.status >= 300) throw new Error(`gudang gagal: HTTP ${w.status} ${w.message ?? ''}`)
    }
    const withContract = new Set(demoRows(`SELECT "projectId" FROM "SalesContract" WHERE status = 'ACTIVE'`).map((r) => r[0]))
    for (const [projectId, customerId] of projects) {
      if (withContract.has(projectId)) continue
      const c = await api(page, 'POST', '/sales-contracts', {
        customerId, projectId, startDate: '2026-11-01', endDate: '2027-10-31', taxType: 'PPN_EXCLUDED', ppnRate: 11,
        lines: [{ serviceId: 'demo-svc-pemeliharaan', serviceItemId: 'demo-sitem-kunjungan', unitPrice: 1_850_000 }],
      })
      if (c.status >= 300) throw new Error(`kontrak gagal: HTTP ${c.status} ${c.message ?? ''} ${JSON.stringify(c.details ?? '').slice(0, 300)}`)
      const a = await api(page, 'PATCH', `/sales-contracts/${c.data.id}/status`, { status: 'ACTIVE' })
      if (a.status >= 300) throw new Error(`aktivasi kontrak gagal: HTTP ${a.status} ${a.message ?? ''}`)
    }
    log(`kontrak aktif: ${projects.length} project`)
    // Pengganti approver belum live di aplikasi produksi: tidak diisi (kolomnya juga disembunyikan di gambar approval).
    const st = await api(page, 'PUT', '/approvals/settings', { approvalEnabled: true })
    log(`persetujuan dokumen aktif: HTTP ${st.status}`)
    const [[count]] = demoRows('SELECT count(*) FROM "SalesOrder"')
    if (Number(count) > 0) { log(`SO sudah ada (${count}), dilewati`); return }
    const created = []
    for (let i = 0; i < 14; i++) {
      const [projectId, customerId] = projects[i % projects.length]
      const day = 2 + ((i * 3) % 27)
      const month = i < 7 ? '11' : '12'
      const orderDate = `2026-${month}-${String(Math.min(day, month === '12' ? 14 : 30)).padStart(2, '0')}`
      const service = i % 3 === 2
      const pool = service ? services : items
      const lines = [0, 1, 2].slice(0, 1 + (i % 3)).map((k) => {
        const p = pool[(i * 2 + k * 5) % pool.length]
        return { productId: p[0], qty: service ? 1 + ((i + k) % 3) : 2 + ((i * 7 + k * 3) % 9), unitPrice: price(p), serviceDate: orderDate }
      })
      const body = { customerId, projectId, orderDate, sections: [{ salesTypeId: service ? 'salestype_general_service' : 'salestype_general', lines }] }
      const r = await api(page, 'POST', '/sales-orders', body)
      if (r.status >= 300) throw new Error(`SO ${i + 1} gagal: HTTP ${r.status} ${r.message ?? ''} ${JSON.stringify(r.details ?? '').slice(0, 400)}`)
      created.push(r.data?.id)
    }
    const approve = created.filter((_, i) => i % 2 === 0)
    const r = await api(page, 'POST', '/sales-orders/approve-bulk', { ids: approve })
    log(`SO dibuat: ${created.length}; disetujui: ${approve.length} (HTTP ${r.status})`)
  } finally { await browser.close() }
}

// ── Eksplorasi (bantu menyusun skrip) ─────────────────────────────────────────────────────────────────────────
async function explore(name) {
  const browser = await launch()
  try {
    const { page } = await openApp(browser, { overlay: false, scale: Number(process.env.EXPLORE_SCALE || 1) })
    mkdirSync(SHOTS, { recursive: true })
    const shot = async (n) => { await page.screenshot({ path: join(SHOTS, `${name}-${n}.png`) }); log(`shot ${name}-${n}`) }
    const mod = await import(join(WORK, `explore-${name}.mjs`))
    await mod.default({ page, shot, sleep, log, api, openFromSidebar, sidebarItem, tabButton, dataRows, demoRows, BASE, WORK })
  } finally { await browser.close() }
}

// ── CLI ────────────────────────────────────────────────────────────────────────────────────────────────────────
const [cmd, arg = 'all'] = process.argv.slice(2)
try {
  if (cmd === 'session') await makeSession()
  else if (cmd === 'seed-demo') await seedDemoExtras()
  else if (cmd === 'clip') for (const n of arg === 'all' ? Object.keys(CLIPS) : arg.split(',')) await recordClip(n)
  else if (cmd === 'encode') for (const n of arg === 'all' ? Object.keys(CLIPS) : arg.split(',')) {
    // Susun ulang MP4 + poster dari bingkai yang sudah direkam (<WORK>/rec/<nama>/timeline.json), tanpa merekam ulang.
    const dir = join(RAW, n)
    const tl = JSON.parse(readFileSync(join(dir, 'timeline.json'), 'utf8'))
    encode({ name: n, dir, frames: tl.frames, marks: tl.marks, t: tl.length })
  }
  else if (cmd === 'stills') for (const n of arg === 'all' ? Object.keys(STILLS) : arg.split(',')) await STILLS[n]()
  else if (cmd === 'explore') await explore(arg)
  else { console.error('perintah: session | seed-demo | clip <nama|all> | encode <nama|all> | stills <nama|all> | explore <nama>'); process.exit(1) }
} catch (e) {
  console.error(String(e?.stack || e).slice(0, 1200))
  process.exit(1)
}
