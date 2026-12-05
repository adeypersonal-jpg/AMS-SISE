<?php
// F3-F6: daftar gig, edit per tahap, ubah status, pembayaran, pembatalan
require __DIR__.'/../lib.php';
$u = login_wajib();
const SEL = 'SELECT g.*, p.kode AS req_kode FROM gig g JOIN permintaan p ON p.id = g.permintaan_id';
if ($_SERVER['REQUEST_METHOD'] === 'GET') {
    $arsip = ($_GET['arsip'] ?? '0') === '1';
    $w = $arsip ? "WHERE g.batal_alasan IS NOT NULL OR g.status = 'Sudah Diambil'" : "WHERE g.batal_alasan IS NULL AND g.status <> 'Sudah Diambil'";
    out(array_map('gig_out', db()->query(SEL." $w ORDER BY g.tgl_masuk DESC, g.id DESC")->fetchAll()));
}
need_method('POST');
$b = body(); $kode = str($b['id'] ?? '', 12); $aksi = $b['aksi'] ?? '';
$pdo = db(); $pdo->beginTransaction();
$q = $pdo->prepare(SEL.' WHERE g.kode = ?'); $q->execute([$kode]); $g = $q->fetch();
if (!$g) { $pdo->rollBack(); fail('Gig tidak ditemukan.', 404); }
$t = now(); $aktor = $u['username'];
$riw = fn(string $s) => $pdo->prepare('INSERT INTO gig_riwayat (gig_id, status, waktu) VALUES (?,?,?)')->execute([$g['id'], $s, $t]);

if ($aksi === 'edit') {
    if ($g['batal_alasan'] !== null) { $pdo->rollBack(); fail('Gig sudah dibatalkan.', 409); }
    $bagian = ['masuk' => ['kondisi' => 500, 'riwayat' => 500],
               'cek' => ['diag' => 500, 'solusi' => 500, 'spare' => 500, 'upah' => 0, 'biaya' => 0, 'est_pick' => 80, 'garansi' => 300]];
    $k = $b['bagian'] ?? ''; if (!isset($bagian[$k])) { $pdo->rollBack(); fail('Bagian tidak dikenal.'); }
    $d = is_array($b['data'] ?? null) ? $b['data'] : []; $lama = []; $set = []; $val = [];
    foreach ($bagian[$k] as $f => $max) {
        $in = $f === 'est_pick' ? ($d['estPick'] ?? null) : ($d[$f] ?? null);
        if ($in === null) continue;
        $lama[$f] = $g[$f];
        $set[] = "$f = ?"; $val[] = $max === 0 ? max(0, (int)$in) : str($in, $max);
    }
    if ($set) { $val[] = $t; $val[] = $g['id'];
        $pdo->prepare('UPDATE gig SET '.implode(', ', $set).', diubah = ? WHERE id = ?')->execute($val); }
    catat($aktor, "Edit $kode ($k) dari ".json_encode($lama, JSON_UNESCAPED_UNICODE));
} elseif ($aksi === 'maju') {
    $ke = $b['ke'] ?? ''; $i = array_search($g['status'], STATUS, true); $j = array_search($ke, STATUS, true);
    if ($g['batal_alasan'] !== null || $j === false || $i === false) { $pdo->rollBack(); fail('Perubahan status tidak valid.', 409); }
    $ok = $j === $i + 1;
    if ($ke === 'Sedang Diperbaiki' && !cfg()['persetujuan_wajib'] && $g['status'] === 'Pengecekan') $ok = true;   // TBD-10
    if (!$ok) { $pdo->rollBack(); fail('Perubahan status tidak valid.', 409); }
    $pdo->prepare('UPDATE gig SET status = ?, diubah = ? WHERE id = ?')->execute([$ke, $t, $g['id']]);
    $riw($ke); catat($aktor, "$kode -> $ke");
} elseif ($aksi === 'bayar') {
    $m = $b['metode'] ?? '';
    if (!in_array($m, ['Cash', 'Transfer'], true)) { $pdo->rollBack(); fail('Metode pembayaran tidak valid.'); }
    if (!in_array($g['status'], ['Selesai', 'Sudah Diambil'], true) || $g['batal_alasan'] !== null || $g['lunas']) { $pdo->rollBack(); fail('Pembayaran tidak dapat dicatat.', 409); }
    $pdo->prepare('UPDATE gig SET metode = ?, lunas = 1, diubah = ? WHERE id = ?')->execute([$m, $t, $g['id']]);
    catat($aktor, "$kode lunas $m");
} elseif ($aksi === 'batal') {
    $a = str($b['alasan'] ?? '', 300);
    if ($a === '') { $pdo->rollBack(); fail('Alasan pembatalan wajib diisi.'); }
    if ($g['batal_alasan'] !== null || $g['status'] === 'Sudah Diambil') { $pdo->rollBack(); fail('Gig tidak dapat dibatalkan.', 409); }
    $pdo->prepare('UPDATE gig SET batal_alasan = ?, diubah = ? WHERE id = ?')->execute([$a, $t, $g['id']]);
    $riw("Batal: $a"); catat($aktor, "$kode batal: $a");
} else { $pdo->rollBack(); fail('Aksi tidak dikenal.'); }
$pdo->commit();
$q->execute([$kode]); out(gig_out($q->fetch()));
