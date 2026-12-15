"""Alihan 301 untuk halaman perangkat per kota yang tidak punya halaman: jasa pasang CCTV (selain Samarinda dan kota di
build_kaltim_hw.CCTV), IT support bulanan, smart lock, serta jual CCTV dan CCTV tenaga surya (halamannya baru ada untuk Samarinda).
Sejak 15 Des 2026 (keputusan pemilik) tim pemasangan CCTV, rak server, dan jaringan melayani seluruh Kalimantan Timur, dan sejak
16 Des 2026 (keputusan pemilik) smart lock, smart home, dan IT support bulanan juga. Alihan ini menandai halaman kota yang belum
dibuat, bukan batas wilayah layanan: URL kota lama tetap dialihkan ke halaman layanan atau katalog (FAMILIES), yang mencakup seluruh Kaltim.
Menulis blok bertanda di _redirects (Cloudflare Pages) secara eksplisit per URL, karena aturan wildcard akan ikut menangkap
halaman Samarinda. Juga menghapus file HTML kota lain yang tersisa. Aman dijalankan berulang (dipanggil build_all.sh)."""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_area import CITIES, is_nasional
from build_kaltim_hw import CCTV as CCTV_PERUSAHAAN   # halaman CCTV perusahaan per kota yang dipulihkan (bukan dialihkan)

root = pathlib.Path(__file__).resolve().parent.parent
FAMILIES = [('jasa-pasang-cctv-', '/services/cctv', False), ('it-support-', '/services/it-support', False),
            ('jual-cctv-', '/pengadaan', True), ('cctv-tenaga-surya-', '/services/cctv', True), ('jual-smartlock-', '/services/smart-lock', True)]
lines, removed = [], 0
for prefix, target, nasional_too in FAMILIES:
    for k in CITIES:
        if k == 'samarinda' or (is_nasional(k) and not nasional_too):
            continue
        if prefix == 'jasa-pasang-cctv-' and k in CCTV_PERUSAHAAN:
            continue
        lines.append(f'/{prefix}{k}    {target}    301')
        f = root / f'{prefix}{k}.html'
        if f.exists():
            f.unlink(); removed += 1
block = '# perangkat-kota:start (scripts/hw_redirects.py)\n' + '\n'.join(lines) + '\n# perangkat-kota:end\n'
p = root / '_redirects'
s = p.read_text(encoding='utf-8')
s = re.sub(r'# perangkat-kota:start.*?# perangkat-kota:end\n', '', s, flags=re.S)
# ditaruh paling atas: aturan statis sebelum aturan wildcard
p.write_text(block + s.lstrip('\n'), encoding='utf-8')
print(f'alihan perangkat kota: {len(lines)} URL, {removed} file dihapus')
