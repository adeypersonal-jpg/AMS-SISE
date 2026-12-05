<?php
// GET: status login. POST: logout.
require __DIR__.'/../lib.php';
sesi();
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $u = login_wajib(); catat($u['username'], 'Logout');
    $_SESSION = []; session_destroy(); out(['ok' => true]);
}
need_method('GET');
out(empty($_SESSION['uid']) ? ['login' => false] : ['login' => true, 'csrf' => $_SESSION['csrf'], 'username' => $_SESSION['uname']]);
