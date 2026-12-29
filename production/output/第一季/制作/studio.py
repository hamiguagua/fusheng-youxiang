# 《浮生有相》第一季。使用 540 × 960 的分镜坐标，双倍采样到手机高清成片。
import sys,os,time
from pathlib import Path
base=Path(__file__).resolve().parent
prev=base.parents[1]/'先导片'/'制作'
sys.path.insert(0,str(prev))
from preview import *
os.chdir(base)
from finish import Finish as OldFinish
epnames=['纸上身','一身轻重','恰逢春']
season=['初见人间','男子汉','生而有光']
titles=['第一声','报喜','小名']
dur=[72,64,64]
blurb=['门外的手，早就写满了纸。','她也有一个好消息。','她笑了，大家就这样叫她。']
poster=[0,0,0]
bg=[s.Image.open(str(base/(k+'.png'))) for k in ('产房外','梁家院','朝南的窗')]
label=M.label;stroke=M.stroke;leaf=M.leaf;paperbird=M.bird
def raw(id):
    c.drawImageRect(bg[id],s.Rect.MakeWH(540,960),s.SamplingOptions(s.FilterMode.kLinear))
def tint(q,a):rect(-1100,-1200,3000,4200,q,a)
def vignette(a=.63,top=True):
    rect(-10,-10,560,991,grad(0,-15,0,962,('030b18',a if top else 0),('091321',0),('0b0d18',0),('06121a',a)))
def flash(t,u,d):return exp(-((t-u)/d)**2)
def board(t,e,zone=.0):
    raw(e)
    if e==0:
        glow(270,190,113,'ff6b26',.33+.11*sin(t*2.4))
        glow(272,606,69,'ffb562',.12+.04*cos(t*5))
        c.save();c.clipRect(s.Rect.MakeLTRB(2,38,130,500))
        rain(t,530,.7)
        for i in range(53):
            x=3+(i*51.4)%103;y=((237*i+t*(17+7*(i%5)))%541)
            ln(x,y,x,y+13,'c5e5ec',.25,1);ov(x,y+14,1.2,2.3,'9dcae8',.31)
        pop()
        rect(228,209,83,32,'281912',1,1.8)
        rect(230,211,79,28,'754126',1,1)
        rect(231,212,77,26,'291813')
        label('产房',270,232,18,'f1cd99',.96,5)
        if zone>0:
            c.save()
            for x in [183,286]:
                c.save();c.clipRect(s.Rect.MakeXYWH(x,284,76,153))
                x0=118+(t*52)%330
                ov(x0,364,24,38,'40201d',zone*.55);ov(x0+6,447,52,71,'462d25',zone*.45)
                pop()
            pop()
        tint('061528',.094)
    elif e==1:
        for x in [101,437]: glow(x,270,91,'ff601a',.26+.09*sin(3.27*t+x))
        glow(291,448,133,'ffab40',.32+sin(t*3)*.05)
        glow(269,578,159,'ffa035',.16+sin(t*1.8)*.04)
        if zone>0:tint('090f1f',.14*zone)
    else:
        c.save();c.clipRect(s.Rect.MakeLTRB(144,157,404,481))
        for j in range(10):
            x=171+((j*125-t*(23+j*3))%275)
            y=214+((j*49+t*23)%250)
            leaf(x,y,.19+j%3*.05,30*t+54*j,t*3+j,False)
        for i in range(23):
            ln(170+(i*37)%209,452+i%19,173+(i*37)%209+8*sin(t*3+i),452+i%19,'fffecc',.44+.42*cos(t*3+i*17),.93)
        pop()
        glow(38,465,101,'ffad37',.4+.16*sin(t*4.8))
        glow(280+15*sin(t),275,367,'fff6ba',.15+.04*sin(t))
        for i in range(37):
            x=(i*271)%616-45+9*cos(t*1.5+i)
            y=498+(i*33)%114+7*sin(t+i*14)
            push(x,y,1,-42+9*sin(t+i));ov(0,0,6+(i%5),3,'ffe692',.11+.07*sin(t*2+i));pop()
        tint('74371b',.085)
def call(line,t,start,dur=3.4,yy=800,shade=True):
    a=E(start,start+.46,t)*E(start+dur,start+dur-.48,t)
    if a<.01:return
    if shade:
        rect(-10,yy-130,560,218,grad(0,yy-130,0,yy+88,('12131e',0),('0d1421',.72),('0b111b',0)),a)
    label(line,270,yy+4*(1-a),25,'fff1d1',a,3,'STKAITI')
def showTitle(t,e,y=798):
    p=E(.44,1.39,t)*E(4.83,4.0,t)
    if p<.006:return
    rect(-20,y-259,600,550,grad(0,y-257,0,y+143,('020916',0),('061323',.66),('040e1b',.84)),p)
    label(epnames[e]+'  ·  第一季',270,y-95,16,'edd7a9',p,4,'STSONG')
    title(titles[e],270,y+7-9*p,82,p)
    label('第一集',270,y+47,15,'fbd5a1',p,7,'STKAITI')
def title(q,x,y,size,a=1):
    for j,ch in enumerate(q):
        xx=x+(j-(len(q)-1)*.5)*(size*.96)
        push(xx,y+3*sin(3.4*j),1,2.6*sin(4*j)-2)
        label(ch,.5,1.9,size,'784323',a,0,'STXINGKA')
        label(ch,0,0,size,'ffe4ad',a,0,'STXINGKA',False);pop()
def endcard(t,e):
    board(t,e)
    tint('040d18',.85 if e<2 else .77)
    dust(t,118,.72)
    a=E(.01,.56,t)
    label('浮生有相',270,319,19,'ffdf9c',a,9,'STKAITI')
    title(titles[e],270,477,98,a)
    ln(204,539,259,539,'eac293',.68*a,.76);ln(281,539,336,539,'eac293',.68*a,.76)
    poly([(270,535),(274,539),(270,543),(266,539)],'f8c77f',a)
    label(epnames[e]+'  ·  第一季',270,595,22,'fbe8c3',a,2)
    label(season[e]+'   第一集',270,638,17,'ecd8ac',a,3,'STSONG')
def sw(t,x,y,k,theta):
    push(x,y,k,theta)
    path('M-67 -25 Q-94 -69 -62 -95 Q-14 -118 22 -80 L67 -42 Q95 -11 67 23 Q42 43 -17 46 Q-55 40 -67 -25','32191b',.72)
    pop()
def jointEye(k,x,y,bl,dx,dy,sm,side):
    push(x,y,k);c.scale(side,1)
    path('M-17 -24 Q-4 -30 16 -22 Q-4 -26 -15 -21','622c20',.82)
    if sm>.68:
        stroke(-17,2,-7,-10,7,-10,18,2,'462126',1,2.64);pop();return
    if bl>.06:
        push();c.scale(1,bl)
        st='M-18 1 C-15 -14 7 -21 18 -1 Q8 16 -6 11 Q-15 8 -18 1Z'
        path(st,grad(0,-11,0,10,'bb7154','ffe6b0','ffe0b2'))
        c.save();c.clipPath(shape(st),doAntiAlias=True)
        u=-1.77+side*dx
        ov(u,dy,13.7,15,'28161b');ov(u,dy+3,10,11,grad(0,-6,0,12,'472123','964821','d48740'))
        ov(u,dy-1,8.7,10.5,'191421')
        ov(u+4*side,dy-5,3.1,3.4,'fff5cb');ov(u-5*side,dy+3,1.3,1.3,'ffc569')
        pop();pop()
    arc=-18*bl+8*(1-bl)
    stroke(-18,1,-13,arc,12,arc,19,-1,'4b2122',1,2.4)
    ln(16,-3*bl,21,-5*bl,'461d1d',1,1.7)
    if bl>.5:stroke(-10,11,-7,14,4,14,13,8,'aa4c35',.62,1)
    pop()
def baby(t,x,y,k,emotion=0,cry=0,blink=.9,gaze=0,twist=0,boy=False):
    # The two halves of the folded swaddle overlap below the chin.
    push(x,y+1.6*cos(3.21*t),k,twist)
    cloth=('453036','924135','c85f3f') if not boy else ('112335','30616c','629192')
    wrap=grad(-134,42,141,110,*cloth)
    ov(3,98,160,246,'331a1b',.44)
    path('M-140 98 Q-185 -89 -60 -124 C118 -171 165 -31 143 101 L131 219 C112 372 -110 370 -134 213Z',wrap)
    for j in range(23):
        u=pi*2*j/23;ov(135*cos(u),88+204*sin(u),2,2,'f4bd7b',.49)
    ov(0,-1,137,134,grad(-72,-110,115,69,'9c6b47','fff0c2','dcad72'))
    push(sin(t*.95)*2,3+2*cos(t*3.7+1)+cry*3*sin(t*11),1,4*sin(t*1.4)+2*cry*sin(t*12))
    for side in (-1,1):
        ov(side*99,11,18,21,'dc875c');ov(side*100,12,9,13,'b4513a')
    face='M-103 3 C-117 -57 -79 -116 0 -113 C78 -114 114 -63 103 4 Q119 53 67 84 Q4 120 -68 85 Q-117 62 -103 3 Z'
    path(face,grad(-86,-83,76,96,'c37650','ffc084','f6ae75','d08253'))
    path(face,'733b27',.77,1.5)
    glow(-28,3,127,'fff1b5',.33)
    path('M-101 0 Q-107 -116 -3 -115 Q91 -117 105 -28 Q73 -78 28 -77 Q41 -67 50 -51 Q8 -79 -9 -74 Q-31 -56 -66 -61 Q-47 -68 -45 -83 Q-95 -64 -101 0',grad(-55,-90,21,-16,'201623','412127','70362b'))
    for i in range(10):
        stroke(-17+3*i,-98,-38+i*6,-82,-21+i*6,-76,-19+i*6,-66+9*sin(i),'502820',.74,1.14)
    path('M-12 -69 C-4 -61 4 -38 21 -57 C6 -43 -2 -77 -16 -80','442020')
    for side in (-1,1):
        glow(side*66,34,37,'e0482e',.34+emotion*.14)
        for j in range(4):ln(side*(55+6*j),33+j%2*2,side*(52+6*j),39+j%2*2,'cd6046',.64,.97)
        jointEye(1.04,side*44,9,blink*(1-.91*emotion)*(1-min(1,2.2*cry)),gaze,0,emotion,side)
    path('M-1 22 Q-6 30 1 30 L6 29','b64f30',.79,1.36);ov(-1,20,2.9,1.8,'ffdf9d')
    q=s.Path();u=10+12*emotion+4*cry
    q.moveTo(-u,54-7*emotion);q.quadTo(0,52+12*emotion-18*cry,u,54-7*emotion);q.cubicTo(u-1,60+29*cry+14*emotion,-u+1,60+29*cry+14*emotion,-u,54-7*emotion)
    c.drawPath(q,paint('70242a'));c.drawPath(q,paint('802720',1,1.33))
    if cry+emotion>.15:
        c.save();c.clipPath(q,doAntiAlias=True)
        ov(0,65+cry*10,14,7,'e87c67');pop()
    else:ln(-3,62,4,62,'ffdfa3',.78,1.8)
    if not boy:ov(68,28,1,1,'b45e46',.74)
    pop()
    path('M-139 54 Q-42 143 131 188 L115 257 Q-5 247 -138 120Z',grad(-72,90,-21,204,'f4dea4','e3bb83','aa744d'))
    path('M138 60 Q34 130 -135 212 Q-123 308 -52 324 Q139 379 144 156Z',wrap)
    path('M141 64 Q61 126 -134 208 L-130 229 Q47 155 143 82 Z',grad(-77,212,116,70,'ac794f','ffe3a1'))
    for i in range(19):
        push(-112+i*13.7,220-i*6.61,1,-24)
        ov(0,0,1.56,1.56,'8c4925',.88);pop()
    for i in range(27):
        u=112*sin(7*i);v=231+53*cos(i*1.75)
        if v<194-u*.36:continue
        ov(u,v,2,2,'ebc588',.52)
        for j in range(4):ov(u+4*cos(j*1.57),v+4*sin(j*1.57),1.4,1.5,'ecc78d',.47)
    pop()
def cradle(t,bob=0,boy=False,mood=0,gaze=0):
    th=2.12*sin(t*2.49)*bob
    push(270-1.9*th,831,1,th)
    ov(0,-23,220,17,'301213',.45)
    for j in [-1,1]:
        push();c.scale(j,1)
        rect(116,-224,28,180,grad(117,-140,147,-140,'552619','da9045','7f3c23'),1,7)
        pop()
    path('M-206 -94 Q-231 -105 -217 -69 Q-120 -6 0 -7 Q146 -12 218 -75 Q220 -103 207 -96 Q45 2 -206 -94',grad(0,-99,0,-7,'6d2c1c','dc8b42','6f2a17'))
    path('M-208 -94 Q0 20 206 -96','ffc66d',.94,2.3)
    path('M-211 -300 Q-183 -452 0 -460 Q197 -449 214 -304 L181 -138 L-179 -138Z',grad(-211,-284,195,-253,'904728','ffcc74','8c441f'))
    ov(0,-287,211,144,grad(0,-443,0,-147,'e7954d','61311e','281721'))
    ov(0,-295,190,133,grad(-90,-387,135,-184,'deb783','fff0cf','ceac77'))
    c.save();c.clipRect(s.Rect.MakeLTRB(-229,-466,226,-170));baby(t,0,-320,.78,mood,0,1-.93*flash(t%3.47,1.29,.102),gaze,0,boy);pop()
    path('M-230 -269 Q-26 -194 230 -269 L197 -111 Q0 -46 -193 -111Z',grad(-232,-239,223,-89,'56211b','d88239','9a4726','5c281a'))
    for j in range(18):
        x=-198+j*23.4;y=-253+36*(1-(x/218)**2)
        ln(x,y,x*.89,y+134,'572618',.83,1.3)
        ln(x+3,y,x*.89+2,y+134,'edb358',.77,1.2)
    path('M-219 -139 Q0 -71 220 -139 L208 -100 Q0 -30 -209 -100Z','76341d')
    path('M-235 -290 Q0 -208 235 -290 L230 -252 Q0 -173 -228 -252Z',grad(0,-278,0,-215,'5b2118','dc9241','722f20'))
    path('M-235 -290 Q0 -208 235 -290 M-208 -130 Q0 -66 209 -130','ffbc5a',.85,2.61)
    for j in (-1,1):
        ov(j*210,-274,25,25,'572018');ov(j*210,-277,20,20,'965029');ov(j*216,-286,7,4,'eca659')
    pop()
