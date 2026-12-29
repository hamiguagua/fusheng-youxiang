# 统一的窗光、字幕与演职卡
titles=['名字','香火','一样的红鸡蛋']
dur=[64,68,64]
blurb=['她笑的时候，谁也没出声。','那一笔墨，还没有干。','她挑了两颗一样大的。']
shots=[
 [1.96,5.9,9.74,13.9,16.9,19.41,23.4,26.6,29.4,31.86,34.7,37.9,41.27,43.7,46.8,48.8,52.18,55.49,58.35,62],
 [1.3,5.9,9.8,12.9,16,18.2,21.4,24.85,29.54,31.73,36.97,39.7,42.83,45.26,48.12,52.6,55.8,58.6,62.44,66.3],
 [2,5.81,10.73,14.27,17.4,20.1,23.77,26.7,28.89,31.41,34.98,37.82,41.04,43.61,47.11,50.7,53.45,56.73,59.12,62]]
bg=[s.Image.open(str(base/(n+'.png'))) for n in ('余家西窗','梁家堂屋','春日饭厅')]
def drifting(t,n=13,alpha=1):
    for j in range(n):
        x=(j*187+t*36+sin(t*1.57+j)*31)%694-81
        y=(j*251+t*(30+7*(j%5)))%820-60
        push(x,y,.46+.51*(j%6)/5,52*sin(.75*t+j)+19*j+46*t)
        c.scale(1,.67+.32*sin(t*2.3+j))
        path('M0 7 Q-10 0 -6 -5 Q-3 -9 0 -5 Q4 -10 7 -5 Q10 0 0 7',grad(-3,-8,2,7,'fff9d8','ffd4c4','d98076'),.86*alpha)
        ln(-3,-3,.4,5,'fffbdb',.74*alpha,.86);pop()
def board(t,i,zone=0):
    raw(i)
    if i==0:
        glow(493,441,92,'ff9a25',.32+.108*sin(4.8*t))
        glow(261,341,276,'fff7a7',.12+.033*sin(1.8*t))
        if zone:branch(t,zone)
    elif i==1:
        for x in (226,318):glow(x,447,27,'ff6330',.5+.16*sin(t*3.4+x))
        glow(311,298,71,'b5ebff',.32)
        glow(495,455,59,'ffac4b',.38+.19*sin(5.24*t))
        for j in range(27):
            x=253+(j*49.3)%46
            ln(x,493+j*2.3,x+10*sin(t*1.79+j),493+j*2.3,'eff8ff',.33+.3*sin(t*2.8+j*51),.81)
        if zone:tint('08132e',zone*.41)
    else:
        c.save();c.clipRect(s.Rect.MakeLTRB(155,166,390,674));drifting(t,20)
        for j in range(20):
            x=181+(j*19)%107
            ln(x,488+j*2.46,x+11*sin(2.6*t+j),488+j*2.46,'fffddd',.6+.29*cos(t*4+71*j),1.2)
        pop()
        glow(239+26*cos(t*.56),199,209,'fff9d0',.26)
        for j in range(36):
            x=(j*31.78)%580+14*sin(t+j*2.14)
            y=704+(j*547)%210+7*cos(t*1.25+j)
            push(x,y,1,-21+5*sin(t+j));ov(0,0,14+j%8,4.8,'ffea9c',.13+.12*sin(t*1.73+j*12));pop()
def posterArt(e):
    [globals().get('posterA'),globals().get('posterB'),globals().get('posterC')][e]()
def settle(t,i):
    endcard(t,i)
    if i==2:drifting(t,8,.62)
def topTable(t,light=0):
    rect(-500,-500,1660,2220,grad(0,-46,347,981,*[('21171b','895334','321b1a'),('573121','d79448','703420')][light]))
    u=random.Random(298).uniform
    for j in range(20):
        y=68*j-201
        ln(-450,y,939,y+27,'240d12',.78,2)
        ln(-450,y+2,939,y+29,'ffbd61',.67,1)
        for v in range(12):
            x=u(-120,602); yy=y+u(0,49)+.019*(x+430)
            stroke(x,yy,x+48,yy+u(-8,8),x+92,yy+u(-7,8),x+u(116,180),yy+3,'ffcc8a' if v%3 else '3f1915',.17,u(.3,1.65))
    glow(64+11*cos(t*1.61),331,436,'ffb34c',.263+.06*cos(t*3.21))
def frameEnd(t,e):
    a=E(dur[e]-4.72,dur[e]-4.02,t)*E(dur[e]-3.56,dur[e]-4.04,t)
    if a>0:tint('081425',a*.83)
def showTitle(t,e,y=798):
    p=E(.44,1.39,t)*E(4.83,4.0,t)
    if p<.006:return
    rect(-20,y-259,600,550,grad(0,y-257,0,y+143,('020916',0),('061323',.66),('040e1b',.84)),p)
    label(epnames[e]+'  ·  第一季',270,y-95,16,'edd7a9',p,4,'STSONG')
    title(titles[e],270,y+7-9*p,82 if e!=2 else 63,p)
    label('第二集',270,y+47,15,'fbd5a1',p,7,'STKAITI')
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
    title(titles[e],270,477,98 if e!=2 else 69,a)
    ln(204,539,259,539,'eac293',.68*a,.76);ln(281,539,336,539,'eac293',.68*a,.76)
    poly([(270,535),(274,539),(270,543),(266,539)],'f8c77f',a)
    label(epnames[e]+'  ·  第一季',270,595,22,'fbe8c3',a,2)
    label(season[e]+'   第二集',270,638,17,'ecd8ac',a,3,'STSONG')

# 阿衡沿用青色襁褓，加两绺额发和浅雀斑。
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
    if boy:
        path('M-67 -80 Q-47 -73 -61 -46 Q-36 -53 -29 -76 Q-21 -60 -31 -45 Q-6 -55 -1 -77 L-13 -93Z',grad(-51,-90,-34,-46,'241925','452124'))
        path('M-37 -102 Q-19 -113 4 -100 M-52 -89 Q-48 -73 -58 -55','bd6845',.76,1.2)
        for i in (-1,1):
            for xx,yy in [(55,28),(46,30),(61,34)]:ov(xx*i,yy,1.17,1.14,'9c492a',.59)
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
