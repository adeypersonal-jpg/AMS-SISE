from svgkit import *
s=Svg(920,830)
def lab(x,y,t,a='middle',sz=13.5): s.text(x,y,t,sz,anchor=a,halo=True)
s.entity(60,400,100,720,'Teknisi /\nPemilik',15)
X=360;R=62
names=[(100,'2.1\nTampilkan dan\nputuskan\npermintaan'),(250,'2.2\nCatat penerimaan\ndan buat gig'),(400,'2.3\nPengecekan,\nestimasi,\npersetujuan'),(550,'2.4\nPerbaikan dan\nubah status'),(700,'2.5\nBatalkan gig')]
for y,t in names: s.proc(X,y,R,t,13)
s.store(780,100,190,40,'D1','Data_permintaan',12)
s.store(780,470,190,500,'D2','Data_servis',12)
# Teknisi -> proses
def lx(y): return X-math.sqrt(R*R-(y-0)**2) if False else None
def left(y,py): return X-math.sqrt(R*R-(y-py)**2)
def right(y,py): return X+math.sqrt(R*R-(y-py)**2)
s.line([(110,85),(left(85,100),85)]);   lab(205,72,'Keputusan_permintaan',sz=13)
s.line([(left(118,100),118),(110,118)]);lab(205,133,'Daftar_permintaan',sz=13)
s.line([(110,250),(left(250,250),250)]);lab(205,237,'Data_penerimaan',sz=13)
s.line([(left(270,250),270),(110,270)]);lab(205,285,'Kode_servis',sz=13)
s.line([(110,385),(left(385,400),385)]);lab(205,372,'Data_estimasi',sz=13)
s.line([(110,420),(left(420,400),420)]);lab(205,435,'Persetujuan',sz=13)
s.line([(110,550),(left(550,550),550)]);lab(205,537,'Status_perbaikan',sz=13)
s.line([(110,700),(left(700,700),700)]);lab(205,687,'Alasan_batal',sz=13)
# 2.1 <-> D1
s.line([(685,88),(right(88,100),88)]);   lab(560,75,'Data_permintaan')
s.line([(right(112,100),112),(685,112)]);lab(560,127,'Status_permintaan')
# 2.2 <- D1 / -> D1
s.line([(740,122),(right(222,250)-2,222)]);  lab(640,160,'Data_permintaan','start')
s.line([(right(240,250)+2,238),(655,122)]) if False else None
# 2.2 -> D2
s.line([(right(250,250),250),(685,250)]);   lab(560,237,'Data_gig')
# 2.3,2.4,2.5 <-> D2
for y,l1,l2 in [(400,'Data_estimasi','Data_servis'),(550,'Data_perbaikan','Data_servis'),(700,'Data_batal','Data_servis')]:
    s.line([(right(y-16,y),y-16),(685,y-16)]); lab(560,y-29,l1)
    s.line([(685,y+16),(right(y+16,y),y+16)]); lab(560,y+31,l2)
s.text(460,812,'Perubahan status dan pengeditan tercatat pada riwayat dan log aktivitas (REQ-22). Gig batal tidak dihapus.',13,fill='#555')
s.save('b4_dfd2',2400)
