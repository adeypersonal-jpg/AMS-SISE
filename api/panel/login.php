<?php
require __DIR__.'/../lib.php';
need_method('POST');
sesi();
$b = body(); $L = cfg()['limit']; $kunci = 'login:'.ip(); $detik = $L['jendela_menit'] * 60;
rl_cek($kunci, $L['gagal_maks'], $detik);
$q = db()->prepare('SELECT * FROM pengguna WHERE username = ?'); $q->execute([str($b['username'] ?? '', 40)]); $u = $q->fetch();
$hash = $u['pin_hash'] ?? '$2y$10$invalidinvalidinvalidinvalidinvalidinvalidinvalidinvalidi';   // waktu respons seragam
$ok = password_verify((string)($b['pin'] ?? ''), $hash) && $u;
if (!$ok) { rl_tambah($kunci); catat('-', 'Login gagal'); fail('ID atau PIN salah.', 401); }
session_regenerate_id(true);
$_SESSION['uid'] = $u['id']; $_SESSION['uname'] = $u['username']; $_SESSION['csrf'] = bin2hex(random_bytes(24));
catat($u['username'], 'Login');
out(['csrf' => $_SESSION['csrf'], 'username' => $u['username']]);
