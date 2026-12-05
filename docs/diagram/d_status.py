from svgkit import *
s=Svg(1000,560)
def st(x,y,t,w=132,h=50,fill='#eaf1fb'):
    s.rect(x-w/2,y-h/2,w,h,fill,INK,1.6,rx=14); s.text(x,y,t,13)
def dot(x,y): s.circle(x,y,8,INK,INK)
def end(x,y): s.circle(x,y,11,'white',INK,1.6); s.circle(x,y,6,INK,INK)
s.text(30,30,'Status Permintaan',15,anchor='start',bold=True)
dot(60,90); st(180,90,'Baru'); st(430,90,'Jadi gig'); st(180,170,'Tidak dilanjutkan',w=160,fill='#f3e3e3')
s.line([(68,90),(114,90)]); s.line([(246,90),(364,90)]); s.text(305,76,'dijadikan gig',11.5,halo=True)
s.line([(180,115),(180,145)]); s.text(196,130,'tidak diteruskan',11.5,anchor='start',halo=True)
end(380,170); s.line([(260,170),(369,170)])
s.text(520,90,'Permintaan tidak dihapus (REQ-11)',12,anchor='start',fill='#555')
s.line([(430,115),(430,225),(100,225),(100,302)],dash=True); s.text(270,212,'gig dibuat saat barang masuk',11.5,halo=True)
s.text(130,265,'Status Gig',15,anchor='start',bold=True)
names=['Barang Masuk','Pengecekan','Menunggu\nPersetujuan','Sedang\nDiperbaiki','Selesai','Sudah\nDiambil']
xs=[100,255,410,565,720,875]; GY=330
for x,n in zip(xs,names): st(x,GY,n,w=128,h=56)
for a,b in zip(xs[:-1],xs[1:]): s.line([(a+64,GY),(b-64,GY)])
labs=['periksa','kirim estimasi','pelanggan setuju','selesai diperbaiki','barang diambil']
for (a,b),l in zip(zip(xs[:-1],xs[1:]),labs): s.text((a+b)/2,GY-38,l,11,halo=True)
st(490,490,'Batal',w=150,fill='#f6dede')
for x in xs[:-1]: s.line([(x,GY+28),(x,GY+75),(490,GY+75) if False else (x,GY+75)],arrow=False,sw=1.4)
s.poly([(xs[0],GY+75),(xs[4],GY+75)],stroke=INK,sw=1.4)
s.line([(490,GY+75),(490,465)])
s.text(640,GY+95,'dibatalkan teknisi (alasan wajib)',11.5,halo=True,anchor='start')
end(875,400); s.line([(875,GY+28),(875,389)])
end(700,490); s.line([(565,490),(689,490)])
s.text(30,545,'Batal dapat terjadi dari tahap mana pun sebelum Sudah Diambil dan tidak menghapus data (REQ-23, REQ-24).',11.5,anchor='start',fill='#555')
# hubungan permintaan -> gig
s.line([(540,90),(540,60)],arrow=False,sw=0)
s.save('b4_status',2400)
