# Tahap 4 — QA Auditor: LAPORAN LOLOS

Tanggal: 10 Des 2026 ~07:42 WIB. Program: `main.py` (Python 3.13 stdlib saja).

## Perintah yang dijalankan (di `~/workspace/makefun/one-line-session-expired/`)
```
python3 main.py            # run 1 — stdout + tulis /output/entry.txt
python3 main.py > /tmp/run2.txt 2>/tmp/run2.err   # run 2
python3 main.py > /tmp/run1.txt 2>/tmp/run1.err   # run 1 ulang (determinisme)
cmp /tmp/run1.txt /tmp/run2.txt
```
Lalu skrip Python pemeriksa membaca stdout dan `/output/entry.txt`.

## Hasil — LOLOS, 0 temuan
| Uji | Hasil |
|---|---|
| Exit code | 0 (kedua run) |
| stdout tepat 1 baris | YA — 1 baris |
| Panjang baris | 118 karakter / 118 byte (batas 199) |
| Isi stdout = baris final Tahap 1 | YA, persis |
| `/output/entry.txt` ada | YA (dibuat program saat `/output` belum ada) |
| Isi entry.txt = baris stdout | YA, persis; tanpa trailing newline |
| Panjang entry.txt | 118 karakter (gate: 1–199, bukan whitespace saja) |
| Determinisme (2 run) | stdout run1 == run2, IDENTIK |
| Dependensi eksternal | TIDAK ADA (stdlib saja) |
| Network / input / randomness | TIDAK ADA |

## Output yang diverifikasi
```
You ticked 'Remember me'. Your session expired anyway, your draft is gone, and the login screen is asking who you are.
```

## Catatan
- Di VM ini `/output` belum ada sebelum QA; program membuatnya sendiri
  (`/output/entry.txt`, 118 byte). Di sandbox make.fun `/output` disediakan
  harness — perilaku sama.
- Tidak ada revisi diperlukan. Program siap ke Tahap 5 (Submission Specialist).
