# Tahap 2 — Architect

## Keputusan
- **Bahasa: Python 3.13 (stdlib saja)** — salah satu dari dua runtime harness
  (node22 / python3.13). Python dipilih karena program ini hanya mencetak satu
  string konstan: tanpa dependensi, tanpa build step, tanpa risiko instalasi.
- **Entrypoint: `main.py` di root repo** — sesuai aturan bounty ("a program in a
  new repository (main.py or main.ts) writes one text to /output/entry.txt").
- **Perilaku program:**
  1. Mencetak baris final ke stdout (satu baris + newline, sesuai "prints one line").
  2. Menulis teks yang SAMA PERSIS (tanpa trailing newline, tepat 118 karakter)
     ke `/output/entry.txt` — file inilah yang dibaca gate scorer.
  3. Fallback lokal: bila `/output` tidak bisa ditulis (mis. saat dijalankan di
     luar sandbox), tulis ke `./output/entry.txt` agar QA lokal tetap bisa
     memverifikasi isi file. Di sandbox make.fun, `/output` disediakan harness.
- **Tanpa network, tanpa input, tanpa randomness, tanpa dependensi eksternal.**
  Output deterministik: dua run menghasilkan byte yang identik (disyaratkan
  program/v1: program dijalankan dua kali dan hasilnya harus cocok).
- **Struktur repo minimal:**
  - `main.py` — program (satu string konstan + tulis file).
  - `README.md` — apa ini, cara menjalankan, baris final + jumlah karakter.
  - `ANALYST.md`, `ARCHITECT.md`, `QA-REPORT.md`, `SUBMISSION.md` — catatan
    pipeline (dokumentasi kerja, ikut di repo agar transparan bagi juri;
    tidak memengaruhi gate karena gate hanya membaca /output/entry.txt).
- **Cara menjalankan:** `python3 main.py` (Python >= 3.8 cukup; harness pakai 3.13).
