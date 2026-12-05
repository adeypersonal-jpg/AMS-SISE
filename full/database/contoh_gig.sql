-- Dua gig contoh (sama seperti di versi demo) untuk mencoba Cek Status dan panel.
--   SV-DM4K7P + 4 digit HP 7890  -> Sedang Diperbaiki
--   SV-TS9R2N + 4 digit HP 5678  -> Selesai
-- Impor lewat phpMyAdmin: database "sise", tab Import. Aman diimpor berulang.
USE sise;
INSERT IGNORE INTO permintaan (kode, nama, hp, jenis, keluhan, status, dibuat) VALUES
('RQ-DM4K7P', 'Contoh Pelanggan', '081234567890', 'TV LED 32 inci', 'Layar mati, lampu indikator menyala', 'Jadi gig', UTC_TIMESTAMP()),
('RQ-TS9R2N', 'Siti Aminah',      '085512345678', 'Kulkas 2 pintu',  'Tidak dingin',                        'Jadi gig', UTC_TIMESTAMP());

INSERT IGNORE INTO gig (kode, permintaan_id, nama, hp, jenis, keluhan, tgl_req, tgl_masuk, status, diag, solusi, spare, upah, biaya, est_pick, garansi, lunas, diubah)
SELECT 'SV-DM4K7P', id, nama, hp, jenis, keluhan, dibuat, dibuat, 'Sedang Diperbaiki', 'Backlight rusak', 'Ganti strip LED', 'Strip LED, Rp150.000', 50000, 200000, '3 hari', '30 hari', 0, UTC_TIMESTAMP()
FROM permintaan WHERE kode = 'RQ-DM4K7P';
INSERT IGNORE INTO gig (kode, permintaan_id, nama, hp, jenis, keluhan, tgl_req, tgl_masuk, status, diag, solusi, spare, upah, biaya, est_pick, garansi, lunas, diubah)
SELECT 'SV-TS9R2N', id, nama, hp, jenis, keluhan, dibuat, dibuat, 'Selesai', 'Freon bocor', 'Isi ulang freon', '', 0, 250000, 'Hari ini', '14 hari', 0, UTC_TIMESTAMP()
FROM permintaan WHERE kode = 'RQ-TS9R2N';

INSERT INTO gig_riwayat (gig_id, status, waktu)
SELECT g.id, g.status, UTC_TIMESTAMP() FROM gig g
WHERE g.kode IN ('SV-DM4K7P', 'SV-TS9R2N') AND NOT EXISTS (SELECT 1 FROM gig_riwayat r WHERE r.gig_id = g.id);
