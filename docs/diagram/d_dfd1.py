from svgkit import *
s=Svg(1040,770)
def lab(x,y,t,a='middle',sz=12): s.text(x,y,t,sz,anchor=a,halo=True)
s.entity(60,350,100,500,'Pelanggan',14)
s.entity(935,300,120,260,'Teknisi /\nPemilik',14)
R=58
s.proc(290,150,R,'1.0\nTerima\nKeluhan Online',12.5)
s.proc(290,560,R,'4.0\nCek Status\nServis',12.5)
s.proc(560,330,90,'2.0\nKelola Permintaan\ndan Gig',14)
s.proc(730,540,R,'5.0\nBuat Laporan\nPDF',12.5)
s.proc(880,540,R,'3.0\nCatat\nPembayaran',12.5)
s.store(560,60,220,36,'D1','Data_permintaan',12.5)
s.store(560,640,220,36,'D2','Data_servis',12.5)
s.store(805,650,180,36,'D3','Data_transaksi',12.5)
# Pelanggan
s.line([(110,130),(236,130)]); lab(173,117,'Data_keluhan')
s.line([(236,172),(110,172)]); lab(173,187,'Kode_permintaan')
s.line([(110,540),(236,540)]); lab(173,527,'Data_cek_status')
s.line([(236,582),(110,582)]); lab(173,597,'Info_status_servis')
# 1.0 -> D1
s.line([(338,118),(450,62)]); lab(392,72,'Data_permintaan','end',11.5)
# 2.0 <-> D1
s.line([(520,78),(520,247)][::-1][::-1][::-1][::-1]) if False else None
s.line([(520,78),(520,247)]); lab(510,160,'Data_permintaan','end',11.5)
s.line([(600,250),(600,78)]); lab(610,160,'Status_permintaan','start',11.5)
# 2.0 <-> D2
s.line([(520,411),(520,622)]); lab(510,450,'Data_servis','end',11.5)
s.line([(600,622),(600,411)]); lab(610,450,'Data_servis','start',11.5)
# Teknisi <-> 2.0
s.line([(875,270),(627,270)]); lab(750,257,'Keputusan_permintaan')
s.line([(875,300),(645,300)]); lab(750,287,'Data_servis')
s.line([(650,345),(875,345)]); lab(750,332,'Daftar_permintaan')
s.line([(635,380),(875,380)]); lab(750,367,'Daftar_gig')
# 5.0 -> Teknisi, Teknisi -> 3.0
s.line([(772,505),(880,432)]); lab(775,470,'Laporan_pdf','end')
s.line([(905,432),(905,486)]); lab(915,462,'Data_pembayaran','start')
# 3.0 <-> D3 <- ... 
s.line([(870,595),(855,632)]); s.line([(755,632),(748,594)])
s.line([(650,622),(692,583)])
s.line([(610,658),(610,700),(945,700),(945,540),(938,540)])
lab(780,716,'Data_servis')
s.line([(450,642),(340,598)]); lab(380,640,'Data_servis','middle',11.5)
s.text(520,745,'D3 disimpan secara fisik sebagai kolom pembayaran pada tabel gig (lihat ERD). 4.0 juga membaca D1 untuk kode RQ- (REQ-34).',11.5,fill='#555')
s.text(520,762,'6.0 Kelola Sparepart bersifat opsional (TBD-3) dan tidak digambar.',11.5,fill='#555')
s.save('b4_dfd1',2400)
