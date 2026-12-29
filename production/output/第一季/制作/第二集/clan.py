# 一身轻重 · 香火
def incense(t,tilt=0,scale=1,light=1):
    brass=grad(-124,-45,122,10,'22151b','b67334','62341d','e79e50','42231c')
    ov(0,59,192,20,'170f19',.56)
    for d in [-1,1]:
        ov(73*d,41,16,25,brass)
        push();c.scale(d,1)
        path('M99 -22 Q153 -83 161 -47 Q164 -13 125 4 L117 -8 Q149 -25 147 -43 Q140 -50 110 -4Z',brass)
        pop()
    path('M-112 -51 C-148 15 -91 56 8 54 Q148 50 112 -51Z',brass)
    ov(0,-49,123,25,brass);ov(0,-52,113,16,'37242a')
    for j in range(21):
        x=j*10-100
        ov(x,2.5-13*((x/103)**2),3.1,4.5,'e3ad67',.66)
    for i in range(3):
        push(-16+16*i,-49,1,(i-1)*5)
        ln(0,-1,0,-179-14*(i%2),'662021',1,4.4)
        ln(-.54,-4,-.54,-171-14*(i%2),'d29453',.87,1.2)
        ln(0,-169,0,-181-14*(i%2),'cbd5d6',.73,3.2)
        y0=-173-14*(i%2)
        glow(0,y0,16,'fb6733',.54+.18*cos(4*t+i));ov(0,y0,2.3,2.7,'ffac52')
        if light:
            for j in range(4):
                p=s.Path()
                for n in range(64):
                    x=n/63
                    dx=(13*cos(4*pi*x-2*t+i+j*.082)+8*sin(11*x-t*.9+j*.12)+21*sin(4*x+.75*t+i))*sin(pi*x*.62)+tilt*x*x*171+2*j*sin(4*x)
                    dy=y0-x*384
                    if not n:p.moveTo(dx,dy)
                    else:p.lineTo(dx,dy)
                c.drawPath(p,paint(grad(0,y0,0,y0-384,('f2dfc2',.24),('e6ddcb',.071),('e6d4b9',0)),.83,(1.26+1.31*j)*scale))
        pop()
def taper(t,x,y,k,wind=0,light=1):
    push(x,y,k)
    ov(0,152,49,14,'1d1118');ov(0,147,48,14,grad(-51,147,53,152,'41221a','d79c53','653c29'))
    rect(-21,0,42,144,grad(-22,47,21,47,'4f141d','d12818','a51f1e','6c1222'),1,3)
    ov(0,0,21,4,'ff6830')
    for off,h in [(-13,33),(-9,46),(10,17),(14,49),(18,12)]:
        ln(off,0,off+sin(off),h,'ed4722',.87,3.6);ov(off,h,2.3,3.7,'ff5731',.88)
    ln(0,-9,0,1,'31171c',1,2)
    push(0,-7,.16+.84*light,wind*58+5*sin(6*t))
    c.scale(1,.92+.14*sin(t*7.21))
    glow(0,-28,136,'ff6216',.65+.15*cos(4.32*t));glow(0,-17,66,'ffbe47',.75)
    path('M0 -56 C-1 -41 -26 -10 -4 -1 Q17 7 11 -17Z','ffb642',.98)
    path('M0 -37 C-2 -25 -15 -8 -4 -3 Q12 2 8 -13Z','fff7af')
    ov(0,-9,3,6,'ff8236')
    pop();pop()
def oldhand(t,x,y,k,tilt,hold=True):
    push(x,y,k,tilt)
    if hold:
        path('M-17 -191 Q-36 -221 -21 -235 Q-3 -245 9 -240 Q14 -272 30 -280 Q49 -294 92 -268 Q128 -252 293 -229 L301 -117 Q167 -158 108 -158 Q37 -135 22 -165Z',grad(-31,-264,104,-149,'97543c','da8b56','87412b'))
        path('M108 -261 L151 -269 L203 -272 L574 -169 L510 127 L127 -113Z',grad(116,-251,171,-98,'463333','2c2a2e','120e1b'))
        path('M132 -252 L151 -128 M146 -254 L164 -126','a38960',.88,2)
    rect(-6,-467,12,415,grad(-7,-79,6,-79,'2a1715','d68b36','935322','342222'),1,3)
    for n in [-423,-92,-84,-72,-52]:rect(-6,n,13,3,'f5c16a',.9,1)
    rect(-8,-68,16,34,'211516',1,2)
    ln(-4,-66,-4,-38,'b1905f',1,2)
    path('M-7 -35 Q-17 -21 0 1 Q15 -19 8 -35Z',grad(0,-34,0,-3,'a7845d','302024','121018'))
    if hold:
        for j in [3,2,1,0]:
            push(1+j*3,-241+j*23,1-j*.055,-11+8*j)
            path('M-15 14 Q-28 -3 -8 -11 Q31 -21 64 -12 L97 16 Q104 31 86 32 L56 15 L16 12Z',grad(0,-16,-3,23,'f4b879','cd7b4a','94442c'))
            path('M-15 14 Q-28 -3 -8 -11 Q31 -21 64 -12 L97 16 M18 -10 Q13 0 19 7 M23 -8 Q20 0 23 6','723020',.8,1.5)
            pop()
        path('M19 -161 C-36 -171 -13 -211 7 -212 L41 -207 Q73 -195 85 -215 Q102 -154 60 -150Z',grad(0,-215,56,-161,'e7a362','a3482b'))
        path('M2 -184 Q-16 -196 2 -207 L24 -204 Q34 -193 21 -182Z','e7aa86')
        path('M35 -198 L33 -176 M40 -195 L37 -172 M78 -174 Q88 -228 61 -253','803921',.69,1.4)
    pop()
def forefather(t):
    # The same family palette, an elder with white temple hair and copper spectacles.
    cam(270,455,1.36+.18*E(0,5,t))
    board(t,1,1)
    push(254,482+12*sin(.77*t),1.18,2-8*E(.2,3.7,t))
    path('M-220 572 L-174 170 Q-163 118 -49 97 L44 97 Q156 125 170 173 L205 578Z',grad(-139,137,176,375,'3b3132','25232b','101526'))
    path('M-54 86 L3 133 L37 91 L47 99 L-1 159 L-62 98Z','9d8456')
    for j in range(5):ln(-10,180+j*31,18,180+j*31,'b89963',.78,3);ov(15,179+j*31,3.6,4,'705339')
    hair=grad(-117,-130,87,16,'a99778','514748','221e2a')
    ov(-3,-39,108,129,hair)
    for d in (-1,1):ov(d*93,17,17,31,'af6043')
    path('M-93 -82 Q-3 -147 88 -81 Q101 -33 90 27 Q71 112 0 119 Q-67 110 -89 41Z',grad(-85,-79,65,106,'b16649','eda770','b6603c','82412f'))
    path('M-99 9 Q-104 -123 7 -143 Q122 -129 92 5 L71 -57 L61 -74 Q14 -79 -14 -93 Q-35 -65 -76 -68Z',hair)
    for i in range(3):
        stroke(-47,-62+i*12,-32,-68+i*12,18,-64+i*12,39,-60+i*12,'91452c',.73,1)
    for d in (-1,1):
        push();c.scale(d,1)
        path('M9 -21 Q45 -51 75 -25 Q57 -32 19 -10Z','c2ab83')
        stroke(18,10,27,2,41,1,62,8,'421c1c',1,3.5)
        ov(40,10,6,5*(1-.92*flash(t,2.1,.17)),'301a1b')
        path('M30 20 Q49 32 67 17 M74 10 L84 13 M65 19 L81 26 M34 50 Q59 61 61 84','8e3f28',.86,1.66)
        ov(40,17,32,28,'f1e5bd',.109);ov(40,16,33.4,29,'432322',1,3.83);ov(40,16,32.7,28.6,'f3c481',.87,1.43)
        ln(71,7,98,-6,'523027',1,3.12)
        dl=E(.1,3.2,t)*19
        ln(21+dl,11,36+dl,-3,'fff6be',.63,2.8)
        path('M4 62 Q36 48 71 91 Q48 79 7 81Z',hair)
        for j in range(7):ln(12+j*3,65,28+j*5,78+j,'c99d69',.44,1)
        pop()
    path('M-8 12 Q0 4 8 12 M-2 17 L-9 44 Q-6 51 8 43 M-23 84 Q-1 76 21 83','5c2920',.97,2.65)
    path('M-39 95 Q-2 104 37 95 Q28 160 -3 183 Q3 169 0 157 L-7 174 Q-34 155 -39 95Z',hair)
    for i in range(9):ln(-26+i*6,102,-10+i*3,139+20*sin(i*.37),'d3b989',.74,1.1)
    pop()
    oldhand(t,361-86*E(.2,4.75,t),777+55*E(.3,5.43,t),1.14,15+5*cos(.91*t))
    glow(98,576,287,'ff9934',.28+.05*cos(4.1*t));pop()
def bookCover(t):
    topTable(t);u=E(.37,3.52,t)
    cam(271,473,1.035+.1*u,4-6*u)
    push(268,466,1,-6)
    rect(-161,-247,373,555,'1d121b',.8,4)
    rect(-174,-258,364,546,'c4a470',1,4)
    for j in range(6):ln(-177,276+j*1.9,184,276+j*1.9,'4e2923',.91,1)
    rect(-184,-268,369,547,grad(-162,-250,195,283,'1a283b','374257','152130'),1,4)
    for i in range(19):ln(-172,-223+i*25,137,-222+i*25,'a3c2be',.077,.78)
    for j in range(5):
        y=-225+j*112;ov(146,y,6,6,'121523');ln(146,y,185,y,'e4c291',1,2.56)
        if j:ln(146,y-113,146,y,'e9cb99',.89,2.74)
    rect(-139,-225,91,301,'f1d194',1,2)
    rect(-135,-221,83,293,'753324')
    rect(-133,-219,79,289,'f2d99e')
    for j,ch in enumerate('梁氏族谱'):label(ch,-94,-154+j*62,49,'2c2025',1,0,'STXINGKA',False)
    rect(-122,207,34,34,'923424',1,2);label('梁',-105,231,24,'fee6ac',1,0,'STKAITI',False)
    pop();pop()
    d=E(3.08,4.1,t)
    if d>0:
        push(-625+1308*d,491,1,14*sin(pi*d))
        rect(-331,-757,645,1700,grad(-335,0,321,0,'997450','edd19d','e3b975','5b362d'))
        for i in range(10):ln(-305+61*i,-485,-305+61*i,508,'913621',.53,1.01)
        pop()
# 毛笔沿笔顺行进。书页上的祖辈与摇篮边的队列从同一条朱线接出。
heng=[
 [(21,7),(13,17),(4,24)],[(23,29),(13,41),(3,50)],[(15,40),(15,92)],
 [(44,5),(38,16),(28,25)],[(40,12),(62,11),(48,28)],
 [(32,29),(32,59)],[(32,29),(66,27),(65,56)],[(48,30),(48,55)],
 [(33,43),(65,42)],[(32,57),(65,55)],[(26,71),(70,69)],
 [(48,56),(46,71),(38,84),(24,93)],[(50,72),(58,82),(69,89)],
 [(75,14),(94,13)],[(72,39),(97,38)],[(86,39),(86,90),(83,93),(74,87)]]
def newName(u,x,y,k):
    push(x,y,k);ink='281a1c'
    for j,pts in enumerate(heng):
        n=sat((u*16-j)*1.24)
        if n<=0:break
        for jj in range(len(pts)-1):
            z=sat(n*(len(pts)-1)-jj)
            if z<=0:continue
            a,b=pts[jj];X,Y=pts[jj+1]
            for i in range(9):
                h=i*z/9;d=(i+1)*z/9
                w=3.5+1.24*cos(d*5.4)+.37*sin(j)
                ln(L(a,X,h),L(b,Y,h),L(a,X,d),L(b,Y,d),ink,.99,w)
            if n==1:ov(X,Y,2.47,2.2,ink,.85)
    if u<1:
        idx=int(u*16);pts=heng[idx];v=sat((u*16-idx)*1.24)*(len(pts)-1)
        j=min(len(pts)-2,int(v));v-=j
        a,b=pts[j];X,Y=pts[j+1];xx=L(a,X,v);yy=L(b,Y,v)
    else:xx,yy=74,87
    pop()
    return x+xx*k,y+yy*k
def register(t,progress,hand=False,gather=0,fall=0):
    topTable(t)
    rect(40,43,483,873,'141424',.76,4)
    rect(22,32,487,878,'1c2942',1,4)
    rect(24,40,481,853,grad(28,73,493,337,'9f764d','efd59e','ecc58a','f1ce98','956843'))
    for j in range(4):
        w=j*1.92
        ln(25,887+w,506,887+w,'6c3c30',.8,.9)
    for j in range(6):
        y=91+141*j;ov(480,y,3.3,5,'431f24');ln(481,y,506,y,'f8dfb7',1,2.81)
        if j:ln(480,y-142,480,y,'e1b873',1,2.74)
    for k1 in [0,5]:
        x=52+k1;y=73+k1
        c.drawRect(s.Rect.MakeLTRB(x,y,454-k1,857-k1),paint('962c23',.9,1.3))
    for j in range(6):
        x=63+63*j;ln(x,145,x,844,'a8412f',.35,1.23)
    for j in range(4):ln(57,147+179*j,448,147+179*j,'9b3422',.68,.74)
    label('梁氏世系',250,128,34,'542419',1,12,'STKAITI',False)
    for j,ident in enumerate(['十七世','十八世','十九世']):
        for a,ch in enumerate(ident):label(ch,415,195+179*j+a*38,24,'95341e',1,1,'STKAITI',False)
    for j,nm in enumerate(['梁守义','梁承礼']):
        for i,ch in enumerate(nm):label(ch,254,189+179*j+42*i,42,'261a1e',1,0,'STXINGKA',False)
        ln(254,281+179*j,254,322+179*j,'883023',.97,1.7)
    label('梁',254,565,59,'311e1c',1,0,'STXINGKA',False)
    xx,yy=newName(progress,221,581,.65)
    if hand:
        x=xx+121*fall;y=yy-168*fall
        oldhand(t,x,y,.76,13+5*cos(2.84*t))
    if gather:
        r=4+3*sin(t*2.9)
        ov(xx+2,yy-1,r*gather,r*gather,'211820')
        ln(254,657,254,657+169*gather,'26181e',.91,.72)
        for n in range(9):
            h=sat(gather*10-n)
            if h:
                push(254,667+n*19,.041*h,-5*sin(t+n));shadePerson(t,n,0,.99);pop()
    rect(54,733,396,137,grad(0,731,0,875,('6b4331',0),('3f1617',.27)))
    glow(146,183,226,'ffb459',.1)
def shadePerson(t,i,bow=0,alpha=1):
    q=['0e1522','231a25','172133'][i%3]
    lean=bow*16+1.8*sin(t*.91+i)
    path('M-31 -29 L-34 -4 L-50 0 L-59 -3 L-58 -15 L-54 -45 M28 -38 L26 -4 L38 2 L57 1 L58 -5 L48 -24',q,alpha)
    path('M-68 -266 Q-74 -243 -64 -150 L-83 -19 Q-38 -10 0 -18 L12 -41 L17 -17 Q63 -11 81 -24 L61 -145 Q84 -213 65 -276Z',q,alpha)
    push(0,-194,1,lean)
    path('M-61 92 Q-114 86 -95 29 L-87 -73 Q-84 -101 -31 -109 L-26 -135 L25 -135 L34 -107 Q78 -101 87 -67 L99 71 Q84 87 56 83 L27 52 L-44 57Z',q,alpha)
    push(0,-164+7*sin(i*5.25),1,1.36*sin(t+i)+bow*11)
    ov(0,-3,45,58,q,alpha);ov(-42,4,8,13,q,alpha);ov(42,4,8,13,q,alpha)
    if i%3==1:
        path('M-48 -37 L-44 -65 Q0 -85 42 -63 L49 -36Z',q,alpha)
        ov(0,-69,7,8,q,alpha)
    if i%3==2:ov(-29,-53,20,22,q,alpha)
    if i%3==0:path('M-47 -19 L-55 -51 L-36 -49 L-47 -66 L12 -61 L38 -53 L49 -33 L46 -8Z',q,alpha)
    path('M-41 31 Q-58 19 -46 -6 M42 -16 Q48 14 31 32','80aed9',.5*alpha,2.2)
    path('M-44 -28 Q-41 -73 13 -62 M27 -57 Q43 -46 44 -29','accced',.62*alpha,1.85)
    pop()
    path('M-80 -70 Q-64 -103 -31 -105 L11 -60 L35 -107 M-70 -66 L-60 43 M72 -68 L62 39','a6c4db',.38*alpha,1.44)
    pop()
def train(t,g,bow=0):
    # A single-file line bends from the threshold around the cradle.
    for i in range(12,-1,-1):
        f=E(i*.75,i*.75+.88,g)
        if not f:continue
        u=i/12
        x=273+154*sin(u*pi*1.66+.92)*(1-.36*u)+20*(1-f)
        y=766-244*u+21*(1-f)
        k=(1.31-.981*u)
        push(x,y,k)
        c.saveLayerAlpha(s.Rect.MakeLTRB(-231,-579,203,90),int(255*f*(.99-.18*u)))
        shadePerson(t,i,bow)
        pop();pop()
def bCradle(t,x,y,k,joy=0,gaze=0,rock=.64):
    push(x,y,k);c.translate(-270,-820)
    cradle(t,rock,True,joy,gaze)
    pop()
def lineage(t,g,bow=0):
    board(t,1,.35)
    glow(176,488,151,'7ca7e9',.33)
    train(t,g,bow)
    glow(132,708,178,'ffad5c',.27)
    bCradle(t,208,893,.717,0,4.1*sin(t),.47)
    glow(181,673,140,'ffb363',.14)
    vignette(.58)
def bClose(t,z,dim=0):
    cam(271+7*sin(z),382,1.23+.17*E(0,4,z))
    clothtop(t)
    baby(t,272,362,1.59,0,0,(1-.97*flash(z,1.36,.136)),5*cos(z*1.18),5*sin(z*.98),True)
    if dim:
        c.saveLayerAlpha(s.Rect.MakeLTRB(-200,-200,850,1102),int(dim*121))
        for i in range(5):
            push(-18+161*i+87*cos(z*1.7),1006,1.48+.28*sin(.77*z+i),6*sin(1.26*z))
            shadePerson(t,i,.19);pop()
        pop()
    glow(19,461,276,'ff922f',.211);pop()
def posterB():
    board(1,1,.26)
    glow(221,439,155,'9bdbf1',.51)
    train(2,13,.41)
    push(83,647,1.06);incense(4,.23);pop()
    bCradle(4,271,838,.82,.09,-3,.34)
    glow(221,540,142,'ffb554',.18)
    taper(1,48,727,.79,.29)
    vignette(.63)
def visitB(t):
    if t<5:
        u=E(0,5,t)
        cam(270,478-38*u,1+.13*u)
        board(t,1,.33)
        bCradle(t,217,767,.63,0,3*sin(t),.63)
        taper(t,460,772,1.11,.09)
        pop();showTitle(t,1)
    elif t<10:
        z=t-5;u=E(0,5,z)
        cam(270,449,1.31+.18*u);board(t,1,.74);pop()
        rect(-6,653,559,324,grad(0,653,0,865,'7c472b','573021','22181a'))
        taper(t,463,451,.96,-.1)
        push(277-48*u,674+65*u,1.11+.47*u);incense(t,.15+.29*u);pop()
        glow(96,556,217,'e88c42',.24)
    elif t<15:forefather(t-10)
    elif t<19:bookCover(t-15)
    elif t<22:
        z=t-19;u=E(0,3,z)
        cam(262,417+140*u,1.07+.87*u,-4+3*u)
        register(t,0,True,0,1-u)
        pop()
    elif t<28.5:
        z=t-22;u=E(0,6.5,z)
        cam(266-7*u,585+10*u,2.76+.9*u,2-4*u)
        register(t,sat(z/5.36),True,E(5.56,6.5,z)*.055,E(5.34,6.44,z))
        pop()
    elif t<32.03:
        z=t-28.5;bClose(t,z,.14)
    elif t<37.69:
        z=t-32.03;u=E(0,5.66,z)
        cam(288-14*u,492+10*u,1.14-.08*u)
        lineage(t,min(2.16,z*.433));pop()
    elif t<40.46:
        z=t-37.69;u=E(0,2.7,z)
        cam(254,597+44*u,2.46+.88*u,-3+5*u)
        register(t,1,False,.085+.37*u)
        pop()
    elif t<46:
        z=t-40.46;u=E(0,5.54,z)
        cam(262,460+21*u,1.337-.293*u)
        lineage(t,2.34+z*1.64);pop()
    elif t<49.1:
        z=t-46;u=flash(z,1.38,.48)
        cam(281,391,1.7);board(t,1,.71);train(t,11,u);pop()
        taper(t,219,555,2.41,-.12-.86*u,1-.75*u);tint('030e1e',.52*u)
    elif t<53.69:
        z=t-49.1;u=E(.47,3.26,z)
        cam(271,447-82*u,1.3+.27*u)
        board(t,1,.26)
        for j in [0,1,2,3,4,5,6]:
            x=[270,172,364,87,483,9,573][j];k=[.86,.96,.96,1.27,1.34,1.77,1.76][j]
            push(x,610+34*j,k,(270-x)*.092)
            shadePerson(t,j,u)
            pop()
        glow(272,97,317,'98cdf8',.23)
        pop()
        # A point of view just inside the curved lip of the cradle.
        path('M-32 694 Q263 471 570 694 L573 1016 L-42 1014Z',grad(0,538,0,911,'de9944','6f351d','1d1320'))
        path('M-32 705 Q263 476 570 705','ffdb84',.72,3.88)
        path('M-32 749 Q263 529 570 749 L590 1000 L-32 1000Z','29191c')
        glow(55,713,230,'ff7010',.27)
    elif t<57.9:
        z=t-53.69
        bClose(t,z,E(.18,3,z))
    elif t<61.5:
        z=t-57.9;u=E(0,3.6,z)
        cam(270,471+23*u,1.18-.11*u);lineage(t,12,.18+.82*u);pop()
    elif t<64:
        z=t-61.5;u=E(0,2.46,z)
        cam(254,622+78*u,3.81-.81*u)
        register(t,1,False,.62+.38*u);pop()
    else:settle(t-64,1)
    if t<64:dust(t,84,.61)
    vignette(.23);frameEnd(t,1)
