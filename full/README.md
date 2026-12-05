# Versi lengkap (PHP + MySQL)

Website, panel, API PHP, dan database. Website dan panel terhubung lewat satu database.

```
website/    Website Pelanggan (memanggil ../api/)
panel/      Panel Teknisi (memanggil ../api/)
api/        PHP (PDO): public/ untuk pelanggan, panel/ untuk teknisi (wajib login)
database/   schema.sql, contoh_permintaan.sql, contoh_gig.sql
tests/      smoke.sh (uji API otomatis, SQLite)
```

## Menjalankan dengan XAMPP (Windows)

1. Pasang XAMPP (PHP 8.x) dan Git.
2. Clone repo ke htdocs:
   ```
   cd C:\xampp\htdocs
   git clone https://github.com/adeypersonal-jpg/AMS-SISE.git sise
   ```
3. Di XAMPP Control Panel, **Start** Apache dan MySQL.
4. Buka http://localhost/phpmyadmin, tab **Import** (tanpa memilih database), pilih `C:\xampp\htdocs\sise\full\database\schema.sql`, klik **Import**.
5. Buat file konfigurasi:
   ```
   cd C:\xampp\htdocs\sise\full\api
   copy config.example.php config.local.php
   notepad config.local.php
   ```
   Ganti `wa_number` (awalan 62, tanpa 0 dan +), simpan.
6. Buat akun teknisi (ID `adi`, ganti `PIN_ANDA`):
   ```
   C:\xampp\php\php.exe C:\xampp\htdocs\sise\full\api\tools\buat_pengguna.php adi PIN_ANDA
   ```
7. Buka:
   - Website: http://localhost/sise/full/website/
   - Panel: http://localhost/sise/full/panel/

Update: `cd C:\xampp\htdocs\sise` lalu `git pull`. `config.local.php` tidak ikut ter-commit dan tidak tertimpa.

## Data contoh (opsional)

Impor lewat phpMyAdmin (pilih database **sise**, tab Import). Aman diimpor berulang.

- `database/contoh_permintaan.sql`: 3 permintaan baru di tab Permintaan.
- `database/contoh_gig.sql`: dua gig, `SV-DM4K7P` + `7890` (Sedang Diperbaiki) dan `SV-TS9R2N` + `5678` (Selesai), untuk dicoba di Cek Status.

Data di database hanya ada di komputer yang menjalankannya. Repo ini berisi kode dan skema, bukan isi database.

## Keputusan sementara (Appendix C SRS)

| TBD | Nilai sekarang | Diubah di |
|---|---|---|
| TBD-1 nomor WhatsApp | placeholder | `api/config.local.php` |
| TBD-10 persetujuan wajib sebelum perbaikan | ya | `persetujuan_wajib` |
| TBD-13 batas kirim form | 5 per jam per IP | `limit.keluhan_per_jam` |
| REQ-32 batas gagal cek status / login | 5 kali per 15 menit | `limit.gagal_maks`, `limit.jendela_menit` |
| TBD-3 stok sparepart, TBD-2 pelayan pelanggan | tidak dipakai di v1.0 | belum ada tabelnya |

## Keamanan di server

Captcha sekali pakai dicek di server; PIN di-hash (`password_hash`); login dan cek status dibatasi percobaannya; sesi `HttpOnly` + `SameSite=Strict`; aksi panel pakai token CSRF; semua query prepared statement; isian disaring dan di-escape saat tampil (SEC-6). Cek status hanya mengembalikan jenis, status, estimasi pengambilan, dan status lunas, dengan pesan gagal yang sama untuk semua kegagalan. Kode RQ-/SV- diacak (tanpa 0/O/1/I) dan unik di database.

## Pengujian

`bash full/tests/smoke.sh` menjalankan 38 pemeriksaan API dengan SQLite sementara. Skema MySQL di `schema.sql` belum diuji otomatis; impor di XAMPP untuk memastikannya.
