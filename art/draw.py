#!/usr/bin/env python3
"""draw.py: writes the drawings beside it, pianola and roll, with dark ink for light pages (-light) and light ink for dark ones (-dark)."""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import math,random
class Pic:
    def __init__(s,seed): s.r=random.Random(seed); s.o=[]
    def noise(s,amp,scale):
        r=s.r; c=[(r.uniform(.5,1)/k,2*math.pi*k/scale*r.uniform(.8,1.2),r.uniform(0,6.3)) for k in (1,2,3.7)]
        return lambda t:amp*sum(a*math.sin(f*t+p) for a,f,p in c)
    def smooth(s,P,step=5):
        if len(P)==2: P=[P[0],((P[0][0]+P[1][0])/2,(P[0][1]+P[1][1])/2),P[1]]
        Q=[P[0]]+list(P)+[P[-1]]; out=[]
        for i in range(1,len(Q)-2):
            a,b,c,d=Q[i-1:i+3]; n=max(2,int(math.dist(b,c)/step))
            for j in range(n):
                t=j/n; out.append(tuple(.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t**3) for k in (0,1)))
        return out+[P[-1]]
    def poly(s,P,col,op=1,extra=''):
        s.o.append(f'<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in P)+f'Z" fill="{col}" fill-opacity="{op}" {extra}/>')

def motif(r,rows=11,bars=9):
    """a figure of a few notes, repeated with one small change each time"""
    cell=[(0,3,.10),(.17,5,.10),(.34,7,.10),(.51,5,.10),(.68,8,.10),(.85,5,.09)]; bass=[1,1,0,0,2,2,1,1,0,0]; out=[]
    for b in range(bars):
        if b and b%2==0:
            i=r.randrange(len(cell)); t,p,l=cell[i]; cell[i]=(t,max(3,min(rows-1,p+r.choice([-1,1]))),l)
        out+=[((b+t)/bars,p/(rows-1),l/bars) for t,p,l in cell if not(b>6 and r.random()<.35)]
        out.append((b/bars,bass[b]/(rows-1),.8/bars))
    return out

TH={'light':'#1d2129','dark':'#ece8df'}
class Hand(Pic):
    def __init__(s,ink,seed): super().__init__(seed); s.ink=ink
    def go(s,P,w=2.6,over=5,loose=1,op=1,press=None,smooth=True):
        """one movement of the hand: bowed, a little off, past the corner, heavy then light"""
        r=s.r; p=s.smooth(P,3) if smooth else P; T=sum(math.dist(a,b) for a,b in zip(p,p[1:])) or 1
        def ext(a,b,d): m=math.dist(a,b) or 1; return (a[0]+(a[0]-b[0])/m*d,a[1]+(a[1]-b[1])/m*d)
        if over: p=[ext(p[0],p[min(4,len(p)-1)],r.uniform(-.5,1)*over)]+p+[ext(p[-1],p[max(-5,-len(p))],r.uniform(-.3,1.3)*over)]
        bow=r.gauss(0,.009)*T*loose; bow=max(-5,min(5,bow)); ang=r.gauss(0,.006)*loose; ox,oy=r.gauss(0,.9)*loose,r.gauss(0,.9)*loose
        n1=s.noise(.9*loose,110); n2=s.noise(.28,17); pr=press or r.choice([(1.15,.9,.35),(.7,1.15,.45),(1.2,.75,.7),(.55,1,.9)]); nw=s.noise(.16,70)
        l=0;A=[];B=[]; mx,my=p[len(p)//2]
        for i,(x,y) in enumerate(p):
            if i: l+=math.dist(p[i-1],p[i])
            u=min(1,l/T); a=p[max(0,i-2)];b=p[min(len(p)-1,i+2)]; m=math.dist(a,b) or 1; nx,ny=-(b[1]-a[1])/m,(b[0]-a[0])/m
            d=bow*4*u*(1-u)+n1(l)+n2(l); q=x+nx*d+ox-(y-my)*ang; z=y+ny*d+oy+(x-mx)*ang
            k=pr[0]*(1-u)**2+2*pr[1]*u*(1-u)*1.5+pr[2]*u*u; h=w/2*k*(1+nw(l))*min(1,.25+l/5,.1+(T-l)/9+.12)
            A.append((q+nx*h,z+ny*h));B.append((q-nx*h,z-ny*h))
        s.poly(A+B[::-1],s.ink,op)
    def zig(s,left,right,n,w=1.1,op=.75):
        """shading in one zigzag; left(u), right(u): the two sides, u from 0 to 1"""
        P=[]
        for i in range(n):
            u=(i+s.r.uniform(-.25,.25))/(n-1); u=max(0,min(1,u)); e=s.r.uniform(0,.1)
            a,b=left(u),right(u); P+= [(a[0]+(b[0]-a[0])*e,a[1]+(b[1]-a[1])*e)] if i%2 else [(b[0]+(a[0]-b[0])*e,b[1]+(a[1]-b[1])*e)]
        Q=[P[0]]
        for a,b in zip(P,P[1:]): Q+=[((a[0]*2+b[0])/3+s.r.uniform(-1,1),(a[1]*2+b[1])/3+s.r.uniform(-1,1)),b]
        s.go(Q,w,0,.5,op,(1,1,.8))
    def dab(s,a,b,w,op=1): s.go([a,b],w,0,.35,op,(1.25,1.1,1.05))
    def out(s,name,box,title):
        x,y,w,h=box.split()
        f=f'''<defs><filter id="ink" filterUnits="userSpaceOnUse" x="{x}" y="{y}" width="{w}" height="{h}"><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="2" seed="3" result="g"/><feDisplacementMap in="SourceGraphic" in2="g" scale="2.3" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".09 .6" numOctaves="3" seed="8" result="p"/><feColorMatrix in="p" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -6 0 0 0 4.75" result="k"/><feComposite in="d" in2="k" operator="in"/></filter></defs>'''
        open(name,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" role="img"><title>{title}</title>{f}<g filter="url(#ink)">'+''.join(s.o)+'</g></svg>')
def inst(th,seed=4):
    s=Hand(TH[th],seed); ya,pi_=math.radians(30),math.radians(15)
    def P(x,y,z):
        x-=75; y-=62; z-=14; X=x*math.cos(ya)+z*math.sin(ya); Z=-x*math.sin(ya)+z*math.cos(ya); Y=y*math.cos(pi_)+Z*math.sin(pi_)*1; Z=Z*math.cos(pi_)-y*math.sin(pi_)
        k=560/(430+Z)*2.05; return (600+X*k,262-Y*k)
    G=lambda *q,**k:s.go([P(*a) for a in q],**k); T=128
    G((-3,T,-4),(76,T+1,-4),(154,T,-4),w=3.6,over=9); G((154,T,-4),(154,T,56),w=3,over=7); G((-3,T,-4),(-2,T,56),w=2.2); G((-2,T,56),(76,T,56),(154,T,56),w=1.9,over=6)
    G((-1,T-6,-3),(60,T-6,-3),(148,T-6,-3),w=1.3,over=2,op=.8)
    G((1,T-4,0),(1,100,0),(1,74,0),w=2.6); G((150,T-4,0),(150,100,0),(150,76,0),w=3.2); G((150,T-3,53),(150,60,53),(150,1,53),w=2.6)
    # key bed, cheeks
    G((-1,58,-27),(75,58,-27),(151,58,-27),w=3.8,over=6); G((0,66,-27),(75,66,-27),(150,66,-27),w=1.7,over=3); G((3,70,-3),(75,70,-3),(147,70,-3),w=1.5,over=2)
    for x,w in ((0,2.4),(150,3)): G((x,80,0),(x,77,-10),(x,70,-20),(x,65,-27),(x,58,-27.5),w=w,over=2)
    G((150,58,-27),(150,57,0),w=2.2,over=3)
    n=36
    for i in range(1,n):
        x=5+140*i/n
        if i%7 in (2,6) or s.r.random()<.72: G((x,67,-26),(x,69,-14 if i%7 not in (2,6) else -4),w=.9,over=1,loose=.5,op=.8)
    for i in range(n-1):
        if i%7 not in (2,6):
            x=5+140*(i+1)/n+s.r.uniform(-.35,.35); s.dab(P(x,71,-4),P(x+s.r.uniform(-.3,.3),69.5,-14.5+s.r.uniform(-1.3,1.3)),6.3*s.r.uniform(.88,1.12))
    # below
    for x in (4,146): G((x,57,-24),(x-1,30,-22),(x,2,-24),w=2.7); G((x+4.5,57,-24),(x+3.5,30,-22),(x+5,2,-24),w=1.6)
    G((3,46,0),(3,20,0),(3,1,0),w=1.6); G((150,56,0),(150,25,0),(150,0,0),w=2.5); G((8,1,0),(75,0,0),(150,0,0),w=2.4,over=6); G((150,0,0),(150,0,53),w=2.2,over=6)
    for x in (60,84): G((x,3,-3),(x-1,4,-13),(x+14,4,-13),(x+13,3,-3),w=2,over=1); G((x+3,4,-10),(x+11,4,-10),w=1)
    # the roll in its opening
    for a,b in (((46,T-10,0),(104,T-10,0)),((104,T-10,0),(104,77,0)),((46,T-10,0),(46,77,0))): G(a,b,w=1.8,over=5)
    for y,h in ((113,3.2),(82,2.8)):
        G((52,y+h,0),(98,y+h,0),w=1.8,over=1); G((52,y-h,0),(98,y-h,0),w=2.3,over=1)
        for x in (52,98): G((x,y+h+1.5,0),(x,y-h-1.5,0),w=3,over=1)
        G((48,y,0),(51,y,0),w=2.4,over=0); G((99,y,0),(102,y,0),w=2.4,over=0)
    G((57,109,0),(57,97,0),(57,86,0),w=1.3,over=1); G((93,109,0),(93,97,0),(93,86,0),w=1.3,over=1)
    for t,p,l in motif(s.r,bars=4):
        y=107-19*t; d=4 if p<.25 else s.r.choice([.5,1.2,2.2]); s.dab(P(61+28*p+s.r.uniform(-.4,.4),y,0),P(61+28*p,max(86,y-d),0),2.7*s.r.uniform(.8,1.2))
    # shading
    s.zig(lambda u:P(152,122-112*u,6),lambda u:P(150,119-112*u,49),46,1.2,.8)
    s.zig(lambda u:P(12+124*u,55,-4),lambda u:P(9+124*u,44-5*math.sin(3*u),0),62,1.1,.75)
    s.zig(lambda u:P(95.5+.5*u,109-22*u,0),lambda u:P(102.5,107-22*u,0),20,1,.65)
    s.zig(lambda u:P(4+150*u,-1,-4),lambda u:P(-6+146*u,-1,-19),48,1,.5)
    s.out(f'pianola-{th}.svg','326 58 568 440','A pianola')
def roll(th,seed=6):
    s=Hand(TH[th],seed); top,h=128,222; wave=lambda x:36*math.sin((x-60)/150)+5*math.sin(x/47); edge=lambda x,v:(x+(1-v)*-9,top+h*(1-v)+wave(x)*(1-.14*v)+(1-v)*7*math.sin(x/210))
    cx,rx,ry=985,79,23; yt,yb=top+wave(905)*.86+4,top+h+wave(905)+6
    for t,p,l in motif(s.r,bars=10):
        x=838-t*765; ln=l*770*(1 if p<.25 else s.r.choice([.3,.55,1,1.5])); v=.1+.8*p+s.r.gauss(0,.006); s.dab(edge(x,v),edge(x-ln,v),8.2*s.r.uniform(.85,1.15),min(1,.25+(x-60)/240))
    for v,w in ((1,2.8),(0,3.6)):
        s.go([edge(x,v) for x in range(300,910,30)],w,4,.8,press=(.5,1,1.1)); s.go([edge(x,v) for x in range(66,330,30)],w*.8,3,.8,press=(.1,.7,1))
    s.go([(cx-rx,yt-3),(cx-rx-2,(yt+yb)/2),(cx-rx+2,yb+2)],3,5); s.go([(cx+rx,yt),(cx+rx+3,(yt+yb)/2),(cx+rx-1,yb)],4,5)
    s.go([(cx-rx*math.cos(math.pi*i/10),yb+ry*math.sin(math.pi*i/10)+(i-5)*.6) for i in range(11)],3.8,7)
    n=3.7; s.go([(cx+rx*(1-.215*k/16)*math.cos(k/16*2*math.pi+math.pi)+s.r.gauss(0,.8),yt+ry*(1-.215*k/16)*math.sin(k/16*2*math.pi+math.pi)+s.r.gauss(0,.5)) for k in range(int(16*n))],2.3,2,.5)
    s.zig(lambda u:(cx+34+6*math.sin(5*u),yt+30+(yb-yt-26)*u),lambda u:(cx+rx-4,yt+10+(yb-yt-8)*u),40,1.4,.8)
    s.zig(lambda u:edge(846-10*u,.95-.9*u),lambda u:edge(900,.98-.93*u),38,1.3,.7)
    s.zig(lambda u:edge(520-26*u,.95-.9*u),lambda u:edge(585-30*u,.98-.93*u),34,1.2,.5)
    s.zig(lambda u:(cx-70+185*u,yb+ry+6-10*u),lambda u:(cx-40+185*u,yb+ry+17-10*u),30,1.1,.55)
    s.out(f'roll-{th}.svg','30 62 1080 360','A pianola roll, unrolling')
for th in TH: inst(th); roll(th)
