#!/usr/bin/env bash
# Uji asap API memakai SQLite sementara + server bawaan PHP. Pemakaian: bash tests/smoke.sh
set -u
cd "$(dirname "$0")/.."
T=$(mktemp -d); DB="$T/t.db"; PORT=${PORT:-8099}; B="http://127.0.0.1:$PORT/api"
cat > "$T/cfg.php" <<PHP
<?php return ['db'=>['dsn'=>'sqlite:$DB','user'=>null,'pass'=>null],'wa_number'=>'6281200000000','persetujuan_wajib'=>true,'limit'=>['keluhan_per_jam'=>5,'gagal_maks'=>5,'jendela_menit'=>15]];
PHP
php -r '$p=new PDO("sqlite:'"$DB"'");$p->exec(file_get_contents("tests/schema.sqlite.sql"));'
export SISE_CONFIG="$T/cfg.php"
php api/tools/buat_pengguna.php adi 1234 >/dev/null
php -S 127.0.0.1:$PORT >/dev/null 2>&1 & SP=$!; sleep 1
trap 'kill $SP 2>/dev/null; rm -rf "$T"' EXIT
P=0; F=0
chk(){ if [ "$2" = "$3" ]; then P=$((P+1)); echo "ok   $1"; else F=$((F+1)); echo "GAGAL $1 (dapat '$2', harap '$3')"; fi; }
J(){ python3 -c "import sys,json;d=json.load(sys.stdin);print(eval(sys.argv[1]))" "$1"; }
C="$T/c1"; PC="$T/c2"
post(){ curl -s -o "$T/o" -w '%{http_code}' -H 'Content-Type: application/json' "${@:2}" -d "$1"; }
# --- captcha + keluhan
Q=$(curl -s -c $C $B/public/captcha.php | J "d['soal']"); A=$(python3 -c "print(sum(int(x) for x in '$Q'.split('=')[0].split('+')))")
chk "keluhan tanpa persetujuan ditolak" "$(post '{"nama":"Budi","hp":"081234567890","jenis":"TV","keluhan":"mati","captcha":"'$A'","setuju":false}' -b $C $B/public/keluhan.php)" 400
chk "captcha sekali pakai (jawaban benar kedua kali gagal)" "$(post '{"nama":"Budi","hp":"081234567890","jenis":"TV","keluhan":"mati","captcha":"'$A'","setuju":true}' -b $C $B/public/keluhan.php)" 400
Q=$(curl -s -c $C $B/public/captcha.php | J "d['soal']"); A=$(python3 -c "print(sum(int(x) for x in '$Q'.split('=')[0].split('+')))")
chk "keluhan sah" "$(post '{"nama":"Budi","hp":"0812-3456-7890","jenis":"TV LED","keluhan":"layar mati","captcha":"'$A'","setuju":true}' -b $C -c $C $B/public/keluhan.php)" 201
RQ=$(J "d['kode']" < $T/o); chk "kode RQ- 9 karakter tanpa 0/O/1/I" "$(echo $RQ | grep -Eq '^RQ-[A-HJ-NP-Z2-9]{6}$' && echo y)" y
# --- panel
chk "panel tanpa login 401" "$(curl -s -o /dev/null -w '%{http_code}' $B/panel/permintaan.php)" 401
chk "PIN salah 401" "$(post '{"username":"adi","pin":"0000"}' -c $PC $B/panel/login.php)" 401
chk "login" "$(post '{"username":"adi","pin":"1234"}' -c $PC -b $PC $B/panel/login.php)" 200
CS=$(J "d['csrf']" < $T/o); H="X-CSRF-Token: $CS"
chk "POST tanpa CSRF 403" "$(post '{"id":"'$RQ'","aksi":"gig"}' -b $PC $B/panel/permintaan.php)" 403
chk "daftar permintaan berisi 1" "$(curl -s -b $PC $B/panel/permintaan.php | J 'len(d)')" 1
chk "jadi gig" "$(post '{"id":"'$RQ'","aksi":"gig"}' -b $PC -H "$H" $B/panel/permintaan.php)" 201
SV=$(J "d['kode']" < $T/o); chk "kode SV-" "$(echo $SV | grep -Eq '^SV-[A-HJ-NP-Z2-9]{6}$' && echo y)" y
chk "permintaan tidak bisa dijadikan gig dua kali" "$(post '{"id":"'$RQ'","aksi":"gig"}' -b $PC -H "$H" $B/panel/permintaan.php)" 404
g(){ post "$1" -b $PC -H "$H" $B/panel/gig.php; }
chk "lompat status ditolak" "$(g '{"id":"'$SV'","aksi":"maju","ke":"Selesai"}')" 409
chk "maju Pengecekan" "$(g '{"id":"'$SV'","aksi":"maju","ke":"Pengecekan"}')" 200
chk "Perbaiki tanpa persetujuan ditolak (TBD-10)" "$(g '{"id":"'$SV'","aksi":"maju","ke":"Sedang Diperbaiki"}')" 409
chk "edit estimasi" "$(g '{"id":"'$SV'","aksi":"edit","bagian":"cek","data":{"diag":"Backlight","upah":50000,"biaya":150000,"estPick":"3 hari","garansi":"30 hari"}}')" 200
chk "biaya tersimpan" "$(J "d['biaya']" < $T/o)" 150000
chk "maju Menunggu Persetujuan" "$(g '{"id":"'$SV'","aksi":"maju","ke":"Menunggu Persetujuan"}')" 200
chk "bayar sebelum selesai ditolak" "$(g '{"id":"'$SV'","aksi":"bayar","metode":"Cash"}')" 409
for s in "Sedang Diperbaiki" "Selesai"; do g '{"id":"'$SV'","aksi":"maju","ke":"'"$s"'"}' >/dev/null; done
chk "bayar metode tak sah ditolak" "$(g '{"id":"'$SV'","aksi":"bayar","metode":"Kredit"}')" 400
chk "bayar Cash" "$(g '{"id":"'$SV'","aksi":"bayar","metode":"Cash"}')" 200
chk "bayar dua kali ditolak" "$(g '{"id":"'$SV'","aksi":"bayar","metode":"Transfer"}')" 409
chk "riwayat status 5 entri" "$(curl -s -b $PC $B/panel/gig.php | J "len(d[0]['riw'])")" 5
# --- cek status publik
st(){ post "$1" $B/public/status.php; }
chk "status benar" "$(st '{"kode":"'$SV'","hp4":"7890"}')" 200
chk "status tidak membocorkan nama/HP/biaya" "$(J "sorted(d.keys())" < $T/o)" "['batal', 'estPick', 'id', 'jenis', 'lunas', 'st']"
chk "kode huruf kecil diterima" "$(st '{"kode":"'$(echo $SV | tr A-Z a-z)'","hp4":"7890"}')" 200
chk "gagal HP salah 404" "$(st '{"kode":"'$SV'","hp4":"1111"}')" 404; M1=$(J "d['error']" < $T/o)
chk "gagal kode salah 404" "$(st '{"kode":"SV-AAAAAA","hp4":"7890"}')" 404; M2=$(J "d['error']" < $T/o)
chk "pesan gagal sama" "$M1" "$M2"
for i in 1 2 3; do st '{"kode":"SV-AAAAAA","hp4":"0000"}' >/dev/null; done
chk "dibatasi setelah 5 gagal (429)" "$(st '{"kode":"'$SV'","hp4":"7890"}')" 429
# --- batal & arsip
Q=$(curl -s -c $C $B/public/captcha.php | J "d['soal']"); A=$(python3 -c "print(sum(int(x) for x in '$Q'.split('=')[0].split('+')))")
post '{"nama":"Sari","hp":"085512345678","jenis":"Kulkas","keluhan":"tidak dingin","captcha":"'$A'","setuju":true}' -b $C $B/public/keluhan.php >/dev/null; RQ2=$(J "d['kode']" < $T/o)
post '{"id":"'$RQ2'","aksi":"gig"}' -b $PC -H "$H" $B/panel/permintaan.php >/dev/null; SV2=$(J "d['kode']" < $T/o)
chk "batal tanpa alasan ditolak" "$(g '{"id":"'$SV2'","aksi":"batal","alasan":"  "}')" 400
chk "batal dengan alasan" "$(g '{"id":"'$SV2'","aksi":"batal","alasan":"Pelanggan tidak setuju biaya"}')" 200
chk "arsip berisi gig batal" "$(curl -s -b $PC "$B/panel/gig.php?arsip=1" | J "len(d)")" 1
chk "maju setelah batal ditolak" "$(g '{"id":"'$SV2'","aksi":"maju","ke":"Pengecekan"}')" 409
chk "XSS tersimpan apa adanya sebagai teks (escape di tampilan)" "$(g '{"id":"'$SV'","aksi":"edit","bagian":"masuk","data":{"kondisi":"<b>x</b>"}}')" 200
chk "log tercatat" "$(php -r '$p=new PDO("sqlite:'"$DB"'");echo $p->query("select count(*)>8 from log_aktivitas")->fetchColumn();')" 1
chk "logout" "$(post '{}' -b $PC -H "$H" $B/panel/sesi.php)" 200
chk "setelah logout 401" "$(curl -s -o /dev/null -w '%{http_code}' -b $PC $B/panel/gig.php)" 401
echo; echo "lulus=$P gagal=$F"; [ $F -eq 0 ]
