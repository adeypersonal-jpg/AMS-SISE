<?php
declare(strict_types=1);

const ALFABET = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';   // tanpa 0, O, 1, I
const STATUS  = ['Barang Masuk','Pengecekan','Menunggu Persetujuan','Sedang Diperbaiki','Selesai','Sudah Diambil'];

function cfg(): array {
    static $c = null;
    if ($c === null) {
        $f = getenv('SISE_CONFIG') ?: (is_file(__DIR__.'/config.local.php') ? __DIR__.'/config.local.php' : __DIR__.'/config.example.php');
        $c = require $f;
    }
    return $c;
}
function db(): PDO {
    static $pdo = null;
    if ($pdo === null) {
        $d = cfg()['db'];
        $pdo = new PDO($d['dsn'], $d['user'] ?? null, $d['pass'] ?? null, [
            PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
            PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
            PDO::ATTR_EMULATE_PREPARES => false,
        ]);
        if ($pdo->getAttribute(PDO::ATTR_DRIVER_NAME) === 'sqlite') $pdo->exec('PRAGMA foreign_keys = ON');
    }
    return $pdo;
}
function out($data, int $code = 200): never {
    http_response_code($code);
    header('Content-Type: application/json; charset=utf-8');
    header('Cache-Control: no-store');
    header('X-Content-Type-Options: nosniff');
    echo json_encode($data, JSON_UNESCAPED_UNICODE);
    exit;
}
function fail(string $msg, int $code = 400): never { out(['error' => $msg], $code); }
set_exception_handler(function (Throwable $e) {
    error_log('[SISE] '.$e);
    fail('Terjadi kesalahan pada server.', 500);
});
function need_method(string $m): void {
    if ($_SERVER['REQUEST_METHOD'] !== $m) { header('Allow: '.$m); fail('Metode tidak diizinkan.', 405); }
}
function body(): array {
    $j = json_decode((string)file_get_contents('php://input'), true);
    return is_array($j) ? $j : [];
}
function str($v, int $max): string {
    $s = is_string($v) ? trim($v) : '';
    $s = preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/u', '', $s) ?? '';
    return mb_substr($s, 0, $max);
}
function now(): string { return gmdate('Y-m-d H:i:s'); }
function iso(?string $s): ?string { return $s ? gmdate('c', strtotime($s.' UTC')) : null; }
function ip(): string { return $_SERVER['REMOTE_ADDR'] ?? '0.0.0.0'; }

function sesi(): void {
    if (session_status() === PHP_SESSION_ACTIVE) return;
    session_name('sise_sid');
    session_set_cookie_params(['httponly' => true, 'samesite' => 'Strict', 'secure' => !empty($_SERVER['HTTPS']), 'path' => '/']);
    session_start();
}
function login_wajib(): array {
    sesi();
    if (empty($_SESSION['uid'])) fail('Belum login.', 401);
    if ($_SERVER['REQUEST_METHOD'] !== 'GET') {
        $t = $_SERVER['HTTP_X_CSRF_TOKEN'] ?? '';
        if (!is_string($t) || !hash_equals((string)($_SESSION['csrf'] ?? ''), $t)) fail('Token tidak valid.', 403);
    }
    return ['id' => $_SESSION['uid'], 'username' => $_SESSION['uname']];
}

// ---- kode acak unik (RQ-xxxxxx / SV-xxxxxx), dijaga di database ----
function kode_baru(string $prefix): string {
    $q = db()->prepare('SELECT 1 FROM permintaan WHERE kode = ? UNION SELECT 1 FROM gig WHERE kode = ?');
    do {
        $c = $prefix;
        for ($i = 0; $i < 6; $i++) $c .= ALFABET[random_int(0, strlen(ALFABET) - 1)];
        $q->execute([$c, $c]);
    } while ($q->fetchColumn() !== false);
    return $c;
}

// ---- pembatasan percobaan ----
function rl_hitung(string $kunci, int $detik): int {
    $q = db()->prepare('SELECT COUNT(*) FROM percobaan WHERE kunci = ? AND waktu >= ?');
    $q->execute([$kunci, gmdate('Y-m-d H:i:s', time() - $detik)]);
    return (int)$q->fetchColumn();
}
function rl_tambah(string $kunci): void {
    db()->prepare('INSERT INTO percobaan (kunci, waktu) VALUES (?, ?)')->execute([$kunci, now()]);
    if (random_int(1, 50) === 1) db()->prepare('DELETE FROM percobaan WHERE waktu < ?')->execute([gmdate('Y-m-d H:i:s', time() - 86400)]);
}
function rl_cek(string $kunci, int $maks, int $detik): void {
    if (rl_hitung($kunci, $detik) >= $maks) fail('Terlalu banyak percobaan. Coba lagi nanti atau hubungi teknisi.', 429);
}

function catat(string $aktor, string $aksi): void {
    db()->prepare('INSERT INTO log_aktivitas (waktu, aktor, aksi) VALUES (?, ?, ?)')->execute([now(), $aktor, $aksi]);
}

// ---- bentuk keluaran (kunci disamakan dengan prototipe) ----
function permintaan_out(array $r): array {
    return ['id' => $r['kode'], 'nama' => $r['nama'], 'hp' => $r['hp'], 'jenis' => $r['jenis'],
            'keluhan' => $r['keluhan'], 'tgl' => iso($r['dibuat']), 'st' => $r['status']];
}
function gig_out(array $g): array {
    $q = db()->prepare('SELECT status, waktu FROM gig_riwayat WHERE gig_id = ? ORDER BY id');
    $q->execute([$g['id']]);
    $riw = array_map(fn($x) => ['s' => $x['status'], 't' => iso($x['waktu'])], $q->fetchAll());
    return ['id' => $g['kode'], 'reqId' => $g['req_kode'] ?? null, 'nama' => $g['nama'], 'hp' => $g['hp'], 'jenis' => $g['jenis'],
        'keluhan' => $g['keluhan'], 'tglReq' => iso($g['tgl_req']), 'tglMasuk' => iso($g['tgl_masuk']), 'st' => $g['status'],
        'kondisi' => $g['kondisi'], 'riwayat' => $g['riwayat'], 'diag' => $g['diag'], 'solusi' => $g['solusi'],
        'spare' => $g['spare'], 'upah' => (int)$g['upah'], 'biaya' => (int)$g['biaya'], 'estPick' => $g['est_pick'],
        'garansi' => $g['garansi'], 'metode' => $g['metode'] ?? '', 'lunas' => (bool)$g['lunas'],
        'batal' => $g['batal_alasan'], 'riw' => $riw];
}
