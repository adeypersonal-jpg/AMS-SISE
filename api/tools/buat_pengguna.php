<?php
// Pemakaian (CLI): php api/tools/buat_pengguna.php <username> <pin>
// Membuat atau mengganti PIN pengguna panel teknisi. PIN disimpan sebagai hash.
if (PHP_SAPI !== 'cli') { http_response_code(404); exit; }
require __DIR__.'/../lib.php';
[$_, $u, $p] = $argv + [null, null, null];
if (!$u || !$p || strlen($p) < 4) { fwrite(STDERR, "Pemakaian: php buat_pengguna.php <username> <pin minimal 4 karakter>\n"); exit(1); }
$h = password_hash($p, PASSWORD_DEFAULT);
$q = db()->prepare('SELECT id FROM pengguna WHERE username = ?'); $q->execute([$u]);
if ($q->fetchColumn()) db()->prepare('UPDATE pengguna SET pin_hash = ? WHERE username = ?')->execute([$h, $u]);
else db()->prepare('INSERT INTO pengguna (username, pin_hash, dibuat) VALUES (?,?,?)')->execute([$u, $h, now()]);
echo "Pengguna '$u' siap.\n";
