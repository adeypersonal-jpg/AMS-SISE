<?php
// F1: pelanggan mengirim keluhan -> kode permintaan RQ-xxxxxx
require __DIR__.'/../lib.php';
need_method('POST');
sesi();
$b = body();
$nama = str($b['nama'] ?? '', 60); $jenis = str($b['jenis'] ?? '', 60); $keluhan = str($b['keluhan'] ?? '', 600);
$hp = preg_replace('/\D/', '', (string)($b['hp'] ?? ''));
if ($nama === '' || $jenis === '' || $keluhan === '') fail('Nama, jenis perangkat, dan keluhan wajib diisi.');
if (strlen($hp) < 9 || strlen($hp) > 14) fail('Nomor HP tidak valid.');
$cap = $_SESSION['cap'] ?? null; unset($_SESSION['cap']);           // sekali pakai
if ($cap === null || trim((string)($b['captcha'] ?? '')) !== (string)$cap) fail('Jawaban verifikasi salah.');
if (($b['setuju'] ?? false) !== true) fail('Centang persetujuan data pribadi.');
$L = cfg()['limit']; $kunci = 'keluhan:'.ip();
rl_cek($kunci, $L['keluhan_per_jam'], 3600);
rl_tambah($kunci);
$kode = kode_baru('RQ-');
db()->prepare('INSERT INTO permintaan (kode, nama, hp, jenis, keluhan, status, dibuat) VALUES (?,?,?,?,?,?,?)')
    ->execute([$kode, $nama, $hp, $jenis, $keluhan, 'Baru', now()]);
out(['kode' => $kode, 'wa' => cfg()['wa_number']], 201);
