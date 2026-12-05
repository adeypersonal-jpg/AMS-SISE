<?php
require __DIR__.'/../lib.php';
need_method('GET');
sesi();
$a = random_int(2, 9); $b = random_int(2, 9);
$_SESSION['cap'] = $a + $b;
out(['soal' => "$a + $b = ?"]);
