# 线稿与阴影。局部坐标的指甲朝上。掌心处只保留指腹和必要的弯折线。
def strokeFill(st,fill,outline='713023',w=1.3,opacity=.84):
    path(st,fill)
    path(st,outline,opacity,w)
def nail(x,y,w,h,ang=0,old=False,lit=1):
    push(x,y,1,ang);c.scale(w/20,h/20)
    n='M-9 -5 Q-8 -10 -2 -10 Q6 -11 9 -7 Q11 -1 8 7 Q3 11 -6 9 Q-10 7 -9 -5Z'
    path(n,grad(-9,-6,8,7,*[('ffe1ae','f4ae83','e38961'),('f4d096','e7a77a','c77e57')][int(old)]),.94*lit)
    path('M-9 -1 Q-10 8 -6 9 Q3 11 8 7 Q10 2 9 -3','aa5237',.67*lit,1.06)
    path('M-8 -5 Q-7 -10 -1 -9 Q5 -10 8 -7 L9 -4 Q1 -7 -8 -3Z','fff1c6',.64*lit)
    path('M-7 6 Q-2 2 7 6 Q-1 11 -7 6','fbd5a8',.48*lit)
    ln(-6,-2,-6,2,'fff4d7',.78*lit,1.07)
    pop()
def edgeShade(st,x=2.3,y=3.6,a=.31):
    push(x,y)
    path(st,'451215',a*.33,4.86)
    path(st,'551817',a*.6,2.24)
    path(st,'49121c',a)
    pop()
def stitch(x,y,r=1,th=0,q='f6c57e',a=.65):
    push(x,y,r,th)
    for i in range(5):
        push(0,0,1,i*72)
        path('M0 -2 C-9 -6 -4 -15 0 -11 C5 -15 8 -6 0 -2Z',q,a)
        ln(0,-3,0,-7,'a74b35',a*.86,.98);pop()
    ov(0,0,1.85,1.85,'ffe096',a);pop()
def frayed(tip,dy0,x1,y1,sh,tag=0):
    stroke(tip,dy0,tip+7,y1+4,x1+4,y1+9,x1,y1,sh,.56,.81)
# Move the lines clear of mobile controls and provide enough local contrast over cream paper.
def call(line,t,start,dur=3.4,yy=800,shade=True):
    a=E(start,start+.29,t)*E(start+dur,start+dur-.35,t)
    if a<.003:return
    yy=min(yy,757)
    if shade:
        rect(-4,yy-108,550,207,grad(0,yy-100,0,yy+82,('0d1020',0),('111421',.32),('0d101e',.72),('0a0f20',.39),('0a101b',0)),a)
    label(line,270,yy+2*(1-a),26,'fff2d4',a,1.6,'STKAITI')
# 恰逢春 · 小名
def family(t,who,x,y,k,tilt,talk=0,liang=False):
    elder=who==0;father=who==1
    hair=grad(-93,-145,53,-49,*([('7f715e','574e48','32282c'),('433331','221d24','121924'),('422123','29191e','1d141d')][who]))
    cloth=['7b4d3a','345c5b' if liang else '2f4a58','bd5527'][who]
    push(x,y+1.94*sin(t*2.11+who),k,tilt+1.76*sin(t*1.76+who))
    path('M-111 114 Q-95 79 -38 65 L30 63 Q95 76 114 127 L154 374 L-159 383 Z',grad(-114,150,122,193,'331e28',cloth,'432628'))
    for d in [-1,1]:
        push();c.scale(d,1)
        path('M42 71 Q103 82 114 128 Q93 98 68 107 L83 101Z','ffac59',.33)
        path('M89 112 L83 167 Q97 135 97 114 L98 176 L107 304 Q83 272 78 163Z','1a1725',.28)
        path('M101 166 Q99 184 121 222 M93 127 Q79 170 80 243','ffcc81',.28,.96);pop()
    if not father:
        for j in range(29):
            stitch(89*sin(1.47*j),166+3.36*j,.45+.11*sin(j),33*j,'f1be79',.55)
        ov(-79,-92,46,39,hair)
        path('M-111 -105 Q-94 -145 -64 -116','fac476',.86,1.51)
        for j in range(5):stroke(-117,-93,-123,-131,-71,-148+j*4,-47,-111+j*3,'ad8f70',.64,.89)
        ln(-75,-99,-121,-118,'e8ae4d',1,3.4)
        ln(-78,-101,-121,-119,'fff1ad',.87,.82)
        stitch(-119,-118,.63,23,'f9d784',.95)
        ln(-124,-118,-126,-98,'f9d383',1,.98);ov(-126,-95,2.17,3.24,'a8dbbc')
    rect(-24,13,48,84,grad(-21,68,21,86,'a85b3e','cd7652','ea9c69'))
    path('M-35 67 Q4 104 38 62 L31 92 L-21 98Z','612420',.46)
    if father:
        blue='33605e' if liang else '35596c'
        path('M-40 61 L3 94 L36 62 L51 77 L8 132 L-45 82Z',grad(-42,83,44,94,'b49061','f6d7a2','b28764'))
        path('M-24 80 L14 124 L3 138 L-44 82Z','79674b',.26)
        path('M-4 115 L35 65 L49 73 L9 137 Z','fee4aa',.82)
        path('M33 59 Q64 70 82 91 L58 93 L71 107 L-24 213 L-8 119Z',grad(-17,87,66,125,blue,'1e343e','142d38'))
        path('M-36 58 Q-56 67 -81 95 L-59 92 L-67 107 L-20 185 L-1 122Z',grad(-76,96,-1,171,blue,'294954','1b2d3c'))
        path('M-33 64 L-5 123 L-18 173 M39 67 L-1 122 L-21 207 M-59 93 L-66 106 L-23 179 M60 94 L69 108 L-16 203','d5c19c',.47,1.12)
        path('M-22 212 L-19 429 M-19 211 L-15 429','0c1826',.56,1.63)
        for h in [199,244,289]:
            ov(-10,h,4.21,4.84,'16212d');ov(-9,h-1.41,3.12,3.45,'837254')
            ln(-10,h-3,-8,h-2,'e8cb96',.84,1.01)
        path('M23 172 L70 168 L71 176 L24 180Z','142939',.58)
        ln(23,172,69,168,'b9ceba',.56,.89)
    else:
        path('M-39 66 Q-16 98 11 96 Q33 83 34 66 L43 72 L49 87 L14 109 L-44 88Z','d3894b')
        path('M-39 67 Q-14 86 7 93 L36 69 L46 86 L12 103 L-44 82Z',grad(-37,79,34,91,'78412e','b56c42','8d5431'))
        path('M-38 67 L8 95 L36 69 M37 68 L47 86 L11 105 Q5 158 10 435 M-39 67 L-45 83 L7 104','f6c577',.95,1.83)
        path('M8 101 Q2 145 7 428','451f21',.71,1.33)
        for i in range(4):
            push(7,119+i*23,.94)
            path('M-10 0 L19 0 Q27 0 23 -4 Q19 -7 13 0 Q19 8 23 4 Q26 1 19 1 L-10 1 Q-16 1 -13 -3 Q-11 -6 -4 0 Q-9 6 -13 3 Q-16 2 -10 0','dfa164',1,1.54)
            ov(5,.4,3.21,3.2,'733d2a');ov(5,-.6,2.45,2.71,'f4c775')
            pop()
    if not father:
        ov(-2,-46,94,85,hair)
        if not elder:ov(63,-53,36,57,'24191d')
    for d in [-1,1]:
        ov(d*78,11,14,21,'dd825a')
        push();c.scale(d,1)
        path('M81 6 Q91 -6 87 12 Q86 22 79 22 Q88 13 81 6','a9482d',.63)
        path('M87 -4 Q96 4 86 19','ffe6a8',.85,1.08);pop()
        if not father:
            ln(d*83,23,d*83,35,'ecb859',1,1.2);ov(d*83,36,4.2,6,'ffd48a');ov(d*83,34,2.7,3.8,'9dc6ac');ov(d*83-1,32,1.3,1.6,'fff7d8')
    outline='M-78 -49 Q-26 -117 64 -67 Q98 -28 65 42 Q35 80 3 85 Q-31 85 -64 44 Q-89 7 -78 -49 Z'
    strokeFill(outline,grad(-71,-36,74,58,'ae5746','efac74','f7b47d','ce6b44'),'5d2b24',.96,.67)
    c.save();c.clipPath(shape(outline),doAntiAlias=True)
    glow(-6,20,91,'ffecaf',.39)
    path('M-90 -56 Q8 -122 81 -57 L81 17 Q62 -4 59 -32 Q25 -31 9 -63 Q-13 -36 -44 -34 L-37 -43 L-64 -29 L-78 19Z','9b442d',.33)
    path('M-75 14 Q-55 50 -26 61 Q3 80 45 56 L76 23 L44 92 L-36 94Z','ce5e42',.23)
    path('M-79 10 Q-48 81 1 82 Q-42 82 -75 42 M68 26 Q44 71 12 79 L42 78 L67 52Z','ffe099',.55)
    if elder:path('M-30 -28 Q-16 -34 -4 -31 M-25 -25 Q-13 -29 -4 -27 M16 36 Q26 41 27 53 M-16 39 Q-24 44 -24 51','a04c34',.41,.82)
    pop()
    for d in [-1,1]:
        push(33*d,1,.88)
        c.scale(d,1)
        glow(17,25,32,'d95436',.32)
        blink=1-flash(t%2.81,1.21+who*.31,.119)
        if elder:
            path('M-19 5 Q3 -10 22 4 Q4 -4 -19 5','3b1820')
            path('M15 7 L27 12 M15 10 L23 16 M-11 14 Q0 20 14 12','a05537',.76,1.2)
        else:
            push();c.scale(1,max(.02,blink))
            p='M-21 4 Q-4 -12 22 1 Q8 14 -10 10 Z'
            path(p,'ffe0ac')
            c.save();c.clipPath(shape(p),doAntiAlias=True)
            xx=-1.6+(.83*sin(1.1*t)+(-2.32 if liang else -.81))*d
            ov(xx,6,9,10,grad(0,-3,0,14,'2b1420','563021','b26226'))
            ov(xx,4,6,8,'1c101b');ov(xx+2*d,1,2,2,'fff9d2');ov(xx-4*d,7,1.17,1.24,'ffcf76');pop();pop()
            stroke(-21,5,-8,6-13*blink,8,8-15*blink,22,1,'34171b',1,3.3)
            if not father:ln(17,0,25,-3,'36141b',1,1.75)
        path('M-21 -15 Q-22 -20 -7 -23 Q14 -28 25 -15 Q10 -22 -19 -14Z','534036' if elder else '381925',.94)
        path('M-23 -12 Q-5 -21 19 -17 M-15 -2 Q2 -12 20 -5','90442d',.43,.91)
        if not elder:path('M-12 12 Q4 17 16 9 M-6 15 Q-1 17 5 15','9d4d31',.66,.89)
        pop()
    path('M-2 14 Q-11 26 -4 27 L5 27','a7502c',.83,1.46)
    ov(-4,18,2.1,3,'ffd793')
    path('M-4 28 Q1 33 6 26 L4 23Z','c76440',.56)
    path('M-18 59 Q-3 66 11 58 Q3 62 -18 59','b65037',.63)
    mo=3+talk*(.32+.46*sin(t*9.7)**2+.22*sin(t*6.3)**2)*19
    p=s.Path().moveTo(-20,41).quadTo(0,51,20,41).quadTo(1,52+mo,-20,41)
    c.drawPath(p,paint('75211f'))
    if talk>.1:
        c.save();c.clipPath(p,doAntiAlias=True)
        ov(0,56,11,4,'ed8a6d',.91)
        ov(-1,43,15,4.38,'ffedc5')
        pop()
    if father:
        path('M-79 19 Q-103 -26 -79 -82 L-92 -79 Q-67 -99 -41 -102 L-56 -112 Q-16 -132 28 -110 L60 -111 L54 -103 Q114 -80 83 14 L71 -29 L55 -53 L47 -40 Q21 -53 20 -77 Q-16 -45 -48 -49 L-30 -64 L-64 -47 Z',hair)
        if liang:
            path('M-62 -49 Q-34 -42 -4 -74 Q-2 -50 -35 -26 Q-13 -30 12 -46 L21 -86 L-30 -82Z',hair)
            for j in [-1,1]:
                ov(j*31,7,26,20,'fff7d9',.092)
                ov(j*31,7,26,20,'382424',.98,1.91)
                ln(j*55,1,j*79,-5,'39202a',.98,2)
                ln(j*30-9,0,j*30-4,-5,'ffedbe',.57,1.71)
            ln(-5,4,5,4,'382424',.89,2)
        path('M-81 -74 Q-64 -108 9 -111 M34 -95 Q74 -90 86 -51','e69a60',.82,1.26)
        for j in range(8):
            stroke(13+j*1.8,-92,4-j*1.2,-77-j*2,-36,-63-j*4,-53-j*3,-52-4*j,'ad7858',.51,.44+.23*sin(j))
            stroke(30+j*1.6,-86,41+j*2,-75-j,46+j*4,-63-j,52+j*3,-60+sin(6*j)*8,'b67c54',.42,.68)
        path('M5 -83 Q-15 -49 -40 -42 Q-14 -58 -13 -78 M45 -82 Q67 -54 68 -41 Q51 -61 45 -82','271927')
        path('M-77 -50 Q-82 -84 -22 -101 M-62 -80 Q-44 -81 -19 -98 M74 -56 Q84 -42 82 -15','eca45b',.57,.85)
    else:
        path('M-76 23 Q-104 -61 -65 -96 Q21 -145 76 -75 Q92 -62 77 20 L65 -27 Q34 -35 13 -70 Q-11 -41 -51 -39 L-39 -52 L-68 -34Z',hair)
        for i in range(9):
            stroke(13-1.3*i,-79-3*i,-6-i*3,-48-4*i,-52+i*1.7,-45-4.9*i,-57-2.6*i,-47-3.09*i,'dec38d',.46,.61+.34*sin(i*3.2))
            stroke(15+i*1.71,-85-i*2,25+i*2,-51-i,50+i*1.8,-48-3*i,71+i,-35-i*3,'ba9363',.47,.7)
        path('M-36 -42 Q-4 -51 13 -73 Q3 -52 -36 -42 M58 -43 Q73 -28 71 -10 Q66 -34 58 -43','483934')
        path('M-70 -87 Q-12 -139 45 -101 M58 -91 Q79 -75 82 -48','ffd27d',.82,1.73)
    pop()

def herDad(t,x,y,k,tilt,talk=0):family(t,1,x,y,k,tilt,talk,True)
def jointEye(k,x,y,bl,dx,dy,sm,side):
    push(x,y,k);c.scale(side,1)
    path('M-17 -24 Q-4 -30 16 -22 Q-4 -26 -15 -21','622c20',.82)
    s0=E(.33,.75,sm)
    bl=max(.001,bl*(1-s0))
    path('M-19 -3 Q-2 -24 18 -6 Q-1 -20 -19 -3','9c4a35',.41*bl)
    if bl>.018:
        push();c.scale(1,bl)
        st='M-18 1 C-15 -14 7 -21 18 -1 Q8 16 -6 11 Q-15 8 -18 1Z'
        path(st,grad(0,-11,0,10,'bb7154','ffe6b0','ffe0b2'))
        c.save();c.clipPath(shape(st),doAntiAlias=True)
        u=-1.77+side*dx
        ov(u,dy,13.7,15,'28161b');ov(u,dy+3,10,11,grad(0,-6,0,12,'472123','964821','d48740'))
        for j in range(9):
            v=.63+.233*j
            ln(u+7.1*cos(v),dy+7.6*sin(v),u+10.3*cos(v),dy+10.5*sin(v),'ffd77a',.65,.69)
        ov(u-6.1*side,dy-6.1,1.42,1.38,'c4e1ee',.71)
        ov(u,dy-1,8.7,10.5,'191421')
        ov(u+4*side,dy-5,3.1,3.4,'fff5cb');ov(u-5*side,dy+3,1.3,1.3,'ffc569')
        pop();pop()
    arc=L(-18*bl+7*(1-bl),-10,s0)
    stroke(-18,1,-13,arc,12,arc,19,-1,'4b2122',1,2.4)
    ln(16,-3*bl,21,-5*bl,'461d1d',1,1.7)
    stroke(-10,11,-7,14,4,14,13,8,'aa4c35',.71*bl,.98)
    stroke(-11,9,-8,12,-2,12,6,9,'fff8c8',.8*bl,.86)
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
    for side in [-1,1]:
        push();c.scale(side,1)
        path('M120 44 Q115 88 45 125 Q73 95 120 44 M118 7 Q123 -45 85 -88 Q126 -58 118 7','995d4d',.35)
        path('M130 19 Q145 -98 32 -129 M110 -61 Q95 -101 51 -111','ffe8aa',.91,1.74)
        for x1 in range(11):ov(130*sin(.167*x1),-126*cos(.167*x1),1.31,1.62,'ab6039',.63)
        pop()
    ov(1,17,113,105,'7e392c',.35)
    push(sin(t*.95)*2,3+2*cos(t*3.7+1)+cry*3*sin(t*11),1,4*sin(t*1.4)+2*cry*sin(t*12))
    for side in (-1,1):
        ov(side*99,11,18,21,'dc875c');ov(side*100,12,9,13,'b4513a')
    face='M-103 3 C-117 -57 -79 -116 0 -113 C78 -114 114 -63 103 4 Q119 53 67 84 Q4 120 -68 85 Q-117 62 -103 3 Z'
    path(face,grad(-86,-83,76,96,'c37650','ffc084','f6ae75','d08253'))
    path(face,'733b27',.77,1.5)
    c.save();c.clipPath(shape(face),doAntiAlias=True)
    glow(-28,3,127,'fff1b5',.37)
    path('M-112 -21 Q-110 73 -5 91 Q77 85 109 25 Q93 103 20 115 L-102 115Z','a95038',.27)
    path('M-107 8 C-106 75 -30 97 3 97 Q-56 107 -99 59Z','fff0a6',.76)
    path('M67 76 Q99 51 100 23 Q102 63 67 76Z','ffd996',.83)
    path('M-99 1 Q-93 -54 -61 -66 Q-33 -47 -10 -63 Q28 -56 60 -61 Q90 -39 105 -3 L97 -86 L-102 -95Z','b05630',.18);pop()
    path('M-101 0 Q-107 -116 -3 -115 Q91 -117 105 -28 Q73 -78 28 -77 Q41 -67 50 -51 Q8 -79 -9 -74 Q-31 -56 -66 -61 Q-47 -68 -45 -83 Q-95 -64 -101 0',grad(-55,-90,21,-16,'201623','412127','70362b'))
    for i in range(10):
        stroke(-17+3*i,-98,-38+i*6,-82,-21+i*6,-76,-19+i*6,-77+4.1*sin(i),'502820',.74,1.14)
    path('M-12 -69 C-4 -61 4 -38 21 -57 C6 -43 -2 -77 -16 -80','442020')
    if boy:
        path('M-67 -80 Q-47 -73 -61 -46 Q-36 -53 -29 -76 Q-21 -60 -31 -45 Q-6 -55 -1 -77 L-13 -93Z',grad(-51,-90,-34,-46,'241925','452124'))
        path('M-37 -102 Q-19 -113 4 -100 M-52 -89 Q-48 -73 -58 -55','bd6845',.76,1.2)
        for i in (-1,1):
            for xx,yy in [(55,28),(46,30),(61,34)]:ov(xx*i,yy,1.17,1.14,'9c492a',.59)
    path('M-100 -30 Q-57 -137 48 -101 M59 -97 Q82 -82 92 -62','f8ab5c',.84,1.23)
    for j in range(5):
        stroke(-27+2*j,-103-j,-50,-102+j,-66,-85,-66-3*j,-81+2.36*j,'d58653',.56,.88)
        stroke(21,-104+j,41,-105+2*j,64,-86+j,74-j,-70+j,'ea8d55',.51,.77)
    for side in (-1,1):
        glow(side*66,34,37,'e0482e',.34+emotion*.14)
        for j in range(4):ln(side*(55+6*j),33+j%2*2,side*(52+6*j),39+j%2*2,'cd6046',.64,.97)
        jointEye(1.04,side*44,9,blink*(1-.91*emotion)*(1-min(1,2.2*cry)),gaze,0,emotion,side)
    path('M-5 70 Q-1 73 6 69 Q1 75 -5 70','b54632',.47)
    path('M-3 33 Q1 32 5 30 Q3 35 -3 33','c04e38',.54)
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
    path('M139 90 Q42 174 -128 238 Q76 169 132 116 M134 125 Q83 161 46 167 Q120 153 134 125 M-115 287 Q-69 313 -21 313 Q5 312 52 304 Q-32 344 -115 287','5a1d29' if not boy else '193040',.45)
    path('M-130 208 Q63 129 139 66 M-138 54 Q-103 97 -23 129','fff0af',.78,1.53)
    path('M-137 83 Q-106 113 -56 129 L-100 118 L-135 104Z','81452d',.21)
    for i in range(19):
        push(-112+i*13.7,220-i*6.61,1,-24)
        ov(0,0,1.56,1.56,'8c4925',.88);pop()
    for i in range(27):
        u=112*sin(7*i);v=231+53*cos(i*1.75)
        if v<194-u*.36:continue
        ov(u,v,2,2,'ebc588',.52)
        for j in range(4):ov(u+4*cos(j*1.57),v+4*sin(j*1.57),1.4,1.5,'ecc78d',.47)
    pop()
