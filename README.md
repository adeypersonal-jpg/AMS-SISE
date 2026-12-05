# SISE ADI MULTI SERVICE

Sistem Informasi Servis Elektronik (SISE) untuk usaha servis ADI MULTI SERVICE.
Tugas Rekayasa Perangkat Lunak, Teknik Informatika, Universitas Maritim Raja Ali Haji.

Dua aplikasi web: **Website Pelanggan** (profil, form keluhan, cek status) dan **Panel Teknisi** (permintaan, gig, pembayaran, PDF; login ID + PIN, tidak ditautkan dari website).
Komunikasi lewat WhatsApp (wa.me). Pembayaran Cash/Transfer manual. Tanpa akun pelanggan.

Repo ini punya **dua versi yang terpisah**:

| | `demo/` | `full/` |
|---|---|---|
| Isi | HTML saja | HTML + API PHP + database MySQL |
| Data | di browser (localStorage), tidak terhubung antar perangkat | di database, website dan panel terhubung |
| Tayang di | GitHub Pages | XAMPP lokal atau hosting PHP |
| Untuk | mencoba tampilan dan alur | sistem sebenarnya |
| Login panel | ID `adi`, PIN `1234` | ID `adi`, PIN buatanmu sendiri |
| Panduan | [demo/README.md](demo/README.md) | [full/README.md](full/README.md) |

## Tautan

- Demo website: https://adeypersonal-jpg.github.io/AMS-SISE/
- Demo panel: https://adeypersonal-jpg.github.io/AMS-SISE/panel/ (ID `adi`, PIN `1234`)
- Versi lengkap: jalankan lokal, lihat [full/README.md](full/README.md)
- SRS v2.0: [docs/SRS-SISE-ADI-MULTI-SERVICE-v2.0.docx](docs/SRS-SISE-ADI-MULTI-SERVICE-v2.0.docx)

GitHub Pages hanya melayani file statis, jadi versi `full/` tidak bisa tayang di sana.

## Struktur

```
demo/     versi demo (website/, panel/)
full/     versi lengkap (website/, panel/, api/, database/, tests/)
docs/     SRS dan diagram
website/, panel/   pengalih alamat lama saja
index.html         pengalih ke demo
```

## Status

| Bagian | Status |
|---|---|
| SRS v2.0 | draf selesai; TBD Appendix C belum diputuskan |
| Demo | ada, dengan data contoh bawaan |
| Versi lengkap (API + database) | ada, 38 uji API lulus (SQLite); impor MySQL belum diuji di XAMPP |
| Diagram Appendix B (alur 2.0) | belum |
| Bab III UI, Bab IV DFD/Use Case/BPMN di Word | belum |
