"""Ilustrasi mockup perangkat untuk proyek portofolio yang belum punya tangkapan layar asli.
Menggantikan sampul ikon ASCII: tiap proyek digambar sebagai perangkat yang memang diserahkan (layar POS + CCTV, peta armada +
radio VHF, kios layanan, dst.), berdasarkan deskripsi proyek di scripts/portofolio_data.py.

Keluaran:
  assets/img/portofolio/mockup/<slug>.svg   latar transparan (kartu, hero detail)
  assets/img/portofolio/mockup/<slug>.webp  latar lavender 1600x1000 (og:image), dibuat bila rsvg-convert + Pillow tersedia

Isi layar sengaja generik: tanpa logo/nama klien, angka hanya nilai contoh UI (bukan statistik proyek).
Dijalankan oleh scripts/build_all.sh sebelum build_portofolio.py."""
import pathlib, shutil, subprocess, sys

root = pathlib.Path(__file__).resolve().parent.parent
OUT = root / 'assets/img/portofolio/mockup'
W, H = 1600, 1000

INK, TEXT, MUTED, LINE, ACC, DEEP, TINT = '#10224F', '#3B4366', '#8A93AD', '#E9E5F6', '#7C5CE8', '#5B3FC4', '#F3F0FD'
OK, WARN, BAD, BLUE, TEAL = '#22A06B', '#F2A93B', '#E5484D', '#3B82F6', '#14B8A6'
BEZEL, BEZEL2 = '#171B28', '#2B3142'
FONT = "'Plus Jakarta Sans','Inter','Helvetica Neue',Arial,sans-serif"


class S:
    """Pengumpul elemen SVG dengan id klip unik per gambar."""
    def __init__(self, slug):
        self.slug, self.parts, self.defs, self.n = slug, [], [], 0

    def add(self, s):
        self.parts.append(s)

    def uid(self, p):
        self.n += 1
        return f'{self.slug[:6]}{p}{self.n}'

    def svg(self, bg=None):
        back = f'<rect width="{W}" height="{H}" fill="url(#bgfill)"/>' if bg else ''
        bgdef = ('<linearGradient id="bgfill" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F6F3FE"/>'
                 '<stop offset="1" stop-color="#ECE6FD"/></linearGradient>') if bg else ''
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}">'
                f'<defs>{bgdef}<filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feGaussianBlur in="SourceAlpha" stdDeviation="18"/>'
                f'<feOffset dy="22"/><feComponentTransfer><feFuncA type="linear" slope=".22"/></feComponentTransfer>'
                f'<feFlood flood-color="#2B1E6E"/><feComposite operator="in" in2="SourceAlpha"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
                f'<linearGradient id="alu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E4E6EC"/><stop offset=".6" stop-color="#C3C7D0"/><stop offset="1" stop-color="#9AA0AC"/></linearGradient>'
                f'{"".join(self.defs)}</defs>{back}{"".join(self.parts)}</svg>')


def esc(t):
    return str(t).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def T(x, y, s, size=14, w=600, fill=INK, anchor='start', extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}"{extra}>{esc(s)}</text>'


def R(x, y, w, h, rx=0, fill='#fff', stroke=None, sw=1, extra=''):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"{st}{extra}/>'


def bar(x, y, w, h=7, fill='#E3E6EE'):
    return R(x, y, w, h, h / 2, fill)


def C(x, y, r, fill, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"{extra}/>'


def chip(x, y, label, color, size=11):
    w = len(label) * size * .62 + 16
    return R(x, y, w, size + 10, (size + 10) / 2, color, extra=' fill-opacity=".14"') + T(x + w / 2, y + size + 3, label, size, 700, color, 'middle')


# ── Bingkai perangkat ──────────────────────────────────────────────────────────
def clip(s, x, y, w, h, r):
    i = s.uid('c')
    s.defs.append(f'<clipPath id="{i}"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}"/></clipPath>')
    return i


def screen(s, x, y, w, h, r, fn, bg='#fff'):
    i = clip(s, x, y, w, h, r)
    s.add(f'<g clip-path="url(#{i})">{R(x, y, w, h, 0, bg)}')
    fn(s, x, y, w, h)
    s.add('</g>')


def laptop(s, x, y, w, fn):
    h = w * .63
    b = w * .022
    s.add(f'<g filter="url(#sh)">')
    s.add(R(x, y, w, h, w * .022, BEZEL) + R(x + 2, y + 2, w - 4, h - 4, w * .02, 'none', BEZEL2, 2))
    s.add(C(x + w / 2, y + b * .55, 3, '#3A4152'))
    s.add('</g>')
    screen(s, x + b, y + b * 1.15, w - 2 * b, h - b * 2.1, 4, fn)
    bx, by, bw = x - w * .075, y + h, w * 1.15
    s.add(f'<g filter="url(#sh)"><path d="M{bx:.1f} {by:.1f}h{bw:.1f}l-{w*.012:.1f} {w*.03:.1f}q-4 6-12 6H{bx+w*.012+12:.1f}q-8 0-12-6z" fill="url(#alu)"/></g>')
    s.add(R(x + w / 2 - w * .08, by, w * .16, w * .009, 3, '#9CA1AD'))


def monitor(s, x, y, w, h, fn, stand=True):
    b = 14
    if stand:
        s.add(f'<g filter="url(#sh)"><path d="M{x+w/2-w*.05:.1f} {y+h-4:.1f}h{w*.1:.1f}l{w*.015:.1f} {h*.16:.1f}h-{w*.13:.1f}z" fill="url(#alu)"/>'
              f'{R(x + w / 2 - w * .13, y + h + h * .155, w * .26, 12, 6, "url(#alu)")}</g>')
    s.add(f'<g filter="url(#sh)">{R(x, y, w, h, 16, BEZEL)}</g>')
    screen(s, x + b, y + b, w - 2 * b, h - 2 * b, 4, fn)


def tablet(s, x, y, w, h, fn):
    b = min(w, h) * .045
    s.add(f'<g filter="url(#sh)">{R(x, y, w, h, b * 1.6, BEZEL)}{R(x + 2, y + 2, w - 4, h - 4, b * 1.5, "none", BEZEL2, 2)}</g>')
    screen(s, x + b, y + b, w - 2 * b, h - 2 * b, b * .6, fn)


def phone(s, x, y, w, h, fn):
    b = w * .045
    s.add(f'<g filter="url(#sh)">{R(x, y, w, h, w * .16, BEZEL)}{R(x + 2, y + 2, w - 4, h - 4, w * .15, "none", BEZEL2, 2)}</g>')
    screen(s, x + b, y + b, w - 2 * b, h - 2 * b, w * .12, fn)
    s.add(R(x + w / 2 - w * .16, y + b + 8, w * .32, w * .085, w * .04, BEZEL))


def status_bar(s, x, y, w, dark=False):
    c = '#fff' if dark else INK
    s.add(T(x + 22, y + 26, '09:41', 13, 700, c))
    s.add(R(x + w - 46, y + 15, 24, 11, 3, 'none', c, 1.4) + R(x + w - 43, y + 18, 15, 5, 1, c))


# ── Primitif UI ────────────────────────────────────────────────────────────────
def app_top(s, x, y, w, title, sub='', h=46):
    s.add(R(x, y, w, h, 0, '#fff') + f'<line x1="{x}" y1="{y+h}" x2="{x+w}" y2="{y+h}" stroke="{LINE}"/>')
    s.add(R(x + 16, y + h / 2 - 9, 18, 18, 5, ACC) + T(x + 42, y + h / 2 + 5, title, 14, 800))
    if sub:
        s.add(T(x + w - 16, y + h / 2 + 4, sub, 11, 600, MUTED, 'end'))


def side_nav(s, x, y, h, items, active=0, w=150):
    s.add(R(x, y, w, h, 0, '#FAFAFD') + f'<line x1="{x+w}" y1="{y}" x2="{x+w}" y2="{y+h}" stroke="{LINE}"/>')
    for i, it in enumerate(items):
        yy = y + 18 + i * 34
        if i == active:
            s.add(R(x + 10, yy - 4, w - 20, 28, 8, TINT))
        s.add(R(x + 20, yy + 4, 12, 12, 3, ACC if i == active else '#C9CEDC'))
        s.add(T(x + 40, yy + 15, it, 12, 700 if i == active else 500, DEEP if i == active else TEXT))


def card(s, x, y, w, h, r=10):
    s.add(R(x, y, w, h, r, '#fff', LINE, 1.2))


def kpi(s, x, y, w, h, label, value, color=ACC, unit=''):
    card(s, x, y, w, h)
    s.add(R(x, y + 10, 3, h - 20, 1.5, color))
    s.add(T(x + 14, y + 22, label, 11, 600, MUTED))
    s.add(T(x + 14, y + h - 14, value, 22, 800, INK) + (T(x + 16 + len(value) * 13.2, y + h - 14, unit, 12, 600, MUTED) if unit else ''))


def line_chart(s, x, y, w, h, series, colors, grid=4, band=None):
    for i in range(grid + 1):
        yy = y + h * i / grid
        s.add(f'<line x1="{x}" y1="{yy:.1f}" x2="{x+w}" y2="{yy:.1f}" stroke="#EEF0F5"/>')
    if band:
        s.add(R(x, y + h * band[0], w, h * (band[1] - band[0]), 0, BAD, extra=' fill-opacity=".06"'))
        s.add(f'<line x1="{x}" y1="{y+h*band[1]:.1f}" x2="{x+w}" y2="{y+h*band[1]:.1f}" stroke="{BAD}" stroke-dasharray="6 5" stroke-opacity=".6"/>')
    for pts, c in zip(series, colors):
        n = len(pts)
        d = ' '.join(f'{"M" if i == 0 else "L"}{x + w * i / (n - 1):.1f} {y + h * (1 - v):.1f}' for i, v in enumerate(pts))
        s.add(f'<path d="{d} L{x+w} {y+h} L{x} {y+h}Z" fill="{c}" fill-opacity=".08"/>')
        s.add(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>')


def bars(s, x, y, w, h, vals, color=ACC):
    n = len(vals)
    bw = w / n * .56
    for i, v in enumerate(vals):
        bx = x + w * i / n + (w / n - bw) / 2
        s.add(R(bx, y + h * (1 - v), bw, h * v, 4, color, extra=f' fill-opacity="{.45 + .55 * (i == n - 1)}"'))


def map_base(s, x, y, w, h, river=None, roads=(), patches=()):
    s.add(R(x, y, w, h, 0, '#EEF0E6'))
    for px, py, pw, ph, c in patches:
        s.add(f'<ellipse cx="{x+w*px:.1f}" cy="{y+h*py:.1f}" rx="{w*pw:.1f}" ry="{h*ph:.1f}" fill="{c}"/>')
    for d, sw in roads:
        s.add(f'<path d="{d}" fill="none" stroke="#D9DBD0" stroke-width="{sw+3}" stroke-linecap="round" stroke-linejoin="round"/>'
              f'<path d="{d}" fill="none" stroke="#FFFFFF" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')
    if river:
        s.add(f'<path d="{river}" fill="none" stroke="#A9CBEA" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>'
              f'<path d="{river}" fill="none" stroke="#BCD8F1" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>')


def pin(s, x, y, color, r=9):
    s.add(C(x, y, r + 6, color, ' fill-opacity=".18"') + C(x, y, r, color, ' stroke="#fff" stroke-width="3"'))


def truck(s, x, y, color, label=''):
    s.add(f'<g transform="translate({x:.1f} {y:.1f})">{R(-17, -12, 34, 24, 7, color, "#fff", 2.5)}'
          f'<path d="M-9 4h11v-8h-11z M3 4h6v-5l-3-3h-3z" fill="#fff"/></g>')
    if label:
        s.add(R(x + 20, y - 11, len(label) * 7.4 + 12, 22, 6, '#fff', LINE) + T(x + 26, y + 4, label, 11, 700, INK))


def boat(s, x, y, color, label=''):
    ring = ' stroke="#fff" stroke-width="2.5"'
    s.add(f'<g transform="translate({x:.1f} {y:.1f})">{C(0, 0, 17, color, ring)}'
          f'<path d="M-9 1h18l-4 6h-10z M-4 -1v-8h7l3 8z" fill="#fff"/></g>')
    if label:
        s.add(R(x + 20, y - 11, len(label) * 7.4 + 12, 22, 6, '#fff', LINE) + T(x + 26, y + 4, label, 11, 700, INK))


def list_rows(s, x, y, w, rows, rh=42, dot=True):
    for i, (a, b, c) in enumerate(rows):
        yy = y + i * rh
        if i:
            s.add(f'<line x1="{x}" y1="{yy:.1f}" x2="{x+w}" y2="{yy:.1f}" stroke="#F0F1F6"/>')
        if dot:
            s.add(C(x + 8, yy + rh / 2, 5, c))
        s.add(T(x + (22 if dot else 0), yy + rh / 2 + 4, a, 12, 700, INK))
        s.add(T(x + w, yy + rh / 2 + 4, b, 11, 600, c, 'end'))


# ── Perangkat keras pendamping ─────────────────────────────────────────────────
def handheld_radio(s, x, y, sc=1.0, lcd='CH 16', marine=True):
    """Radio genggam (VHF marine / walkie talkie). x,y = sudut kiri atas badan."""
    w, h = 118 * sc, 300 * sc
    s.add(f'<g filter="url(#sh)">')
    s.add(R(x + w * .68, y - 120 * sc, 14 * sc, 132 * sc, 7 * sc, '#22262F'))          # antena
    s.add(R(x + w * .18, y - 22 * sc, 16 * sc, 30 * sc, 4 * sc, '#2E3340'))           # kenop
    s.add(R(x, y, w, h, 24 * sc, '#2A2F3B') + R(x + 4 * sc, y + 4 * sc, w - 8 * sc, h - 8 * sc, 21 * sc, 'none', '#3C4252', 2))
    if marine:
        s.add(R(x, y + h * .56, w, h * .1, 0, '#F2A93B'))
    s.add('</g>')
    s.add(R(x + 14 * sc, y + 22 * sc, w - 28 * sc, 70 * sc, 8 * sc, '#B7D7C4') + R(x + 14 * sc, y + 22 * sc, w - 28 * sc, 70 * sc, 8 * sc, 'none', '#0F1A14', 2))
    s.add(T(x + w / 2, y + 66 * sc, lcd, 24 * sc, 800, '#16301F', 'middle'))
    s.add(T(x + 22 * sc, y + 40 * sc, 'TX', 9 * sc, 800, '#16301F'))
    for r in range(3):
        for c in range(3):
            s.add(R(x + 18 * sc + c * 29 * sc, y + 108 * sc + r * 22 * sc, 22 * sc, 14 * sc, 4 * sc, '#3E4454'))
    for i in range(5):
        s.add(R(x + 22 * sc, y + h * .72 + i * 13 * sc, w - 44 * sc, 5 * sc, 2.5 * sc, '#1D212A'))


def cctv_cam(s, x, y, sc=1.0):
    s.add(f'<g filter="url(#sh)" transform="translate({x:.1f} {y:.1f}) scale({sc})">'
          f'{R(-8, -70, 16, 60, 4, "#D5D9E2")}{R(-38, -84, 76, 18, 6, "#EEF0F5")}'
          f'<path d="M-62 -6 L48 -42 Q66 -46 70 -30 L76 -8 Q78 6 62 10 L-50 30 Q-64 32 -66 18Z" fill="#F7F8FB" stroke="#D5D9E2" stroke-width="2"/>'
          f'{C(66, -12, 14, "#1C2130")}{C(66, -12, 7, "#3B4A7A")}{C(63, -15, 2.5, "#9FB4FF")}</g>')


def switch_unit(s, x, y, w):
    h = 54
    s.add(f'<g filter="url(#sh)">{R(x, y, w, h, 8, "#2A2F3B")}</g>')
    pw = (w - 120) / 12
    for r in range(2):
        for c in range(12):
            px = x + 20 + c * pw
            s.add(R(px, y + 10 + r * 20, pw - 5, 14, 2, '#11141B'))
            if (c * 7 + r * 3) % 5 < 3:
                s.add(R(px + 2, y + 10 + r * 20, 4, 3, 1, OK))
    s.add(R(x + w - 86, y + 14, 66, 26, 5, '#3A4050') + C(x + w - 72, y + 27, 4, OK) + C(x + w - 58, y + 27, 4, BLUE))


def sensor_box(s, x, y, sc=1.0, antenna=True):
    w, h = 120 * sc, 150 * sc
    s.add('<g filter="url(#sh)">')
    if antenna:
        s.add(R(x + w * .72, y - 70 * sc, 9 * sc, 78 * sc, 4.5 * sc, '#2A2F3B'))
    s.add(R(x, y, w, h, 18 * sc, '#F7F8FB', '#D5D9E2', 2) + '</g>')
    for i in range(4):
        s.add(R(x + 24 * sc, y + 72 * sc + i * 14 * sc, w - 48 * sc, 5 * sc, 2.5 * sc, '#DCE0E8'))
    s.add(C(x + 30 * sc, y + 32 * sc, 7 * sc, OK) + R(x + 48 * sc, y + 26 * sc, 46 * sc, 12 * sc, 6 * sc, '#E3E6EE'))


# ── Gambar per proyek ──────────────────────────────────────────────────────────
def rm_payakumbuah(s):
    def cctv(s, x, y, w, h):
        s.add(R(x, y, w, h, 0, '#0F1320'))
        s.add(T(x + 16, y + 26, 'CCTV · 9 kamera', 13, 700, '#E6E8F0') + C(x + w - 70, y + 21, 5, BAD) + T(x + w - 60, y + 26, 'REC', 12, 800, '#E6E8F0'))
        names = ['Area makan 1', 'Area makan 2', 'Kasir', 'Dapur', 'Pintu masuk', 'Parkir', 'Area makan 3', 'Gudang', 'Cuci piring']
        gw, gh = (w - 24) / 3, (h - 52) / 3
        for i, n in enumerate(names):
            cx, cy = x + 8 + (i % 3) * gw, y + 42 + (i // 3) * gh
            g = s.uid('g')
            s.defs.append(f'<linearGradient id="{g}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{["#5B6578", "#6A6255", "#55606F"][i % 3]}"/><stop offset="1" stop-color="{["#2E3442", "#3A342C", "#2A313C"][i % 3]}"/></linearGradient>')
            s.add(R(cx, cy, gw - 8, gh - 8, 4, f'url(#{g})'))
            # perabot: meja + kursi (sederhana, perspektif datar)
            for k in range(3):
                tx = cx + 18 + k * (gw - 30) / 3
                ty = cy + gh * .52 + (k % 2) * 10
                s.add(f'<ellipse cx="{tx+18:.1f}" cy="{ty:.1f}" rx="20" ry="7" fill="#8C8676" fill-opacity=".75"/>'
                      f'{R(tx + 4, ty + 6, 4, 16, 1, "#4A463E")}{R(tx + 28, ty + 6, 4, 16, 1, "#4A463E")}')
            s.add(R(cx, cy, gw - 8, 20, 0, '#000', extra=' fill-opacity=".35"') + T(cx + 8, cy + 14, n, 10, 600, '#E6E8F0'))
    monitor(s, 120, 120, 820, 520, cctv)

    def pos(s, x, y, w, h):
        s.add(R(x, y, w, h, 0, '#F7F7FB'))
        s.add(R(x, y, w, 44, 0, '#fff') + T(x + 16, y + 28, 'Kasir', 15, 800) + T(x + w * .64 - 12, y + 28, 'Meja 7 · Makan di tempat', 11, 600, MUTED, 'end'))
        items = [('Rendang', '38.000'), ('Ayam pop', '28.000'), ('Gulai ikan', '32.000'), ('Dendeng', '35.000'),
                 ('Sayur nangka', '8.000'), ('Perkedel', '6.000'), ('Teh talua', '15.000'), ('Es jeruk', '10.000'), ('Nasi putih', '7.000')]
        tw, th = (w * .64 - 40) / 3, 78
        cols = ['#F6E7DA', '#FBEFD5', '#E5F1E9', '#F1E6F6', '#E3EEF9', '#FBE6E6']
        for i, (n, p) in enumerate(items):
            tx, ty = x + 14 + (i % 3) * (tw + 6), y + 56 + (i // 3) * (th + 8)
            s.add(R(tx, ty, tw, th, 10, '#fff', LINE) + R(tx + 8, ty + 8, tw - 16, 30, 7, cols[i % 6]))
            s.add(T(tx + 10, ty + 54, n, 11, 700) + T(tx + 10, ty + 69, p, 10, 600, MUTED))
        ox = x + w * .64
        s.add(R(ox, y + 44, w - w * .64, h - 44, 0, '#fff') + f'<line x1="{ox}" y1="{y+44}" x2="{ox}" y2="{y+h}" stroke="{LINE}"/>')
        s.add(T(ox + 14, y + 70, 'Pesanan', 13, 800))
        for i, (n, q, p) in enumerate([('Rendang', '2x', '76.000'), ('Ayam pop', '1x', '28.000'), ('Nasi putih', '3x', '21.000'), ('Teh talua', '1x', '15.000')]):
            yy = y + 96 + i * 30
            s.add(T(ox + 14, yy, f'{q} {n}', 11, 600, TEXT) + T(x + w - 14, yy, p, 11, 700, INK, 'end'))
        s.add(f'<line x1="{ox+14}" y1="{y+h-104}" x2="{x+w-14}" y2="{y+h-104}" stroke="{LINE}" stroke-dasharray="4 4"/>')
        s.add(T(ox + 14, y + h - 78, 'Total', 12, 600, MUTED) + T(x + w - 14, y + h - 78, 'Rp 140.000', 15, 800, INK, 'end'))
        s.add(R(ox + 12, y + h - 58, w - w * .64 - 24, 42, 10, ACC) + T(ox + (w - w * .64) / 2, y + h - 32, 'Bayar', 14, 800, '#fff', 'middle'))
    # POS: layar sentuh di atas dudukan
    s.add(f'<g filter="url(#sh)"><path d="M930 870 l40 -150 h60 l40 150z" fill="url(#alu)"/>{R(880, 862, 240, 16, 8, "url(#alu)")}</g>')
    tablet(s, 760, 420, 520, 360, pos)
    handheld_radio(s, 1330, 600, .95, 'CH 3', marine=False)
    switch_unit(s, 170, 860, 560)


def fleet_radio_kapal(s):
    def dash(s, x, y, w, h):
        app_top(s, x, y, w, 'Pelacakan armada', 'Hari ini · 09.41')
        lw = 240
        river = f'M{x+lw-40} {y+150} C {x+lw+200} {y+120}, {x+lw+260} {y+330}, {x+lw+420} {y+300} S {x+w-80} {y+420}, {x+w+40} {y+380}'
        roads = [(f'M{x+lw+40} {y+h} C {x+lw+120} {y+380}, {x+lw+200} {y+260}, {x+lw+330} {y+60}', 9),
                 (f'M{x+lw} {y+250} L {x+w} {y+200}', 7), (f'M{x+lw+330} {y+60} L {x+w} {y+120}', 6),
                 (f'M{x+lw+520} {y+h} C {x+lw+500} {y+500}, {x+lw+600} {y+420}, {x+w} {y+470}', 7)]
        patches = [(.45, .75, .12, .12, '#DDE8D2'), (.8, .25, .1, .14, '#DDE8D2'), (.62, .62, .08, .1, '#E6E1D3')]
        map_base(s, x + lw, y + 46, w - lw, h - 46, river, roads, patches)
        boat(s, x + lw + 175, y + 168, BLUE, 'KM-02')
        boat(s, x + lw + 470, y + 318, BLUE, 'KM-05')
        truck(s, x + lw + 118, y + 410, OK, 'DT-07')
        truck(s, x + lw + 300, y + 112, OK)
        truck(s, x + lw + 600, y + 458, WARN, 'DT-12')
        truck(s, x + w - 120, y + 172, OK)
        s.add(R(x, y + 46, lw, h - 46, 0, '#fff') + f'<line x1="{x+lw}" y1="{y+46}" x2="{x+lw}" y2="{y+h}" stroke="{LINE}"/>')
        s.add(T(x + 16, y + 76, 'Unit aktif', 13, 800))
        s.add(chip(x + 16, y + 88, 'Darat', OK) + chip(x + 82, y + 88, 'Perairan', BLUE))
        list_rows(s, x + 16, y + 124, lw - 32, [('DT-07', 'Bergerak', OK), ('DT-12', 'Berhenti', WARN), ('DT-03', 'Bergerak', OK),
                                                ('KM-02', 'Berlayar', BLUE), ('KM-05', 'Berlayar', BLUE), ('DT-09', 'Offline', MUTED), ('KM-08', 'Sandar', MUTED)], 40)
    laptop(s, 170, 140, 1000, dash)
    handheld_radio(s, 1250, 470, 1.18, 'CH 16')


def kios_mandiri(s):
    def admin(s, x, y, w, h):
        app_top(s, x, y, w, 'Layanan kelurahan', 'Petugas loket')
        kpi(s, x + 16, y + 62, (w - 48) / 3, 74, 'Antrean menunggu', '12', ACC)
        kpi(s, x + 24 + (w - 48) / 3, y + 62, (w - 48) / 3, 74, 'Dicetak mandiri', '31', OK)
        kpi(s, x + 32 + 2 * (w - 48) / 3, y + 62, (w - 48) / 3, 74, 'Perlu verifikasi', '5', WARN)
        card(s, x + 16, y + 152, w - 32, h - 168)
        s.add(T(x + 32, y + 178, 'Permohonan terbaru', 13, 800))
        list_rows(s, x + 32, y + 190, w - 64, [('Surat keterangan domisili', 'Dicetak', OK), ('Pengantar KK', 'Verifikasi', WARN),
                                                ('Surat keterangan usaha', 'Dicetak', OK), ('Pengantar KTP', 'Menunggu', ACC),
                                                ('Surat keterangan tidak mampu', 'Verifikasi', WARN)], 40)
    monitor(s, 700, 150, 780, 500, admin)

    # Kios berdiri: badan, layar portrait, printer
    kx, ky, kw = 300, 90, 330
    s.add(f'<g filter="url(#sh)"><path d="M{kx+40} {ky+820} h{kw-80} l30 60 h-{kw+20} z" fill="#C9CDD8"/>'
          f'{R(kx, ky, kw, 830, 34, "#F4F5F9", "#D5D9E2", 2)}{R(kx + 14, ky + 14, kw - 28, 22, 11, "#E5E2F7")}</g>')
    s.add(T(kx + kw / 2, ky + 30, 'Anjungan layanan mandiri', 12, 800, DEEP, 'middle'))

    def menu(s, x, y, w, h):
        s.add(R(x, y, w, h, 0, '#FAF9FE'))
        s.add(T(x + 18, y + 38, 'Selamat datang', 18, 800) + T(x + 18, y + 60, 'Pilih layanan yang Anda perlukan', 11, 600, MUTED))
        tiles = [('Surat keterangan', ACC), ('Pengantar KTP/KK', BLUE), ('Cek status berkas', TEAL), ('Ambil antrean', WARN)]
        tw = (w - 46) / 2
        for i, (n, c) in enumerate(tiles):
            tx, ty = x + 18 + (i % 2) * (tw + 10), y + 82 + (i // 2) * 120
            s.add(R(tx, ty, tw, 108, 14, '#fff', LINE) + R(tx + 12, ty + 12, 36, 36, 10, c, extra=' fill-opacity=".16"') + R(tx + 22, ty + 22, 16, 16, 4, c))
            words = n.split(' ', 1)
            s.add(T(tx + 12, ty + 74, words[0], 12, 800) + T(tx + 12, ty + 92, words[1] if len(words) > 1 else '', 11, 600, TEXT))
        s.add(R(x + 18, y + h - 66, w - 36, 46, 12, ACC) + T(x + w / 2, y + h - 37, 'Mulai', 15, 800, '#fff', 'middle'))
    s.add(R(kx + 26, ky + 52, kw - 52, 480, 14, BEZEL))
    screen(s, kx + 36, ky + 62, kw - 72, 460, 8, menu)
    s.add(R(kx + 60, ky + 580, kw - 120, 26, 8, '#2A2F3B') + R(kx + 72, ky + 589, kw - 144, 8, 4, '#0E1118'))
    s.add(f'<path d="M{kx+84} {ky+595} h{kw-168} l-6 110 h-{kw-180} z" fill="#fff" stroke="#E1E4EC" stroke-width="1.5"/>')
    for i in range(5):
        s.add(bar(kx + 104, ky + 618 + i * 14, (kw - 208) * (.9 - .12 * (i % 3)), 5, '#D3D7E1'))
    s.add(R(kx + 60, ky + 740, kw - 120, 40, 10, '#E5E8EF') + C(kx + kw / 2, ky + 760, 8, '#C3C8D3'))


def iot_gudang(s):
    def dash(s, x, y, w, h):
        app_top(s, x, y, w, 'Monitoring ruang', 'Semua lokasi')
        side_nav(s, x, y + 46, h - 46, ['Ringkasan', 'Ruang server', 'Gudang A', 'Gudang B', 'Notifikasi', 'Pengaturan'], 0, 150)
        cx = x + 166
        cw = (w - 166 - 16 - 24) / 4
        for i, (l, v, u, c) in enumerate([('Suhu ruang server', '24,6', '°C', OK), ('Kelembapan', '52', '%', BLUE), ('Kebocoran air', 'Aman', '', OK), ('Asap', 'Aman', '', OK)]):
            kpi(s, cx + i * (cw + 8), y + 62, cw, 74, l, v, c, u)
        card(s, cx, y + 152, (w - 182) * .62, h - 168)
        s.add(T(cx + 16, y + 178, 'Suhu 24 jam', 13, 800) + chip(cx + 110, y + 164, 'Batas 30°C', BAD, 10))
        line_chart(s, cx + 16, y + 200, (w - 182) * .62 - 32, h - 236, [[.42, .45, .44, .5, .55, .52, .5, .58, .62, .57, .53, .5, .52, .55], [.3, .31, .33, .32, .35, .34, .33, .36, .35, .34, .33, .32, .34, .33]], [ACC, TEAL], band=(0, .18))
        ax = cx + (w - 182) * .62 + 10
        aw = w - 16 - (ax - x)
        card(s, ax, y + 152, aw, h - 168)
        s.add(T(ax + 14, y + 178, 'Sensor', 13, 800))
        list_rows(s, ax + 14, y + 190, aw - 28, [('Server · rak 1', 'Normal', OK), ('Server · rak 2', 'Normal', OK), ('Gudang A', 'Normal', OK),
                                                  ('Gudang B', 'Lembap', WARN), ('Lantai gudang', 'Kering', OK)], 40)
    laptop(s, 120, 150, 980, dash)

    def wa(s, x, y, w, h):
        s.add(R(x, y, w, h, 0, '#ECE5DD'))
        s.add(R(x, y, w, 92, 0, '#1F7A5C'))
        status_bar(s, x, y, w, True)
        s.add(C(x + 34, y + 64, 16, '#fff', ' fill-opacity=".9"') + T(x + 60, y + 62, 'Monitoring gudang', 13, 800, '#fff') + T(x + 60, y + 78, 'notifikasi otomatis', 10, 500, '#D4EDE3'))
        bw = w - 40
        s.add(R(x + 14, y + 112, bw, 132, 12, '#fff'))
        s.add(T(x + 26, y + 136, 'Peringatan suhu', 12, 800, BAD) + T(x + 26, y + 158, 'Ruang server rak 2', 11, 600, INK))
        s.add(T(x + 26, y + 176, 'Suhu 31,2°C melewati batas 30°C', 11, 500, TEXT) + T(x + 26, y + 194, 'Mohon dicek segera.', 11, 500, TEXT))
        s.add(T(x + 14 + bw - 10, y + 232, '09.38', 9, 500, MUTED, 'end'))
        s.add(R(x + 14, y + 258, bw, 96, 12, '#fff') + T(x + 26, y + 282, 'Kembali normal', 12, 800, OK) + T(x + 26, y + 304, 'Ruang server rak 2', 11, 600, INK) + T(x + 26, y + 322, 'Suhu 27,4°C', 11, 500, TEXT) + T(x + 14 + bw - 10, y + 342, '09.52', 9, 500, MUTED, 'end'))
        s.add(R(x + 40, y + 372, bw - 26, 56, 12, '#DCF8C6') + T(x + 52, y + 398, 'Sudah dicek, AC rak 2', 11, 500, INK) + T(x + 52, y + 414, 'dinyalakan ulang.', 11, 500, INK))
        s.add(R(x + 10, y + h - 54, w - 20, 40, 20, '#fff'))
    phone(s, 1150, 300, 270, 560, wa)
    sensor_box(s, 1445, 700, .85, antenna=False)


def iot_sawit(s):
    def mapdash(s, x, y, w, h):
        app_top(s, x, y, w, 'Sensor lahan', 'Afdeling 2')
        s.add(R(x, y + 46, w, h - 46, 0, '#E6EEDC'))
        cols, rows = 6, 4
        gw, gh = (w - 40) / cols, (h - 86) / rows
        shades = ['#CFE3BE', '#C3DCB0', '#D8E8C9', '#BFD8AA']
        for r in range(rows):
            for c in range(cols):
                bx, by = x + 20 + c * gw, y + 66 + r * gh
                s.add(R(bx + 3, by + 3, gw - 6, gh - 6, 6, shades[(r * 3 + c) % 4]))
                for k in range(6):
                    s.add(C(bx + 18 + (k % 3) * (gw - 36) / 2, by + 20 + (k // 3) * (gh - 40), 5, '#9CC285'))
                s.add(T(bx + 10, by + gh - 10, f'{"ABCD"[r]}{c+1}', 10, 700, '#4E6B3A'))
        for c, r, col in [(1, 0, OK), (4, 1, OK), (2, 2, WARN), (0, 3, OK), (5, 3, OK), (3, 1, OK)]:
            pin(s, x + 20 + c * gw + gw / 2, y + 66 + r * gh + gh / 2, col, 8)
        s.add(R(x + w - 200, y + 62, 184, 70, 10, '#fff', LINE) + T(x + w - 186, y + 84, 'Gateway LoRa', 11, 800) + C(x + w - 180, y + 110, 5, OK) + T(x + w - 168, y + 114, '6 sensor terhubung', 10, 600, TEXT))
    tablet(s, 110, 160, 860, 600, mapdash)

    def app(s, x, y, w, h):
        s.add(R(x, y, w, h, 0, '#F7F8FB'))
        status_bar(s, x, y, w)
        s.add(T(x + 18, y + 72, 'Blok C3', 20, 800) + T(x + 18, y + 94, 'Sensor tanah · LoRa', 11, 600, MUTED))
        for i, (l, v, c) in enumerate([('Kelembapan tanah', '38%', WARN), ('Suhu udara', '29°C', OK), ('Kelembapan udara', '81%', OK)]):
            yy = y + 114 + i * 82
            s.add(R(x + 14, yy, w - 28, 72, 12, '#fff', LINE) + T(x + 28, yy + 26, l, 11, 600, MUTED) + T(x + 28, yy + 56, v, 22, 800))
            s.add(R(x + w - 90, yy + 40, 60, 8, 4, '#EEF0F5') + R(x + w - 90, yy + 40, [38, 46, 52][i], 8, 4, c))
        yy = y + 370
        s.add(T(x + 18, yy, 'Catatan lapangan', 13, 800))
        s.add(R(x + 14, yy + 12, w - 28, 92, 12, '#fff', LINE))
        for i in range(3):
            s.add(bar(x + 28, yy + 34 + i * 18, (w - 70) * (.92 - .2 * i), 7))
        s.add(R(x + 14, y + h - 62, w - 28, 44, 12, ACC) + T(x + w / 2, y + h - 34, 'Tambah catatan', 13, 800, '#fff', 'middle'))
    phone(s, 900, 330, 260, 540, app)
    # node sensor LoRa di tiang dengan panel surya
    px = 1330
    s.add(f'<g filter="url(#sh)">{R(px, 330, 14, 560, 4, "#8E95A3")}'
          f'<path d="M{px-70} 300 l150 -28 l10 56 l-150 28z" fill="#24324F" stroke="#C3C8D3" stroke-width="3"/></g>')
    for i in range(1, 4):
        s.add(f'<line x1="{px-70+i*37.5:.1f}" y1="{300-i*7:.1f}" x2="{px-60+i*37.5:.1f}" y2="{356-i*7:.1f}" stroke="#4A5C86" stroke-width="2"/>')
    sensor_box(s, px - 46, 430, .9)
    s.add(f'<ellipse cx="{px+7}" cy="892" rx="90" ry="14" fill="#5C4A36" fill-opacity=".25"/>')


def rute_armada(s):
    def dash(s, x, y, w, h):
        app_top(s, x, y, w, 'Monitoring rute', 'Distribusi · hari ini')
        rw = 270
        mx, my, mw, mh = x, y + 46, w - rw, h - 46
        roads = [(f'M{mx} {my+120} L {mx+mw} {my+90}', 8), (f'M{mx+140} {my} L {mx+190} {my+mh}', 7), (f'M{mx} {my+330} C {mx+200} {my+300}, {mx+400} {my+380}, {mx+mw} {my+340}', 8),
                 (f'M{mx+420} {my} L {mx+460} {my+mh}', 6), (f'M{mx+560} {my} C {mx+600} {my+200}, {mx+520} {my+300}, {mx+620} {my+mh}', 6)]
        map_base(s, mx, my, mw, mh, None, roads, [(.75, .2, .14, .12, '#DDE8D2'), (.2, .75, .12, .1, '#E6E1D3'), (.55, .58, .08, .07, '#DDE8D2')])
        s.add(R(mx + mw * .82, my, mw * .18, mh * .3, 0, '#C9DFF2'))  # teluk
        plan = f'M{mx+80} {my+mh-60} L {mx+185} {my+330} L {mx+440} {my+352} L {mx+455} {my+110} L {mx+mw-120} {my+96}'
        act = f'M{mx+80} {my+mh-60} L {mx+185} {my+330} L {mx+300} {my+322} L {mx+300} {my+200} L {mx+448} {my+190} L {mx+455} {my+110} L {mx+560} {my+104}'
        s.add(f'<path d="{plan}" fill="none" stroke="{ACC}" stroke-width="5" stroke-dasharray="12 9" stroke-linecap="round" stroke-linejoin="round" stroke-opacity=".7"/>')
        s.add(f'<path d="{act}" fill="none" stroke="{TEAL}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
        pin(s, mx + 80, my + mh - 60, INK, 8)
        pin(s, mx + mw - 120, my + 96, ACC, 8)
        truck(s, mx + 560, my + 104, OK, 'BPN-04')
        truck(s, mx + 240, my + 470, OK)
        truck(s, mx + 620, my + 300, WARN, 'BPN-09')
        s.add(R(mx + 16, my + 16, 250, 62, 10, '#fff', LINE))
        s.add(f'<line x1="{mx+30}" y1="{my+38}" x2="{mx+62}" y2="{my+38}" stroke="{ACC}" stroke-width="4" stroke-dasharray="8 6"/>' + T(mx + 72, my + 42, 'Rute rencana', 11, 600, TEXT))
        s.add(f'<line x1="{mx+30}" y1="{my+60}" x2="{mx+62}" y2="{my+60}" stroke="{TEAL}" stroke-width="5"/>' + T(mx + 72, my + 64, 'Rute aktual', 11, 600, TEXT))
        px = x + w - rw
        s.add(R(px, my, rw, mh, 0, '#fff') + f'<line x1="{px}" y1="{my}" x2="{px}" y2="{y+h}" stroke="{LINE}"/>')
        s.add(T(px + 16, my + 30, 'Armada', 13, 800))
        kpi(s, px + 16, my + 44, (rw - 40) / 2, 66, 'Sesuai rute', '14', OK)
        kpi(s, px + 24 + (rw - 40) / 2, my + 44, (rw - 40) / 2, 66, 'Menyimpang', '2', WARN)
        list_rows(s, px + 16, my + 126, rw - 32, [('BPN-04', 'Sesuai', OK), ('BPN-09', 'Menyimpang', WARN), ('BPN-02', 'Sesuai', OK), ('BPN-11', 'Sesuai', OK),
                                                  ('BPN-07', 'Berhenti', MUTED), ('BPN-15', 'Sesuai', OK)], 40)
    laptop(s, 150, 130, 1060, dash)

    def ph(s, x, y, w, h):
        s.add(R(x, y, w, h, 0, '#F7F8FB'))
        status_bar(s, x, y, w)
        s.add(T(x + 18, y + 72, 'BPN-09', 20, 800) + chip(x + 18, y + 84, 'Menyimpang dari rute', WARN, 10))
        s.add(R(x + 14, y + 124, w - 28, 170, 12, '#EEF0E6'))
        s.add(f'<path d="M{x+30} {y+270} L{x+90} {y+200} L{x+170} {y+210} L{x+w-40} {y+150}" fill="none" stroke="{ACC}" stroke-width="4" stroke-dasharray="9 7"/>'
              f'<path d="M{x+30} {y+270} L{x+90} {y+200} L{x+120} {y+250} L{x+170} {y+246}" fill="none" stroke="{TEAL}" stroke-width="5"/>')
        truck(s, x + 170, y + 246, WARN)
        for i, (a, b) in enumerate([('Kecepatan', '38 km/j'), ('Berhenti terakhir', '08.55'), ('Tujuan berikut', 'Gudang 3')]):
            yy = y + 316 + i * 48
            s.add(R(x + 14, yy, w - 28, 40, 10, '#fff', LINE) + T(x + 26, yy + 25, a, 11, 600, MUTED) + T(x + w - 26, yy + 25, b, 12, 800, INK, 'end'))
    phone(s, 1250, 380, 250, 520, ph)


def transkripsi(s):
    def app(s, x, y, w, h):
        app_top(s, x, y, w, 'Notulen rapat', 'Server internal')
        tx, tw = x + 20, w * .6 - 30
        s.add(T(tx, y + 80, 'Rapat koordinasi mingguan', 16, 800) + T(tx, y + 100, 'Rekaman 46 menit · bahasa Indonesia', 11, 600, MUTED))
        card(s, tx, y + 114, tw, 58)
        s.add(C(tx + 30, y + 143, 15, ACC) + '<path d="M%.1f %.1f l10 6 l-10 6z" fill="#fff"/>' % (tx + 26, y + 137))
        import math
        for i in range(70):
            hh = 6 + 30 * abs(math.sin(i * .55) * math.cos(i * .21))
            bx = tx + 58 + i * (tw - 76) / 70
            s.add(R(bx, y + 143 - hh / 2, 3.2, hh, 1.6, ACC if i < 26 else '#D3CBF5'))
        speakers = [('Pembicara 1', '00.12', ACC, .95), ('Pembicara 2', '01.40', TEAL, .8), ('Pembicara 1', '03.05', ACC, .88), ('Pembicara 3', '04.22', WARN, .7)]
        yy = y + 196
        for n, t, c, f in speakers:
            s.add(C(tx + 12, yy + 10, 12, c, ' fill-opacity=".18"') + T(tx + 12, yy + 14, n[-1], 11, 800, c, 'middle'))
            s.add(T(tx + 32, yy + 14, n, 12, 800) + T(tx + 120, yy + 14, t, 11, 600, MUTED))
            s.add(bar(tx + 32, yy + 26, (tw - 40) * f) + bar(tx + 32, yy + 40, (tw - 40) * (f - .25)))
            yy += 68
        rx, rw = x + w * .6, w * .4 - 16
        s.add(R(rx, y + 62, rw, h - 78, 12, TINT))
        s.add(T(rx + 18, y + 90, 'Ringkasan otomatis', 13, 800, DEEP))
        for i in range(4):
            s.add(C(rx + 24, y + 116 + i * 30, 3.5, ACC) + bar(rx + 36, y + 112 + i * 30, (rw - 60) * (.9 - .12 * (i % 3)), 7, '#D9D1F7'))
        s.add(T(rx + 18, y + 254, 'Keputusan', 13, 800, DEEP))
        for i in range(3):
            s.add(R(rx + 18, y + 268 + i * 40, rw - 36, 32, 8, '#fff') + R(rx + 28, y + 278 + i * 40, 12, 12, 3, 'none', OK, 2)
                  + bar(rx + 50, y + 281 + i * 40, (rw - 90) * (.85 - .15 * i), 6))
        s.add(R(rx + 18, y + h - 70, rw - 36, 38, 10, '#fff', LINE) + T(rx + 36, y + h - 46, 'Cari isi rapat…', 11, 600, MUTED))
    laptop(s, 230, 130, 1060, app)
    # mikrofon konferensi (puck)
    cx, cy = 1360, 820
    s.add(f'<g filter="url(#sh)"><ellipse cx="{cx}" cy="{cy}" rx="120" ry="40" fill="#2A2F3B"/><ellipse cx="{cx}" cy="{cy-12}" rx="120" ry="40" fill="#3A4050"/></g>')
    s.add(f'<ellipse cx="{cx}" cy="{cy-14}" rx="96" ry="30" fill="#2A2F3B"/>')
    for i in range(-3, 4):
        for j in range(-1, 2):
            s.add(C(cx + i * 22, cy - 14 + j * 10, 2.2, '#5A6070'))
    s.add(f'<ellipse cx="{cx}" cy="{cy-14}" rx="104" ry="34" fill="none" stroke="{ACC}" stroke-width="3" stroke-opacity=".9"/>')


def antrian(s):
    def display(s, x, y, w, h):
        s.add(R(x, y, w, h, 0, '#1E1A47'))
        s.add(R(x, y, w, 60, 0, '#2A2560') + T(x + 24, y + 38, 'Antrean poliklinik', 18, 800, '#fff') + T(x + w - 24, y + 38, '09.41', 18, 700, '#D6C8FF', 'end'))
        pw = w * .46
        s.add(R(x + 24, y + 84, pw, h - 108, 18, '#fff'))
        s.add(T(x + 24 + pw / 2, y + 130, 'Nomor dipanggil', 16, 700, MUTED, 'middle'))
        s.add(T(x + 24 + pw / 2, y + 250, 'A-017', 92, 800, DEEP, 'middle'))
        s.add(R(x + 24 + pw / 2 - 110, y + 280, 220, 44, 22, TINT) + T(x + 24 + pw / 2, y + 309, 'Poli umum · Ruang 2', 15, 800, DEEP, 'middle'))
        lx = x + 48 + pw
        lw = w - (lx - x) - 24
        for i, (p, n, c) in enumerate([('Poli umum', 'A-017', ACC), ('Poli gigi', 'B-006', TEAL), ('Poli anak', 'C-011', WARN), ('Poli kandungan', 'D-004', BLUE), ('Laboratorium', 'L-009', OK)]):
            yy = y + 84 + i * ((h - 108) / 5)
            s.add(R(lx, yy, lw, (h - 108) / 5 - 10, 12, '#2C2768') + R(lx, yy, 6, (h - 108) / 5 - 10, 3, c))
            s.add(T(lx + 22, yy + 36, p, 15, 700, '#E7E3FF') + T(lx + lw - 20, yy + 38, n, 22, 800, '#fff', 'end'))
    monitor(s, 120, 110, 900, 540, display, stand=False)
    s.add(R(540, 90, 60, 22, 4, '#C3C8D3'))

    def staff(s, x, y, w, h):
        app_top(s, x, y, w, 'Meja pendaftaran', 'Poli umum')
        s.add(R(x + 16, y + 62, w - 32, 84, 12, TINT) + T(x + 32, y + 90, 'Sedang dilayani', 11, 600, DEEP) + T(x + 32, y + 128, 'A-017', 30, 800, DEEP))
        s.add(R(x + w - 160, y + 86, 128, 40, 10, ACC) + T(x + w - 96, y + 111, 'Panggil berikut', 12, 800, '#fff', 'middle'))
        s.add(T(x + 16, y + 176, 'Daftar tunggu', 13, 800))
        list_rows(s, x + 16, y + 188, w - 32, [('A-018 · Pasien baru', 'Menunggu', ACC), ('A-019 · Kontrol', 'Menunggu', ACC), ('A-020 · Pasien baru', 'Daftar', TEAL),
                                                ('A-021 · Rujukan', 'Daftar', TEAL), ('A-016', 'Selesai', OK)], 40)
    tablet(s, 880, 420, 560, 400, staff)
    # tiket antrean tercetak
    tx, ty = 330, 720
    s.add(f'<g filter="url(#sh)" transform="rotate(-6 {tx+90} {ty+110})">{R(tx, ty, 180, 220, 8, "#fff", "#E1E4EC", 1.5)}'
          f'{T(tx + 90, ty + 40, "Nomor antrean", 13, 700, MUTED, "middle")}{T(tx + 90, ty + 104, "A-021", 46, 800, INK, "middle")}'
          f'{T(tx + 90, ty + 134, "Poli umum", 13, 700, DEEP, "middle")}{bar(tx + 30, ty + 160, 120, 6)}{bar(tx + 46, ty + 176, 88, 6)}'
          f'<path d="M{tx} {ty+206} l15 14 15-14 15 14 15-14 15 14 15-14 15 14 15-14 15 14 15-14 15 14 15-14 v20 h-180z" fill="#F4F2FA"/></g>')


def lentera(s):
    def dash(s, x, y, w, h):
        app_top(s, x, y, w, 'Penilaian kesehatan keuangan', 'Periode triwulan')
        side_nav(s, x, y + 46, h - 46, ['Ringkasan', 'Indikator', 'Data keuangan', 'Laporan', 'Pengguna'], 0, 150)
        cx = x + 166
        cw = (w - 166 - 16 - 24) / 4
        for i, (l, v, c) in enumerate([('Permodalan', '18,2%', OK), ('Kualitas aset', '2,9%', OK), ('Rentabilitas', '1,6%', WARN), ('Likuiditas', '84%', OK)]):
            kpi(s, cx + i * (cw + 8), y + 62, cw, 74, l, v, c)
        gw = (w - 182) * .38
        card(s, cx, y + 152, gw, h - 168)
        s.add(T(cx + 16, y + 178, 'Skor komposit', 13, 800))
        gx, gy, gr = cx + gw / 2, y + 330, 92
        s.add(f'<path d="M{gx-gr} {gy} A{gr} {gr} 0 0 1 {gx+gr} {gy}" fill="none" stroke="#EEF0F5" stroke-width="20" stroke-linecap="round"/>')
        s.add(f'<path d="M{gx-gr} {gy} A{gr} {gr} 0 0 1 {gx+gr*.62:.1f} {gy-gr*.78:.1f}" fill="none" stroke="{ACC}" stroke-width="20" stroke-linecap="round"/>')
        s.add(T(gx, gy - 14, 'Sehat', 24, 800, INK, 'middle') + T(gx, gy + 12, 'Peringkat 2', 12, 600, MUTED, 'middle'))
        bx = cx + gw + 10
        bw = w - 16 - (bx - x)
        card(s, bx, y + 152, bw, h - 168)
        s.add(T(bx + 16, y + 178, 'Tren indikator', 13, 800) + chip(bx + bw - 116, y + 164, 'Dipantau', OK, 10))
        line_chart(s, bx + 16, y + 200, bw - 32, (h - 236) * .55, [[.5, .52, .55, .53, .58, .6, .62, .61], [.35, .33, .36, .38, .37, .4, .42, .45]], [ACC, TEAL])
        bars(s, bx + 16, y + 216 + (h - 236) * .55, bw - 32, (h - 236) * .4 - 10, [.5, .62, .58, .7, .66, .74, .8, .86])
    laptop(s, 110, 140, 1040, dash)

    def ph(s, x, y, w, h):
        s.add(R(x, y, w, h, 0, '#F7F8FB'))
        status_bar(s, x, y, w)
        s.add(T(x + 18, y + 72, 'Kesehatan keuangan', 15, 800) + T(x + 18, y + 92, 'Ringkasan triwulan', 11, 600, MUTED))
        s.add(R(x + 14, y + 110, w - 28, 120, 14, ACC) + T(x + 30, y + 140, 'Status', 11, 600, '#E4DBFF') + T(x + 30, y + 178, 'Sehat', 28, 800, '#fff') + T(x + 30, y + 206, 'Peringkat 2 dari 5', 11, 600, '#E4DBFF'))
        for i, (l, v, c) in enumerate([('Permodalan', 'Baik', OK), ('Kualitas aset', 'Baik', OK), ('Rentabilitas', 'Cukup', WARN), ('Likuiditas', 'Baik', OK)]):
            yy = y + 246 + i * 52
            s.add(R(x + 14, yy, w - 28, 44, 10, '#fff', LINE) + T(x + 28, yy + 27, l, 12, 700) + T(x + w - 28, yy + 27, v, 11, 800, c, 'end'))
        s.add(R(x + 14, y + h - 62, w - 28, 44, 12, '#fff', '#E4DEFA') + T(x + w / 2, y + h - 34, 'Unduh laporan', 13, 800, DEEP, 'middle'))
    phone(s, 1200, 330, 260, 540, ph)


MOCKUPS = {
    'rm-payakumbuah': rm_payakumbuah,
    'fleet-radio-kapal': fleet_radio_kapal,
    'kios-mandiri-kelurahan': kios_mandiri,
    'iot-monitoring-gudang': iot_gudang,
    'iot-monitoring-lahan-sawit': iot_sawit,
    'optimasi-rute-armada': rute_armada,
    'transkripsi-rapat': transkripsi,
    'antrian-poliklinik': antrian,
    'lentera-koperasi': lentera,
}


def render(slug, bg):
    s = S(slug)
    MOCKUPS[slug](s)
    return s.svg(bg)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rsvg = shutil.which('rsvg-convert')
    try:
        from PIL import Image
    except ImportError:
        Image = None
    for slug in MOCKUPS:
        (OUT / f'{slug}.svg').write_text(render(slug, False), encoding='utf-8')
        if rsvg and Image:
            tmp_svg = OUT / f'.{slug}.og.svg'
            tmp_png = OUT / f'.{slug}.png'
            tmp_svg.write_text(render(slug, True), encoding='utf-8')
            subprocess.run([rsvg, '-w', str(W), '-h', str(H), '-o', str(tmp_png), str(tmp_svg)], check=True)
            Image.open(tmp_png).convert('RGB').save(OUT / f'{slug}.webp', 'WEBP', quality=82, method=6)
            tmp_svg.unlink(); tmp_png.unlink()
        elif not (OUT / f'{slug}.webp').exists():
            print('peringatan: rsvg-convert/Pillow tidak ada, og:image webp untuk', slug, 'tidak dibuat', file=sys.stderr)
    print('mockup portofolio:', len(MOCKUPS))


if __name__ == '__main__':
    main()
