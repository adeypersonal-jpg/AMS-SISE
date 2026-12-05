# Perkakas kecil untuk menggambar diagram SVG. 1 satuan = 1/150 inci (jadi 1000 satuan = 6,7 inci lebar teks Word).
import math, subprocess, textwrap
FONT='DejaVu Sans'
BLUE='#2f5fa8'; PROC='#dbe5f5'; STORE='#eef1f5'; INK='#1b1b1b'; GREEN='#e3f1e3'; RED='#f6dede'; LANE='#f7f8fa'
def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
class Svg:
    def __init__(s,w,h): s.w,s.h,s.e=w,h,[]
    def add(s,x): s.e.append(x)
    def text(s,x,y,t,size=14,anchor='middle',bold=False,fill=INK,halo=False,italic=False,lh=1.22,valign='middle'):
        lines=t.split('\n') if isinstance(t,str) else t
        n=len(lines); y0=y-(n-1)*size*lh/2 if valign=='middle' else y
        st=f' stroke="white" stroke-width="5" stroke-linejoin="round" paint-order="stroke"' if halo else ''
        out=''.join(f'<tspan x="{x}" dy="{0 if i==0 else size*lh:.1f}">{esc(l)}</tspan>' for i,l in enumerate(lines))
        s.add(f'<text x="{x}" y="{y0+size*0.35:.1f}" font-family="{FONT}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{"bold" if bold else "normal"}" font-style="{"italic" if italic else "normal"}"{st}>{out}</text>')
    def rect(s,x,y,w,h,fill='white',stroke=INK,sw=1.5,rx=0,dash=False):
        d=' stroke-dasharray="7 5"' if dash else ''
        s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
    def circle(s,x,y,r,fill='white',stroke=INK,sw=1.5,dash=False):
        d=' stroke-dasharray="7 5"' if dash else ''
        s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
    def ellipse(s,x,y,rx,ry,fill='white',stroke=INK,sw=1.5):
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def poly(s,pts,fill='none',stroke=INK,sw=1.5,dash=False,close=False):
        d=' stroke-dasharray="7 5"' if dash else ''
        p=' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)
        s.add(f'<{"polygon" if close else "polyline"} points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
    def line(s,pts,dash=False,arrow=True,start=None,sw=1.6,color=INK,curve=False):
        """garis dengan kepala panah di ujung. curve=True: tiga titik -> kurva kuadrat."""
        d=''
        if curve and len(pts)==3: d=f'M{pts[0][0]:.1f},{pts[0][1]:.1f} Q{pts[1][0]:.1f},{pts[1][1]:.1f} {pts[2][0]:.1f},{pts[2][1]:.1f}'
        else: d='M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in pts)
        da=' stroke-dasharray="8 5"' if dash else ''
        me=' marker-end="url(#ar)"' if arrow=='filled' or arrow is True else (' marker-end="url(#ao)"' if arrow=='open' else '')
        ms=' marker-start="url(#ci)"' if start=='circle' else ''
        s.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}"{da}{me}{ms}/>')
    def actor(s,x,y,label,size=15):
        s.circle(x,y-38,13,'white'); 
        s.line([(x,y-25),(x,y+15)],arrow=False,sw=2); s.line([(x-24,y-12),(x+24,y-12)],arrow=False,sw=2)
        s.line([(x,y+15),(x-20,y+45)],arrow=False,sw=2); s.line([(x,y+15),(x+20,y+45)],arrow=False,sw=2)
        s.text(x,y+66,label,size,bold=True)
    def entity(s,x,y,w,h,label,size=15):
        s.rect(x-w/2,y-h/2,w,h,BLUE,INK,1.5); s.text(x,y,label,size,fill='white',bold=True)
    def proc(s,x,y,r,label,size=14,dash=False):
        s.circle(x,y,r,PROC,INK,1.6,dash); s.text(x,y,label,size)
    def store(s,x,y,w,h,idt,label,size=14,dash=False):
        x0=x-w/2;y0=y-h/2; da=' stroke-dasharray="7 5"' if dash else ''
        s.add(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{STORE}" stroke="none"/>')
        for yy in (y0,y0+h): s.add(f'<line x1="{x0}" y1="{yy}" x2="{x0+w}" y2="{yy}" stroke="{INK}" stroke-width="1.6"{da}/>')
        s.add(f'<line x1="{x0+46}" y1="{y0}" x2="{x0+46}" y2="{y0+h}" stroke="{INK}" stroke-width="1.6"{da}/>')
        s.text(x0+23,y,idt,size,bold=True); s.text(x0+56,y,label,size,anchor='start')
    def save(s,base,px=2400):
        defs=('<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#1b1b1b"/></marker>'
              '<marker id="ao" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10" fill="none" stroke="#1b1b1b" stroke-width="1.6"/></marker>'
              '<marker id="ci" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="8" markerHeight="8"><circle cx="5" cy="5" r="3.5" fill="white" stroke="#1b1b1b" stroke-width="1.5"/></marker></defs>')
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.w}" height="{s.h}" viewBox="0 0 {s.w} {s.h}">{defs}<rect width="{s.w}" height="{s.h}" fill="white"/>'+''.join(s.e)+'</svg>'
        open(base+'.svg','w',encoding='utf8').write(svg)
        subprocess.run(['rsvg-convert','-w',str(px),base+'.svg','-o',base+'.png'],check=True)
def on_circle(cx,cy,r,tx,ty):
    a=math.atan2(ty-cy,tx-cx); return (cx+r*math.cos(a),cy+r*math.sin(a))
