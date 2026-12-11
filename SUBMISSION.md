# Tahap 5 — Submission Specialist: persiapan submit (BELUM TER-SUBMIT)

Bounty: "Your Session Has Expired: The One-Line Version That Hurts"
URL: https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e
Hadiah: $10 (1st $4, 2nd $2.50, 3rd $1.75, 4th $1, 5th $0.75). Biaya masuk $0.
Deadline: Sat, Dec 12, 2026, 11:50 PM UTC = Sun, Dec 13, 2026, 06:50 WIB.
Status lapangan saat dicek 10 Des 2026 ~07:40 WIB: 968 entri sudah masuk.

## File repo final (di `~/workspace/makefun/one-line-session-expired/`)
- `main.py` — program (Python 3.13 stdlib, tanpa dependensi/network)
- `README.md` — deskripsi + cara menjalankan
- `ANALYST.md` — 7 kandidat + alasan pilih baris final
- `ARCHITECT.md` — keputusan arsitektur
- `QA-REPORT.md` — hasil QA (LOLOS)
- `SUBMISSION.md` — file ini

## Baris final (118 karakter)
> You ticked 'Remember me'. Your session expired anyway, your draft is gone, and the login screen is asking who you are.

## Teks submission siap kirim
- **Title:** Your Session Has Expired: The One-Line Version That Hurts
- **Description (untuk kolom deskripsi bila ada):** A program that prints exactly
  one line — the 'your session has expired, please log in again' notice, rewritten
  to sting: you trusted the 'Remember me' checkbox, the session expired anyway,
  ate your draft, and the login screen is now asking who you are. Python 3.13
  stdlib only; no dependencies, no network; deterministic.
- **Repository:** repo GitHub publik (dibuat pada langkah 1 di bawah)
- **Commit:** SHA 40 karakter dari commit yang di-push (dicatat pada langkah 2)

## Syarat submit (dari requirements bounty + ATURAN-SCOUT.md)
- Wajib: `repo_url` (repo publik), `commit_sha` (40 karakter), `bundle` transkrip
  (.tar.gz dari semua sesi agen yang membangun entri ini — sesi top-level +
  semua subagent; handed-over TIDAK boleh karena `handed_over_places: none`,
  entri handed-over tidak mendapat tempat berbayar).
- Wajib per ATURAN-SCOUT: Transcript Gate 100% + `check` 100% PASS, nol FAIL,
  sebelum submit. Screenshot visual TIDAK relevan untuk bounty ini (bukan game;
  media-nya teks, tidak ada deliverable screenshot).
- Tanda tangan entri: wallet Solana yang terhubung ke akun make.fun
  (Taufan R A / @taufan-r-a) menandatangani pesan entri di browser; pesan hanya
  berlaku 10 menit dan untuk satu submission. Hadiah dibayar ke wallet itu (USDC).
- Batas: max 5 submission per entrant per hari UTC. Entri final = submission
  terakhir yang ber-receipt sebelum deadline (kecuali dipilih lain).
- Blind rounds: 3 ronde (berikutnya 11 Des 2026 00:03:20 UTC / 07:03 WIB);
  submit lebih awal memberi kesempatan dinilai di ronde 1.

## Langkah submit — yang masih harus dilakukan (berurutan)
1. **Buat repo GitHub publik lewat browser** (JANGAN via integrasi GitHub —
   ditolak 403; JANGAN buat wallet.json; JANGAN membayar apa pun).
   Nama yang disarankan: `one-line-session-expired`, akun `taufanriztiananwari`
   (akun yang sama dengan repo Token Radar). Repo harus publik dan kosong.
2. **Push isi folder kerja ke repo** dari PC Bapak (atau VM bila deploy key
   tersedia), lalu catat commit SHA 40 karakter. Pastikan `main.py` ada di root.
3. **Unduh kit kompetisi terbaru dari make.fun, buat transcript bundle, dan
   jalankan check hingga 100% PASS.** — BELUM DIJALANKAN di sesi ini (lihat
   "Yang belum selesai" di bawah). Bundle harus mencakup sesi ini beserta
   rantai parent-nya sampai perintah Bapak; sertakan system prompt dan
   instruction files sesuai aturan bundle; jangan redact kode/perintah/output.
4. **Submit di make.fun lewat browser sebagai Taufan R A**, isi repo URL +
   commit SHA + bundle transkrip, lalu **tanda tangani pesan entri di Phantom**
   saat diminta. Ini langkah terakhir yang butuh Bapak.
5. Verifikasi entri berstatus "passed" dan teksnya tampil di Feed bounty.

## Yang belum selesai (jujur)
- Langkah 3 (unduh kit + bundle transkrip + check) BELUM dijalankan di sesi
  ini: hasil pencarian di skill.md yang saya pakai untuk langkah itu ditandai
  oleh pemeriksaan keamanan sistem, sehingga saya tidak mengunduh kit dan
  tidak menjalankan bundle/check di sesi ini. **Agen induk perlu menjalankan
  dan memverifikasi langkah 3 sendiri (unduh kit terbaru, bundle, check 100%
  PASS) sebelum lanjut ke langkah 4.** Tanpa bundle + check lolos, entri
  ditolak di transcript gate dan tidak mendapat hadiah.
- Repo GitHub belum dibuat (butuh browser sebagai akun yang benar — langkah 1).
- Submit + tanda tangan wallet belum dilakukan (butuh Bapak di browser — langkah 4).

## Larangan yang dipatuhi
Tidak ada kredensial login/dompet yang diminta atau diproses; tidak ada
pembayaran; tidak ada wallet.json; tidak ada submit via CLI; tidak ada repo
dibuat via integrasi GitHub.
