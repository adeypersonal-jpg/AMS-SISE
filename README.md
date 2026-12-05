# SISE ADI MULTI SERVICE

Sistem Informasi Servis Elektronik (SISE) untuk usaha servis ADI MULTI SERVICE.
Tugas Rekayasa Perangkat Lunak, Teknik Informatika, Universitas Maritim Raja Ali Haji.

Dua aplikasi web berbagi satu database (PHP + MySQL/MariaDB):

1. **Website Pelanggan** (`website/`): profil usaha, form keluhan (captcha + persetujuan UU PDP), dan SISE Cek Status (kode SV- + 4 digit terakhir HP).
2. **Panel Teknisi** (`panel/`): terpisah, tidak ditautkan dari website, login ID + PIN. Permintaan masuk, gig, pembayaran, PDF laporan.

Komunikasi lewat WhatsApp (tautan wa.me). Pembayaran hanya Cash/Transfer manual. Tanpa akun pelanggan.

## Tautan

- Demo statis (GitHub Pages, data di browser, tanpa backend):
  - Website: https://adeypersonal-jpg.github.io/AMS-SISE/demo/website/
  - Panel: https://adeypersonal-jpg.github.io/AMS-SISE/demo/panel/ (ID `adi`, PIN `1234`)
- SRS v2.0: [docs/SRS-SISE-ADI-MULTI-SERVICE-v2.0.docx](docs/SRS-SISE-ADI-MULTI-SERVICE-v2.0.docx)

GitHub Pages hanya melayani file statis, jadi versi dengan backend (`website/`, `panel/`, `api/`) tidak jalan di sana. Jalankan lokal dengan XAMPP atau di hosting PHP.

## Struktur

```
website/    Website Pelanggan (memanggil ../api/)
panel/      Panel Teknisi (memanggil ../api/)
api/        PHP (PDO). public/ untuk pelanggan, panel/ untuk teknisi (wajib login)
database/   schema.sql (MySQL/MariaDB), contoh_permintaan.sql (3 permintaan contoh)
tests/      smoke.sh (uji API otomatis, SQLite)
demo/       prototipe lama berbasis localStorage, untuk GitHub Pages
docs/       SRS dan diagram
```

## Menjalankan dengan XAMPP

1. Salin folder repo ini ke `C:\xampp\htdocs\sise` (nama folder bebas).
2. Jalankan **Apache** dan **MySQL** di XAMPP Control Panel.
3. Buat database: buka http://localhost/phpmyadmin, tab **Import**, pilih `database/schema.sql`.
4. Salin `api/config.example.php` menjadi `api/config.local.php`, lalu sesuaikan (user/password MySQL, nomor WhatsApp).
5. Buat akun teknisi (ganti PIN-nya):
   ```
   C:\xampp\php\php.exe api\tools\buat_pengguna.php adi PIN_ANDA
   ```
6. Buka:
   - Website: http://localhost/sise/website/
   - Panel: http://localhost/sise/panel/

## Keputusan yang dipakai sementara (Appendix C SRS)

| TBD | Nilai sekarang | Di mana diubah |
|---|---|---|
| TBD-1 nomor WhatsApp | placeholder `6281200000000` | `api/config.local.php` |
| TBD-10 persetujuan wajib sebelum perbaikan | ya | `persetujuan_wajib` di config |
| TBD-13 batas kirim form | 5 per jam per alamat IP | `limit.keluhan_per_jam` |
| REQ-32 batas gagal cek status / login | 5 kali per 15 menit | `limit.gagal_maks`, `limit.jendela_menit` |
| TBD-3 stok sparepart, TBD-2 pelayan pelanggan | tidak dipakai di v1.0 | belum ada tabelnya |

## Keamanan yang sudah diterapkan di server

- Captcha dibuat dan dicek di server (sekali pakai).
- PIN disimpan sebagai hash (`password_hash`), login dibatasi percobaannya, sesi `HttpOnly` + `SameSite=Strict`, aksi panel dilindungi token CSRF.
- Semua query memakai prepared statement. Isian disaring panjangnya dan di-escape saat ditampilkan (SEC-6).
- Cek status memberi pesan gagal yang sama untuk semua kegagalan, dan hanya mengembalikan jenis, status, estimasi pengambilan, dan status lunas (tanpa nama, HP, atau biaya).
- Kode RQ-/SV- diacak, tanpa 0/O/1/I, dan dijaga unik di database.

## Pengujian

`bash tests/smoke.sh` menjalankan 38 pemeriksaan API (alur penuh, pembatasan percobaan, CSRF, status tidak boleh melompat). Memakai SQLite sementara, jadi skema MySQL di `database/schema.sql` belum diuji otomatis; impor di XAMPP untuk memastikannya.

## Status

| Bagian | Status |
|---|---|
| SRS v2.0 | draf selesai; TBD Appendix C belum diputuskan |
| Website, panel, API, database | ada |
| Diagram Appendix B (alur 2.0) | belum |
| Bab III UI, Bab IV DFD/Use Case/BPMN di Word | belum |
