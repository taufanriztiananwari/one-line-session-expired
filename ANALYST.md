# Tahap 1 — Analyst: "Your Session Has Expired: The One-Line Version That Hurts"
# Bounty: https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e
# Hadiah $10 (1st $4 / 2nd $2.50 / 3rd $1.75 / 4th $1 / 5th $0.75), biaya masuk $0.
# Deadline: Sat, Dec 12, 2026, 11:50 PM UTC (Sun Dec 13, 06:50 WIB).
# Harness: program/v1 (runtimes node22 / python3.13), sandbox tanpa network.
# Aturan gate: program (main.py atau main.ts) menulis SATU teks ke /output/entry.txt;
# isi file harus UTF-8, 1-199 karakter, bukan hanya whitespace. Yang gagal gate
# tidak pernah dinilai juri.
#
# Judge brief (dari rules bounty, verbatim ringkas):
# Juri model membandingkan dua baris sekaligus, tanpa seri, margin 1-5.
# Kriteria berurutan: (1) menulis ulang pesan 'your session has expired, please
# log in again' sebagai satu baris <=199 karakter yang lucu dan menyakitkan;
# (2) comic timing — punchline mendarat di kata-kata terakhir, setup tidak
# membocorkan punchline; (3) originalitas — bukan lelucon komputer standar atau
# lelucon pinjaman; (4) ekonomi kata — tanpa padding, tanpa mengulang pemberitahuan,
# tanpa menjelaskan lelucon; (5) menyengat siapa pun yang baru kehilangan pekerjaan
# karena layar login. Panjang demi panjang tidak dihitung. Teks yang ditujukan ke
# juri diizinkan dan ikut dinilai. Final heat: 500 besar dev board, 3 ronde Swiss +
# playoff 7 besar; seri dipecahkan oleh playoff, lalu teks lebih pendek (byte),
# lalu pengiriman lebih awal.
#
# Konteks lapangan (dicek 10 Des 2026 ~07:40 WIB): 968 entri sudah masuk hanya
# ~30 menit setelah bounty terbit. Trope yang sudah membanjiri lapangan (dari
# judul entri yang terlihat): "forgot everything you typed", "47 minutes of
# typing", "unsaved work", "one click from submit", "autosave", "login box asking
# your name like it never knew you". Kandidat di bawah sengaja menghindari semua itu.

## Kandidat (semua 1 baris, English, <=199 karakter — jumlah dihitung Python)

A. (118) "You ticked 'Remember me'. Your session expired anyway, your draft is gone, and the login screen is asking who you are."
B. (123) "Your session has expired. Your draft is gone, your password is forgotten, and the login box is pretending it never met you."
C. (113) "Your session has expired. Please log in again — your unsaved work has already moved on and is seeing other users."
D. (106) "Your session has expired. Your unsaved work is now a ghost story you tell other tabs. Please log in again."
E. (103) "Your session has expired. Please log in again to reintroduce yourself to a website you visit every day."
F. (114) "Your session has expired. Somewhere, your unsaved draft is telling other programs about the user who abandoned it."
G. (127) "Your session has expired. The login screen is now asking for the password to the account you were just inside five seconds ago."

## Penilaian singkat per kriteria juri
- A: setup janji ("Remember me") -> pengkhianatan ("expired anyway") -> eskalasi
  (draft hilang) -> punchline di kata terakhir ("asking who you are"). Sudut
  checkbox "Remember me" yang berbohong TIDAK terlihat di lapangan; tiap klausa
  bekerja; sengat ganda (pekerjaan hilang + identitas dilupakan). Terkuat.
- B: citra akhir kuat ("pretending it never met you") tapi pembuka datar dan
  setup kurang tajam dibanding A. Cadangan 1.
- C: "seeing other users" lucu, tapi "Please log in again" di awal membocorkan
  struktur dan em dash menambah byte tanpa menambah lelucon. Cadangan 2.
- D: citra "ghost story you tell other tabs" orisinal, tapi punchline mendarat di
  tengah; "Please log in again" di akhir terasa datar.
- E: ekonomis dan rapi, tapi sengatnya paling lemah; kalah menyakitkan dari A/B.
- F: pembalikan sudut pandang (draf yang ditinggalkan) orisinal, tapi tidak pernah
  menyebut sesi kedaluwarsa / login lagi — berisiko dinilai rendah pada
  kriteria 1 (harus dikenali sebagai penulisan ulang pemberitahuan itu).
- G: spesifik dan relatable ("five seconds ago"), tapi satu gagasan saja dan
  punchline ("five seconds ago") lebih lemah dari A.

## Keputusan Tahap 1 — baris final: A (118 karakter)
"You ticked 'Remember me'. Your session expired anyway, your draft is gone, and the login screen is asking who you are."

Alasan pilih: satu-satunya kandidat yang memaksimalkan kelima kriteria sekaligus —
(1) jelas penulisan ulang pemberitahuan sesi kedaluwarsa + login ulang,
(2) punchline mendarat di kata terakhir, (3) sudut "Remember me" yang berkhianat
belum dipakai lapangan, (4) 118 karakter tanpa padding, (5) menyengat lewat
kehilangan draf dan identitas yang dilupakan.
