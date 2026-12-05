<?php
// F7: SISE cek status. Pesan gagal sama untuk semua kegagalan; percobaan gagal dibatasi.
require __DIR__.'/../lib.php';
need_method('POST');
$b = body(); $L = cfg()['limit']; $kunci = 'status:'.ip(); $detik = $L['jendela_menit'] * 60;
rl_cek($kunci, $L['gagal_maks'], $detik);
$kode = strtoupper(str($b['kode'] ?? '', 12)); $d = preg_replace('/\D/', '', (string)($b['hp4'] ?? ''));
$q = db()->prepare('SELECT * FROM gig WHERE kode = ?'); $q->execute([$kode]); $g = $q->fetch();
if (!$g || strlen($d) !== 4 || !hash_equals(substr($g['hp'], -4), $d)) {
    rl_tambah($kunci);
    fail('Data tidak ditemukan. Periksa kembali kode dan nomor Anda.', 404);
}
out(['id' => $g['kode'], 'jenis' => $g['jenis'], 'st' => $g['status'], 'batal' => $g['batal_alasan'] !== null,
     'estPick' => $g['est_pick'], 'lunas' => (bool)$g['lunas']]);
