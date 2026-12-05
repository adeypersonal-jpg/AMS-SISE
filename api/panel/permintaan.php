<?php
// F2/F3: daftar permintaan baru; tidak dilanjutkan; jadikan gig (barang masuk)
require __DIR__.'/../lib.php';
$u = login_wajib();
if ($_SERVER['REQUEST_METHOD'] === 'GET') {
    $r = db()->query("SELECT * FROM permintaan WHERE status = 'Baru' ORDER BY dibuat DESC, id DESC")->fetchAll();
    out(array_map('permintaan_out', $r));
}
need_method('POST');
$b = body(); $kode = str($b['id'] ?? '', 12); $aksi = $b['aksi'] ?? '';
$pdo = db(); $pdo->beginTransaction();
$q = $pdo->prepare('SELECT * FROM permintaan WHERE kode = ?'); $q->execute([$kode]); $r = $q->fetch();
if (!$r || $r['status'] !== 'Baru') { $pdo->rollBack(); fail('Permintaan tidak ditemukan atau sudah diproses.', 404); }
if ($aksi === 'tolak') {
    $pdo->prepare("UPDATE permintaan SET status = 'Tidak dilanjutkan' WHERE id = ?")->execute([$r['id']]);
    catat($u['username'], "Permintaan $kode tidak dilanjutkan"); $pdo->commit(); out(['ok' => true]);
}
if ($aksi !== 'gig') { $pdo->rollBack(); fail('Aksi tidak dikenal.'); }
$sv = kode_baru('SV-'); $t = now();
$pdo->prepare("INSERT INTO gig (kode, permintaan_id, nama, hp, jenis, keluhan, tgl_req, tgl_masuk, status, kondisi, riwayat, diag, solusi, spare, upah, biaya, est_pick, garansi, lunas, diubah)
  VALUES (?,?,?,?,?,?,?,?,?,'','','','','',0,0,'','',0,?)")
    ->execute([$sv, $r['id'], $r['nama'], $r['hp'], $r['jenis'], $r['keluhan'], $r['dibuat'], $t, 'Barang Masuk', $t]);
$gid = (int)$pdo->lastInsertId();
$pdo->prepare('INSERT INTO gig_riwayat (gig_id, status, waktu) VALUES (?,?,?)')->execute([$gid, 'Barang Masuk', $t]);
$pdo->prepare("UPDATE permintaan SET status = 'Jadi gig' WHERE id = ?")->execute([$r['id']]);
catat($u['username'], "Gig $sv dibuat dari $kode");
$pdo->commit();
out(['kode' => $sv], 201);
