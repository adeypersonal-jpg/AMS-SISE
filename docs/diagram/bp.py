from svgkit import *
def lanes(s,defs,x0=20,x1=1000):
    for (y0,y1,name) in defs:
        s.rect(x0,y0,x1-x0,y1-y0,'white',INK,1.5)
        s.rect(x0,y0,34,y1-y0,'#e6ebf3',INK,1.5)
        cx,cy=x0+17,(y0+y1)/2
        s.add(f'<text transform="translate({cx},{cy}) rotate(-90)" font-family="{FONT}" font-size="14" font-weight="bold" text-anchor="middle" dominant-baseline="middle" fill="{INK}">{esc(name)}</text>')
def task(s,x,y,t,w=128,h=66,fill='#eaf1fb',dash=False):
    s.rect(x-w/2,y-h/2,w,h,fill,INK,1.5,rx=9,dash=dash); s.text(x,y,t,11.5)
def gw(s,x,y,t='X',r=30):
    s.poly([(x,y-r),(x+r,y),(x,y+r),(x-r,y)],'#fff6d6',INK,1.5,close=True); s.text(x,y,t,16,bold=True)
    return
def ev(s,x,y,kind,label=None,r=14,ly=None):
    if kind=='start': s.circle(x,y,r,'#e3f1e3',INK,1.8)
    elif kind=='end': s.circle(x,y,r,'#f6dede',INK,4)
    elif kind=='link': s.circle(x,y,r,'white',INK,1.8); s.circle(x,y,r-4,'white',INK,1.2)
    if label: s.text(x,y+r+14 if ly is None else ly,label,11,halo=True)
def seq(s,pts,label=None,lp=None): 
    s.line(pts)
    if label: s.text(lp[0],lp[1],label,11,halo=True,bold=True)
def msg(s,pts): s.line(pts,dash=True,arrow='open',start='circle')
