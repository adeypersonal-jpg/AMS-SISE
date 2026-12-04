# SISE ADI MULTI SERVICE

Sistem Informasi Servis Elektronik (SISE) untuk usaha servis ADI MULTI SERVICE.
Tugas Rekayasa Perangkat Lunak, Teknik Informatika, Universitas Maritim Raja Ali Haji.

Sistem terdiri dari dua aplikasi web yang berbagi satu database:

1. **Website Pelanggan** (publik): profil usaha, form keluhan (captcha + persetujuan UU PDP), dan SISE Cek Status Servis (kode servis SV- + 4 digit terakhir HP).
2. **Panel Teknisi** (terpisah, tidak ditautkan dari website, pakai login/PIN): permintaan masuk, gig, pembayaran, PDF laporan.

Komunikasi lewat WhatsApp (tautan wa.me). Pembayaran hanya Cash/Transfer manual. Tanpa akun pelanggan.

## Tautan

- Website Pelanggan: https://adeypersonal-jpg.github.io/AMS-SISE/
- Panel Teknisi: https://adeypersonal-jpg.github.io/AMS-SISE/panel/ (PIN demo `1234`)
- SRS v2.0: [docs/SRS-SISE-ADI-MULTI-SERVICE-v2.0.docx](docs/SRS-SISE-ADI-MULTI-SERVICE-v2.0.docx)

## Struktur

```
index.html      -> mengarahkan ke website/
website/        -> prototipe Website Pelanggan (HTML)
panel/          -> prototipe Panel Teknisi (HTML)
docs/           -> SRS (Word) dan diagram
api/            -> (rencana) API PHP
database/       -> (rencana) skema SQL dan ERD
```

## Status

| Bagian | Status |
|---|---|
| SRS v2.0 | selesai (draf), TBD Appendix C belum diputuskan |
| Prototipe website dan panel | ada, masih localStorage |
| Diagram Appendix B (alur 2.0) | belum |
| Database + API PHP + MySQL/MariaDB | belum |

## Catatan prototipe

- Kedua HTML memakai `localStorage` dengan kunci yang sama (`sise`). Di satu browser dan satu alamat, data dari website terbaca panel. Antar perangkat **tidak** terhubung; itu butuh backend.
- PIN demo `1234` dan nomor WhatsApp `6281200000000` hanya placeholder. Ganti sebelum dipakai.
- Captcha, PIN, dan batas percobaan gagal masih di sisi klien. Pada versi backend semuanya diverifikasi di server (SEC-1, SEC-6).
- Jangan simpan data pelanggan asli di prototipe ini.

## Menjalankan prototipe

Buka `website/index.html` dan `panel/index.html` di browser, atau tayangkan lewat GitHub Pages (Settings, Pages, branch `main`, folder `/root`).

## Rencana teknologi

PHP + MySQL/MariaDB di hosting PHP (GitHub Pages hanya mendukung file statis).
