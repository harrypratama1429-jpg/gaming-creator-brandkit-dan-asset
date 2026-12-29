# gaming-creator-brandkit-dan-asset

Pipeline video TikTok untuk **KIKO SATORU** (@kikosatoru35), kreator Mobile Legends (MLBB).
Brand kit V1.0 "Anime Cyber Gaming". Isinya konten gameplay, berita MLBB, dan affiliate TikTok Shop (keranjang kuning).

## Isi repo

| Folder | Isi |
|---|---|
| `lib/render.py` | Library brand kit: warna (NAVY/CYAN/BLUE/WHITE), font, `headline`, `sub`, `kicker`, `product`, `glitch`, watermark + pill "IKLAN · AFFILIATE" |
| `lib/render3.py` | Background animasi `bg(t)` dan `place()` buat naruh band gameplay rekaman LIVE |
| `lib/audio.py` | Template SFX/musik (whoosh, impact, pop) |
| `fonts/` | Bebas Neue, Rajdhani, Poppins (semuanya SIL Open Font License) |
| `projects/batch/` | **Mesin batch**: `concepts.py` (konsep video per segmen) → `gen.py` (render) → `run.sh` (render + SFX + lagu + loudnorm + mux) |
| `projects/kiko16/render16.py` | **Template hook baru** (Des 2026): buka pakai muka/webcam full, gameplay di-zoom, chip produk baru muncul di detik 3,5 |
| `projects/kikoN/`, `projects/mpl/` | Script per video (affiliate sarung jempol, ACOME T8, campaign MPL S18, berita) |

## Cara kerja

- Frame 1080×1920 @30fps dirender pakai PIL + numpy, terus di-pipe ke `ffmpeg` (libx264, crf 18, yuv420p).
- Audio dirakit dari lagu "Ku Kan Terus Maju" + SFX + suara game, lalu `loudnorm=I=-14:TP=-1.0:LRA=11`.
- Jalankan script pakai `python3 -I <script> preview <detik...>` (contact sheet) atau `full` (render).
- Path di script masih path session lama (`/tmp/claude-0/.../scratchpad/`). Sesuaikan variabel `S` di tiap script kalau mau jalan di tempat lain.

## Aset yang TIDAK masuk repo

Media tidak di-commit (lihat `.gitignore`): rekaman LIVE, lagu, foto produk, aset campaign, dan video final.
Script di sini butuh aset itu ditaruh ulang di path yang sama biar bisa dirender.

## Aturan konten (pelajaran sejauh ini)

- **2 detik pertama harus tontonan, bukan iklan.** Mulai dari gameplay/webcam, teks 2–4 kata, produk baru masuk belakangan.
- Durasi 15–20 detik, CTA komen yang gampang dijawab, CTA keranjang kuning dengan foto produk di akhir.
- Jangan klaim performa produk. Spek dari seller ditandai `*spesifikasi dari halaman produk seller`.
- Klip AI dikasih label "VISUAL AI · ILUSTRASI" + toggle "Konten buatan AI". Affiliate pakai toggle "Konten komersial".
- Upload maksimal 3–5 video per hari dengan jeda 1–2 jam. Jangan upload beberapa video di menit yang sama.
