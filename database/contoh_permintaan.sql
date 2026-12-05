-- Tiga permintaan contoh untuk mencoba panel teknisi (versi XAMPP).
-- Impor lewat phpMyAdmin: pilih database "sise", tab Import. Aman diimpor berulang (kode sama dilewati).
USE sise;
INSERT IGNORE INTO permintaan (kode, nama, hp, jenis, keluhan, status, dibuat) VALUES
('RQ-K7M2XA', 'Budi Santoso',  '081234567890', 'TV LED 32 inci', 'Layar mati, lampu indikator menyala', 'Baru', UTC_TIMESTAMP()),
('RQ-P4N8TD', 'Siti Aminah',   '085512345678', 'Kulkas 2 pintu', 'Tidak dingin, kompresor berbunyi',    'Baru', UTC_TIMESTAMP()),
('RQ-W9H3CE', 'Rahmat Hidayat','087712345678', 'Mesin cuci',     'Tidak mau berputar saat mengeringkan', 'Baru', UTC_TIMESTAMP());
