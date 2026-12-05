# Aset 3D — sumber & lisensi

Semua aset di folder ini diunduh dari **Poly Haven** (https://polyhaven.com) dan berlisensi
**CC0 1.0 Universal (public domain)** — boleh dipakai komersial tanpa atribusi
(lisensi: https://polyhaven.com/license). Diunduh 2026-12-05, disimpan lokal (tanpa hotlink). Semua tekstur `tex/` dikonversi ke WebP (sharp-cli, q80–88).

| File | Aset asli | Halaman | Pengolahan |
|---|---|---|---|
| `hdri/kiara_1_dawn_1k.hdr` | Kiara 1 Dawn (HDRI) | https://polyhaven.com/a/kiara_1_dawn | 1k, apa adanya |
| `tex/leafy_grass_{diff,nor}.webp` | Leafy Grass | https://polyhaven.com/a/leafy_grass | 1k, JPEG q66–70 |
| `tex/concrete_floor_01_{diff,nor,arm}.webp` | Concrete Floor 01 | https://polyhaven.com/a/concrete_floor_01 | 1k, JPEG q66–78 |
| `tex/marble_01_{diff,nor}.webp` | Marble 01 | https://polyhaven.com/a/marble_01 | 1k, JPEG q78 |
| `tex/jacaranda_leaves_{diff,alpha}.webp` | Jacaranda Tree (tekstur daun) | https://polyhaven.com/a/jacaranda_tree | 1k PNG → JPEG; hanya tekstur, model aslinya tidak dipakai (300k+ poligon) |
| `tex/jacaranda_bark_{diff,nor}.webp` | Jacaranda Tree (tekstur cabang) | https://polyhaven.com/a/jacaranda_tree | 512px JPEG |
| `tex/room_comfy_cafe.webp` | Comfy Cafe (HDRI, versi tonemapped JPG) | https://polyhaven.com/a/comfy_cafe | 2048x1024 JPEG q82; interior ruangan (interior mapping) |
| `tex/room_wooden_lounge.webp` | Wooden Lounge (HDRI, tonemapped JPG) | https://polyhaven.com/a/wooden_lounge | 2048x1024 JPEG q82; interior ruangan |
| `tex/room_lythwood_lounge.webp` | Lythwood Lounge (HDRI, tonemapped JPG) | https://polyhaven.com/a/lythwood_lounge | 2048x1024 JPEG q80; interior ruangan (dipilih karena tanpa tulisan/logo pihak lain) |
| `models/rock_07.glb` | Rock 07 | https://polyhaven.com/a/rock_07 | gltf-transform: simplify ~8%, tekstur WebP 512, meshopt |
| `models/shrub_02.glb` | Shrub 02 | https://polyhaven.com/a/shrub_02 | simplify ~12%, WebP 512, meshopt |
| `models/shrub_04.glb` | Shrub 04 | https://polyhaven.com/a/shrub_04 | simplify ~6%, WebP 512, meshopt |
| `models/potted_plant_02.glb` | Potted Plant 02 | https://polyhaven.com/a/potted_plant_02 | simplify ~1.2%, WebP 512, meshopt |

Dibuat sendiri (prosedural di `assets/js/gedung-padang.js`, tanpa file): bunga jacaranda ungu, langit senja & awan, siluet pegunungan, logo Altora 3D (dari `assets/img/altora-logo-icon-v2.svg`).

Alat: `@gltf-transform/cli` v4 (MIT) — `optimize --compress meshopt --texture-compress webp --texture-size 512 --simplify-ratio …`.
