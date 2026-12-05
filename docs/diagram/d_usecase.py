from svgkit import *
s=Svg(1000,850)
s.rect(215,30,570,770,'#fcfcfd',INK,1.8,rx=10)
s.text(500,55,'Sistem Informasi Servis Elektronik (SISE)',16,bold=True)
LX,RX=365,635; RXr=125
left=[(190,'UC-01\nKirim keluhan online',False),(320,'UC-02\nLihat kode & chat\nteknisi via WhatsApp',False),(450,'UC-03\nCek status servis',False)]
right=[(110,'UC-04\nLogin panel',False),(190,'UC-05\nKelola permintaan masuk',False),(270,'UC-06\nCatat penerimaan\n& buat gig',False),
 (350,'UC-07\nPengecekan, estimasi\n& persetujuan',False),(430,'UC-08\nPerbaikan & ubah status',False),(510,'UC-09\nBatalkan gig',False),
 (590,'UC-10\nCatat pembayaran',False),(670,'UC-11\nBuat & kirim laporan PDF',False),(742,'UC-12\nKelola sparepart (opsional)',True)]
# aktor
ay=420
s.actor(95,ay,'Pelanggan')
s.actor(905,ay,'Teknisi /\nPemilik')
for y,t,d in left:
    s.line([(115,ay-5),(LX-RXr+2,y)],arrow=False,sw=1.3)
for y,t,d in right:
    s.line([(885,ay-5),(RX+RXr-2,y)],arrow=False,sw=1.3,dash=d)
for y,t,d in left:
    s.ellipse(LX,y,RXr,45,'#eaf1fb')
    s.text(LX,y,t,13)
for y,t,d in right:
    ry=30 if y!=742 else 24
    s.ellipse(RX,y,RXr,ry if len(t.split('\n'))<3 else 38,'#f3f3f3' if d else '#eaf1fb')
    s.text(RX,y,t,12.5)
# extend: UC-09 -> UC-08
s.line([(RX-60,510-28),(RX-60,430+30)],dash=True,arrow='open')
s.text(RX-50,470,'«extend»',11.5,anchor='start',halo=True,italic=True)
s.text(500,828,'Semua use case Teknisi (UC-05 sampai UC-12) hanya dapat dilakukan setelah UC-04. Garis putus-putus: opsional.',12,fill='#555')
s.save('b4_usecase',2000)
