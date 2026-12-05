<?php
// Salin file ini menjadi config.local.php lalu sesuaikan. config.local.php tidak ikut di-commit.
return [
    'db' => [
        'dsn'  => 'mysql:host=localhost;dbname=sise;charset=utf8mb4',
        'user' => 'root',
        'pass' => '',
    ],
    'wa_number' => '6281200000000',   // TBD-1: ganti dengan nomor WhatsApp resmi (format 62...)
    'persetujuan_wajib' => true,      // TBD-10: true = tombol Perbaiki hanya setelah status Menunggu Persetujuan
    'limit' => [                      // TBD-13 / REQ-7 / REQ-32
        'keluhan_per_jam' => 5,
        'gagal_maks'      => 5,       // salah kode (cek status) atau salah PIN (login)
        'jendela_menit'   => 15,
    ],
];
