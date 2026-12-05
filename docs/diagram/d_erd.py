from svgkit import *
s=Svg(1000,620)
RH=21
def table(x,y,w,name,cols):
    h=30+RH*len(cols)
    s.rect(x,y,w,h,'white',INK,1.6)
    s.rect(x,y,w,30,BLUE,INK,1.6); s.text(x+w/2,y+15,name,14,fill='white',bold=True)
    for i,(k,c,t) in enumerate(cols):
        yy=y+30+RH*i+RH/2
        if i%2==1: s.rect(x+1,y+30+RH*i,w-2,RH,'#f4f6fa','none',0)
        s.text(x+8,yy,k,10.5,anchor='start',bold=True,fill='#9a3b00' if k=='FK' else INK)
        s.text(x+40,yy,c,11.5,anchor='start')
        s.text(x+w-8,yy,t,10.5,anchor='end',fill='#555')
    return h
table(30,40,270,'permintaan',[('PK','id','INT'),('UQ','kode','RQ-xxxxxx'),('','nama','VARCHAR'),('','hp','VARCHAR'),('','jenis','VARCHAR'),('','keluhan','VARCHAR'),('','status','ENUM'),('','dibuat','DATETIME')])
table(380,40,270,'gig',[('PK','id','INT'),('UQ','kode','SV-xxxxxx'),('FK','permintaan_id','INT, UQ'),('','nama','VARCHAR'),('','hp','VARCHAR'),('','jenis','VARCHAR'),('','keluhan','VARCHAR'),('','tgl_req','DATETIME'),('','tgl_masuk','DATETIME'),('','status','ENUM'),('','kondisi','VARCHAR'),('','riwayat','VARCHAR'),('','diag','VARCHAR'),('','solusi','VARCHAR'),('','spare','VARCHAR'),('','upah','INT'),('','biaya','INT'),('','est_pick','VARCHAR'),('','garansi','VARCHAR'),('','metode','ENUM Cash/Transfer'),('','lunas','TINYINT'),('','batal_alasan','VARCHAR'),('','diubah','DATETIME')])
table(730,40,250,'gig_riwayat',[('PK','id','INT'),('FK','gig_id','INT'),('','status','VARCHAR'),('','waktu','DATETIME')])
table(730,200,250,'pengguna',[('PK','id','INT'),('UQ','username','VARCHAR'),('','pin_hash','VARCHAR'),('','dibuat','DATETIME')])
table(730,380,250,'log_aktivitas',[('PK','id','BIGINT'),('','waktu','DATETIME'),('','aktor','VARCHAR'),('','aksi','TEXT')])
table(30,300,270,'percobaan',[('PK','id','BIGINT'),('','kunci','VARCHAR'),('','waktu','DATETIME')])
# relasi permintaan 1 - 0..1 gig
s.line([(300,110),(380,110)],arrow=False,sw=1.8)
s.text(312,98,'1',12,bold=True,halo=True); s.text(366,98,'0..1',11.5,bold=True,halo=True,anchor='end')
s.text(340,128,'menjadi',10.5,halo=True,italic=True)
# gig 1 - N riwayat
s.line([(650,110),(730,110)],arrow=False,sw=1.8)
s.text(662,98,'1',12,bold=True,halo=True); s.text(716,98,'N',12,bold=True,halo=True,anchor='end')
s.text(690,128,'mencatat',10.5,halo=True,italic=True)
# pengguna - log (logis)
s.line([(855,314),(855,380)],dash=True,arrow=False,sw=1.5)
s.text(845,347,'aktor (nama pengguna)',10.5,anchor='end',halo=True,italic=True)
s.text(30,555,'Catatan:',12,anchor='start',bold=True)
s.text(30,575,'Pembayaran (Data_transaksi, D3) disimpan pada kolom metode dan lunas di tabel gig; nominal dihitung dari upah, biaya, dan sparepart.',11.5,anchor='start')
s.text(30,593,'percobaan dipakai untuk pembatasan laju (REQ-7, REQ-32). Waktu disimpan dalam UTC. Gig dan permintaan tidak pernah dihapus.',11.5,anchor='start')
s.text(30,611,'Hubungan log_aktivitas dengan pengguna bersifat logis (nama pengguna), bukan kunci asing.',11.5,anchor='start')
s.save('b4_erd',2400)
