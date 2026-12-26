# Averroes · Belajar Claude

Perpustakaan video belajar Claude: 3 musim × 13 video (Claude 101, AI Fluency, Claude Code 101) + Musim 4 Kelas AI Agent (6 video).

- Buka `index.html` langsung di Chrome/Edge (klik dua kali), atau unggah seluruh folder ke hosting statis mana pun.
- Tampilan: [daisyUI](https://github.com/saadeghi/daisyui) (MIT) di atas Tailwind. Pemutar: [Vidstack Player](https://github.com/vidstack/player) (MIT). Keduanya dimuat dari CDN, jadi perlu internet.
- Progres "sudah ditonton" disimpan di browser masing-masing penonton (localStorage).

## Menambah video / musim
1. `bash encode.sh` — kompres render dari `G:\kodok-kelas-claude*` ke `videos/sN/eNN.mp4` (540x960) + poster.
2. `python gen_data.py` — tulis ulang `data.js` (judul dari CAPTION.md, deskripsi = kalimat pembuka episode).
   Untuk musim baru, tambahkan satu baris di `SRC` dalam `gen_data.py` dan satu baris `enc` di `encode.sh`.
