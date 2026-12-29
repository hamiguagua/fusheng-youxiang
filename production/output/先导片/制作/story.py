# coding: utf-8
import original as m
from original import *
ROOT=Path(__file__).resolve().parent
plate=s.Image.open('夜河与春野.png');room=s.Image.open('钟表铺.png')
sampler=s.SamplingOptions(s.FilterMode.kLinear)
def field(which):
    x=665*which
    c.drawImageRect(plate,s.Rect.MakeLTRB(x+2,1,x+663,1181),s.Rect.MakeWH(540,960),sampler)
def shop():
    c.drawImageRect(room,s.Rect.MakeWH(540,960),sampler)
def stroke(x1,y1,x2,y2,x3,y3,x4,y4,q,a=1,w=1):
    P=s.Path();P.moveTo(x1,y1);P.cubicTo(x2,y2,x3,y3,x4,y4);c.drawPath(P,paint(q,a,w))
def ripple(x,y,r,dy,q,a,w=1):
    ov(x,y,r,r*dy,q,a,w)
@lru_cache(None)
def typeface(f):
    return s.Typeface.MakeFromFile((os.environ.get('FUSHENG_FONT') or os.path.join(os.environ.get('FUSHENG_FONTS','C:/Windows/Fonts'),f+'.TTF')))
def label(txt,x,y,n,q='fff0c6',a=1,k=4,f='STKAITI',shade=True):
    ff=s.Font(typeface(f),float(n));ff.setSubpixel(True);ff.setHinting(s.FontHinting.kNone)
    ws=[ff.measureText(ch) for ch in txt]
    xx=x-.5*(sum(ws)+(len(ws)-1)*k)
    for w,ch in zip(ws,txt):
        if shade:c.drawString(ch,xx+1.2,y+1.6,ff,paint('070f1a',a*.7))
        c.drawString(ch,xx,y,ff,paint(q,a))
        xx+=w+k
def leaf(x,y,k,th,phase,lit=1):
    push(x,y,k,th);c.scale(.9+.07*sin(phase),.63+.36*cos(phase))
    a='ffc85d' if lit else 'f5df82'
    b='bc6524' if lit else '92bc39'
    path('M0 0 Q-1 -3 -21 -15 Q-21 -21 -16 -21 Q-13 -26 -9 -24 Q-5 -27 -2 -25 L0 -15 L2 -25 Q6 -27 9 -24 Q15 -26 16 -23 Q22 -21 21 -16 Q9 -11 0 0',grad(-16,-18,16,1,a,'f6ac30' if lit else 'c1dd49',b))
    for p in (-14,-8,-3,3,8,14):
        stroke(0,0,p*.3,-9,p*.5,-14,p,-22+abs(p)*.2,'ffeeb0',.55,.75)
    path('M0 0 Q2 10 5 13','fcd285',1,1.4)
    path('M-21 -16 Q-20 -23 -16 -21 Q-12 -26 -9 -24 Q-4 -28 -2 -25 M2 -25 Q12 -26 17 -22','fff1a4',.85,1.1)
    pop()
def leaves(t,n=20,warm=True,factor=1,drift=0):
    u=random.Random(330).uniform
    for j in range(n):
        d=u(.24,1.25)*factor;v=u(25,101);y=(u(0,1150)+v*t*d)%1180-150
        x=(u(0,880)+58*cos(t*1.56+j)+drift*t*d)%890-167
        leaf(x,y,d*.67,j*56+40*sin(.86*t+j)+43*t,t*3+j,warm)
def river(t):
    cam(270+2.5*cos(t),470+7*cos(t*.58),1.06-.008*min(t,6));field(0)
    rect(0,0,540,960,grad(0,0,0,960,('070c15',.11),('072237',.13),('0c1422',.26)))
    for x,y in [(145,223),(171,516),(375,517),(422,486),(509,485),(58,523)]:
        glow(x,y,45 if x!=145 else 121,'ffa652' if x!=145 else 'ffecc4',.22+.09*cos(4*t+x))
    for i in range(40):
        X=269+210*sin(i*919)+10*sin(t+i);Y=415+103*sin(i*733)+4*cos(t+i*123)
        glow(X,Y,3+i%4,'ffb548',.43*(.6+.4*sin(t*1.15+i*5.8)))
    for i in range(57):
        q=(i*.618033+t*.043)%1
        x=270+252*sin(i*3.1+t*.23);y=571+q*375
        ln(x,y,x+(4+12*q)*sin(t+i),y+.04,'ffda89',.33*(.5+.5*cos(t*3+i))*sin(pi*q),.52+q)
    pop()
def opening(t):
    river(t)
    rect(0,525,540,390,grad(0,530,0,884,('031325',0),('031325',.66),('031325',0)))
    for j in (0,1):
        b=E(1.0+j*1.17,1.81+j*1.17,t)*E(5.44,4.83,t)
        label(('谁在河那头，','喊我的小名？')[j],270,653+j*46+5*(1-b),26,'fff0ce',b,6)
    leaves(t,9,True,.72,-13)
    f=min(3.87,t);v=f/3.87
    y=100+669*v+30*sin(v*pi*4.25)
    x=330+84*sin(1.98*f-1.2)-142*v
    if t>=3.87:
        r=t-3.87;x+=r*8;y+=1.3*sin(r*5)
        for j in range(3):
            z=r-.145*j
            if z>0:
                rr=sqrt(z)*98
                ripple(x,y+5,rr,.216,'e8cc94',(.54-.095*j)*E(1.9,.13,z),1.22-.2*j)
                ripple(x,y+7,rr-1,.216,'060f18',.41*E(1.9,.13,z),1.6)
    leaf(x,y,1.04+v*.25,33+66*sin(3.27*f)+18*f,4.2*f if t<3.87 else 4.2*f+(pi*5-4.2*f)*E(3.87,4.18,t))
    dust(t,125,.54)
def bird(t,x,y,k,tilt=0,speed=1,mirror=1,alpha=1):
    # Faceted folded paper bird. The two wings rotate about separate hinges
    # in 3D local space, with perspective foreshortening on the near wing.
    push(x,y,k,tilt);c.scale(mirror,1)
    swing=.96*sin(5.15*t*speed)+.16*sin(10.3*t*speed)
    def project(p):
        x,y,z=p;f=490/(490-z);return x*f,(y+z*.205)*f
    def facet(verts,clr):
        pts=list(map(project,verts));poly(pts,clr,alpha);poly(pts+[pts[0]],'855f41',alpha*.65,.63)
    b=(-27,1,0);p=(22,-1,0);h=(9,15,1);tail=(-80,-32,0)
    def wing(side):
        ang=swing+.33+.12*side
        z=side*72*cos(ang);yy=-78*sin(ang)-18
        a=(-3,-11,side*2);tip=(-43,yy,z);q=(-17,yy*.7+1,z*.51)
        facet([b,tip,a],mix('ab815a','ffffe0',.59+.37*sin(ang*side)))
        facet([a,tip,p],mix('dab574','fff6db',.5+.41*cos(ang*1.2-side)))
        facet([p,tip,q],mix('9c6848','eed4a2',.46+.43*sin(ang*side)))
        ln(*project(tip),*project(a),'fff6d0',.82*alpha,1)
    wing(-1)
    facet([tail,b,h],'cf9851');facet([(-80,-32,0),(-18,-15,0),b],'f7dfaa')
    facet([p,(54,-40,0),(43,-42,0),h],'e5bd82')
    facet([(43,-42,0),(54,-40,0),(74,-28,0)],'fff7d7')
    facet([(54,-40,0),(74,-28,0),(51,-34,0)],'be8955')
    facet([(-29,0,0),(-3,-13,0),p,h],'fff0c8');facet([b,h,p],'d7a065')
    wing(1);pop()
def horse(t,x,y,k,r=0):
    push(x,y,k,r)
    # The rocker is a circular arc, rotating about its contact point.
    for j in (-1,1):
        push(j*60,-43,1,-j*9)
        rect(-9,-68,18,82,grad(-9,-35,9,-35,'73391f','b66a34','773e1e'),1,5)
        ln(6,-62,6,10,'efae62',.52,1.5);pop()
    path('M-81 -91 Q-127 -98 -117 -39 Q-103 -66 -85 -54 Q-100 -71 -70 -71',grad(-122,-66,-79,-80,'63331f','b27846'))
    outline='M-90 -88 Q-86 -119 -54 -120 L3 -115 Q33 -117 37 -155 Q41 -191 64 -203 L61 -223 L77 -211 Q95 -211 101 -196 L132 -166 Q140 -154 129 -143 Q120 -134 91 -151 Q88 -140 80 -117 Q89 -58 57 -52 L-9 -59 L-67 -50 Q-104 -57 -90 -88 Z'
    path(outline,grad(-94,-61,90,-189,'814324','d0803d','eba85e','ffe0a0'))
    path(outline,'663a25',1,2.3)
    c.save();c.clipPath(shape(outline),doAntiAlias=True)
    for j in range(34):
        y0=-30-5*j
        stroke(-92,y0,-27,y0-47,52,y0+25,144,y0-48,'894625',.25,.8)
    for j in range(12):ov(60,-106,j*3+3,j*6+4,'844021',.19,.8)
    pop()
    path('M68 -205 Q27 -212 14 -170 Q12 -145 -5 -131 L15 -130 L4 -110 Q52 -114 45 -158 Q48 -183 68 -205',grad(11,-170,59,-141,'4c2419','84391b','9c5221'))
    path('M-60 -123 Q-30 -115 0 -123 L16 -118 L6 -85 Q-10 -73 -56 -85 Z','8c2f1d')
    path('M-57 -121 L-52 -89 Q-27 -80 3 -88 L12 -119','fbd887',.9,2)
    ov(88,-187,4.7,5.4,'261819');ov(90,-189,1.35,1.3,'ffefba')
    path('M67 -204 Q89 -215 102 -194 L130 -167 M91 -152 Q90 -130 79 -116','fff2b7',.93,2.5)
    path('M117 -151 L124 -149 M112 -180 L96 -150','63371e',.84,1.7)
    for x0 in (-65,59):
        ov(x0,-80,8.4,8.4,'965023');ov(x0,-80,6,6,'f3b756');ov(x0+1,-81,3.8,4,'693822');ln(x0-2,-77,x0+2,-83,'f8c582',.88,1)
    path('M-136 -52 Q-130 -58 -120 -52 Q-12 6 122 -54 Q140 -60 139 -41 Q134 -33 111 -25 Q-13 30 -128 -31 Q-142 -37 -136 -52 Z',grad(-14,-24,-12,2,'f4b968','aa5428','693421'))
    path('M-135 -50 Q-128 -57 -120 -52 Q-12 6 122 -54 Q137 -59 139 -44','ffe2a0',.85,3)
    path('M-131 -42 Q-17 26 129 -44','67331e',.64,1.25)
    pop()
def toys(t):
    u=E(0,3.6,t)
    cam(271-5*u,565-39*u,1.17-.14*u)
    shop();rect(-50,-50,660,1080,'0c1623',.38)
    for i in range(25):
        glow(270+235*sin(i*63),417+240*cos(i*54),15+17*sin(i)**2,'ec832a',.20+.1*sin(t*3+i))
    glow(77,421,227,'ff940a',.49)
    rect(-40,641,660,400,grad(0,636,0,940,'6b3c27','271c1d','0a111c'))
    for i in range(58):
        yy=647+(i*53)%273
        ln(-57,yy,635,yy+sin(i*9.5)*7,'f3a554',.11*abs(cos(i)),.5+i%2)
    ln(-50,641,680,641,'e5a259',.61,2)
    ov(285,713,198,21,'130d13',.56);ov(280,709,126,9,'1a1215',.86)
    th=19*sin(t*4.06-.61)*exp(-t*.26)
    horse(t,263-5.28*th,706+1.1*cos(t*8),1.23,th)
    glow(76,551,173,'ff9840',.23);dust(t,125,.54);pop()
