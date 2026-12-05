from svgkit import *
s=Svg(1000,580)
cx,cy,R=500,290,140
s.circle(cx,cy,R,PROC,INK,1.8); s.text(cx,cy,'0\nSistem Informasi\nServis Elektronik\n(SISE)',16,bold=True)
# Pelanggan (kiri)
s.entity(105,cy,150,220,'Pelanggan')
def hx(y,side): 
    dy=y-cy; dx=math.sqrt(R*R-dy*dy); return cx+side*dx
L=[(215,'in','Data_keluhan'),(255,'out','Kode_permintaan'),(325,'in','Data_cek_status'),(365,'out','Info_status_servis')]
for y,d,l in L:
    xe=180; xc=hx(y,-1)
    pts=[(xe,y),(xc,y)] if d=='in' else [(xc,y),(xe,y)]
    s.line(pts); s.text((xe+xc)/2,y-12,l,13.5,halo=True)
# Teknisi (kanan)
s.entity(895,cy,150,330,'Teknisi / Pemilik')
Rr=[(160,'in','Data_login',False),(195,'in','Keputusan_permintaan',False),(230,'in','Data_servis',False),(265,'in','Data_pembayaran',False),(300,'in','Data_sparepart (opsional)',True),
    (345,'out','Daftar_permintaan',False),(385,'out','Daftar_gig',False),(425,'out','Laporan_pdf',False)]
for y,d,l,dash in Rr:
    xe=820; xc=hx(y,1)
    pts=[(xe,y),(xc,y)] if d=='in' else [(xc,y),(xe,y)]
    s.line(pts,dash=dash); s.text((xe+xc)/2,y-9,l,12.5,halo=True)
s.text(500,545,'Tanda panah: aliran data. Garis putus-putus: opsional (TBD-3). Komunikasi WhatsApp lewat tautan wa.me, di luar sistem.',12.5,fill='#555')
s.save('b4_konteks',2000)
