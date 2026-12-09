"""Potongan alfa (latar transparan) untuk mockup perangkat portofolio yang latarnya terpanggang (gradien biru muda + garis sirkuit).
Asli di assets/img/portofolio/ tidak diubah; hasil -> assets/img/portofolio/cutout/<slug>.webp (dipakai hero halaman detail).
Cara: flood-fill dari tepi gambar melewati piksel terang ber-saturasi rendah (latar), bezel perangkat yang gelap menahan isian,
lalu tepi topeng di-feather 1px. Sisi tempat perangkat terpotong bingkai gambar dipudarkan supaya tidak tampak terpotong lurus.
Jalankan manual dengan /usr/bin/python3 (butuh Pillow): python3 scripts/build_portofolio_cutouts.py"""
import pathlib
from collections import deque
from PIL import Image, ImageFilter, ImageChops

root = pathlib.Path(__file__).resolve().parent.parent
SRC = root / 'assets/img/portofolio'
OUT = SRC / 'cutout'
# slug -> sisi yang dipudarkan (perangkat menyentuh tepi gambar), panjang pudar dalam proporsi tinggi/lebar
# protect = persegi (x0, y0, x1, y1) pada gambar asli yang tidak boleh dimasuki isian: layar terang yang menyentuh
# tepi gambar atau tertutup perangkat lain sehingga bezelnya tidak menutup rapat.
JOBS = {
    'fleet-management-tambang': dict(fades={}, protect=[]),
    'smartlock-farmasi-unmul': dict(fades={'top': .05}, protect=[(70, 285, 222, 940)]),
    'hris-mobile-payroll': dict(fades={'bottom': .14}, protect=[(40, 250, 392, 691)]),
}


def is_bg(px):
    r, g, b = px
    return min(r, g, b) >= 214 and max(r, g, b) - min(r, g, b) <= 26


def cut(slug, fades, protect):
    im = Image.open(SRC / f'{slug}.webp').convert('RGB')
    w, h = im.size
    pix = im.load()
    seen = bytearray(w * h)
    q = deque()
    for x in range(w):
        q.append((x, 0)); q.append((x, h - 1))
    for y in range(h):
        q.append((0, y)); q.append((w - 1, y))
    mask = Image.new('L', (w, h), 255)
    mp = mask.load()
    while q:
        x, y = q.popleft()
        i = y * w + x
        if seen[i]:
            continue
        seen[i] = 1
        if not is_bg(pix[x, y]) or any(a <= x < c and b <= y < d for a, b, c, d in protect):
            continue
        mp[x, y] = 0
        if x > 0: q.append((x - 1, y))
        if x < w - 1: q.append((x + 1, y))
        if y > 0: q.append((x, y - 1))
        if y < h - 1: q.append((x, y + 1))
    # buang bintik latar terisolasi (garis sirkuit yang lolos): opening kecil
    mask = mask.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))
    # feather 1px
    mask = mask.filter(ImageFilter.GaussianBlur(0.8))
    for side, frac in fades.items():
        n = int((h if side in ('top', 'bottom') else w) * frac)
        grad = Image.new('L', (w, h), 255)
        gp = grad.load()
        for k in range(n):
            v = int(255 * (k / n) ** 1.4)
            if side == 'bottom':
                for x in range(w): gp[x, h - 1 - k] = v
            elif side == 'top':
                for x in range(w): gp[x, k] = v
        mask = ImageChops.multiply(mask, grad)
    out = im.convert('RGBA')
    out.putalpha(mask)
    bbox = mask.point(lambda v: 255 if v > 8 else 0).getbbox()
    out = out.crop(bbox)
    OUT.mkdir(exist_ok=True)
    out.save(OUT / f'{slug}.webp', 'WEBP', quality=88, method=6)
    print(slug, out.size)


if __name__ == '__main__':
    for s, f in JOBS.items():
        cut(s, **f)
