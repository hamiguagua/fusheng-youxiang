# 一身轻重 · 胆小鬼。回廊地面消失点在檐下，脚、球和影子的缩放使用同一条透视线。
def red5(t,x,y,r,theta=0):
    push(x,y,r/50)
    c.clipRect(s.Rect.MakeXYWH(-55,-55,110,110))
    ball(t,0,150,50,theta,100)
    pop()
def deep5(t,p=.27):
    board(t,1,p)
    for i in range(6):
        depth=1/(1+.51*i)
        y=469+410*depth
        x=258-44*depth
        ov(x,y,135*depth,16*depth,'82c0e4',.064+.044*sin(t*2.1+i))
    glow(259,465,121,'ffa450',.14+.1*cos(1.7*t))
def ballPath(t):
    floatcam(t,0,5,270,496,1.063,262,534,1.24)
    deep5(t)
    p=1-(1-sat((t-.19)/4.4))**2.31
    x=229-89*(1-p)+42*sin(6*p);y=588+549*(1-p)**1.12
    r=(y-467)*.167
    ball(t,x,y,r,37+556*p,54*flash(t,.91,.21)+16*flash(t,1.68,.16))
    tint('111b3a',.21);pop()
def goad(t,z):
    floatcam(z,0,4.6,270,495,1.06,262,486,1.0)
    deep5(t);ball(t,217.26,588,20.2,593)
    # 左右孩子夹在镜头和阿衡之间，声音跟着他们藏进阴影。
    for d in (-1,1):
        x=265+d*(360-47*E(.2,2.2,z)+16*sin(3*z+d))
        shad5(.94,'0d1020')
        sleevePortrait(t,x,432+74*d+7*sin(t*4+d),1.94,d>0,turn=-d*13,wind=.27,op=.32)
        pop()
        if d<0:
            shad5(.965,'101223')
            fullHand(t,67+17*E(.46,1.64,z),687-94*E(.46,1.64,z),1.04,48+12*sin(z*1.18),-1,1,.04,0,.99)
            pop()
    pop()
    call('“谁去把球捡回来？”',z,.37,3.39)
def kidLegs5(t,boy,ph=0,walk=0,back=False):
    for d in (-1,1):
        foot=d*sin(ph)*walk; air=max(0,d*cos(ph))*walk
        x=44*d-4*foot+6*d*air;y=383+11*foot-35*air
        push(x,y,1,2*d+5*foot)
        ov(0,13,39,9,'101524',.45*(1-air));pop()
        if boy:
            ribbon4((d*42,282),(d*46+4*foot,342),(x,y-9),23,17,('9a5034','f6ae64','f6c378','c47349'),'492228',1.4)
            path0='M-35 1 L-44 96 Q-19 103 40 97 L35 3Z'
            push(42*d,219,1,-2*foot)
            strokeFill(path0,grad(-40,44,39,48,'14202e','2e546b','22364f','111826'),'231828',1.23)
            path('M-43 87 Q-3 94 40 89','8b9c92',.72,1.09);pop()
        else:
            ribbon4((40*d,219),(44*d,295),(x,y-19),36,29,('151924','26394c','354b58','161f32'),'201528',1.2)
        if back:
            push(x,y,1,4*foot)
            st='M-31 -12 Q-31 -24 -18 -28 Q4 -18 20 -27 Q35 -15 31 11 Q7 21 -31 11Z'
            strokeFill(st,grad(-30,-12,29,7,'151628','3b3442','101427'),'100f20',1.73)
            path('M-30 4 Q1 13 31 4 L30 12 Q6 20 -31 11Z','f0c886')
            if air>.02:ov(0,12,29,12*air,'5b4135',air)
            ln(-6,-19,5,-18,'bd9678',.81,1.73);pop()
        else:shoe(x,y-.7,.845,4*d+7*foot,True)
def backHair(t,angle):
    push(0,0,1,angle)
    for d in (-1,1):
        ov(90*d,25,14,19,grad(88*d,9,98*d,36,'facc78','b25b3a'))
    p='M-95 41 Q-113 -26 -85 -74 L-90 -90 L-72 -83 Q-50 -107 -20 -111 Q-33 -123 -39 -121 Q-11 -132 4 -116 Q18 -139 45 -132 Q29 -125 26 -111 Q95 -111 108 -40 L100 -43 Q108 28 88 53 L83 32 Q74 64 45 73 L51 64 Q0 86 -41 72 L-34 79 Q-83 69 -91 34 L-95 41Z'
    strokeFill(p,grad(-89,-86,78,80,'5d3d34','2d1f26','1a1521','101321'),'0d1321',1.87)
    c.save();c.clipPath(shape(p),doAntiAlias=True)
    for j in range(26):
        x=(j-12)*9
        stroke(x*.35,-120,x-16,-87,x-26,6,x+11,96,'e59b61',.11+.13*cos(4.11*j),1.52)
    path('M-104 24 Q-123 -45 -70 -95 Q-47 -115 -14 -110 M7 -118 Q30 -142 52 -129 M44 -110 Q88 -105 100 -60','84bdde',.92,4.5)
    path('M-91 -47 Q-78 -89 -43 -98 M-84 -44 Q-67 -87 -42 -91 M53 -94 Q83 -79 92 -37','c2d8d4',.27,1.4)
    pop();pop()
def walking5(t,z,k0,k1,ph0,count,hes=0):
    q=E(.16+hes,4.42 if hes else 5.59,z)
    ph=3.14159265*(ph0+count*q)
    move=E(.08+hes,.78+hes,z)*E(4.47 if hes else 5.71,3.8 if hes else 5.19,z)
    k=1/((1-q)/k0+q/k1)
    px=226+44*k+9.1*sin(ph)*move*k
    foot=467+325*k
    deep5(t,.39)
    ball(t,217,588,20.2,593)
    ov(px,foot+3,89*k,15*k,'131425',.76)
    # 细长的影子先越过窗格，肩膀稍后才跟上。
    push(px,foot,k)
    c.skew(.19+.29*sin(t*.66),0)
    path('M-32 -8 L-109 147 L-112 219 Q-68 227 -73 272 C-188 427 172 416 85 252 L98 192 L51 -5Z','070e1d',.56)
    pop()
    push(px,foot-394*k,k)
    kidLegs5(t,1,ph,move,True)
    push(0,-6*abs(cos(ph))*move+1.86*sin(t*2.6),1,1.86*move*sin(ph))
    for d in [-1,1]:
        stride=d*move*sin(ph)
        elbow=(d*(99+5*stride),207+6*stride)
        wrist=(d*(104+9*stride),268+13*stride-6*abs(stride))
        ribbon4((d*62,116),(d*95,137),elbow,26,23,kidCloth(1),'472828')
        ribbon4(elbow,(d*106,239),wrist,23,19,kidCloth(1),'422427')
        fullHand(t,*wrist,.443,180-7*d+5*stride,-d,1,.62,.09,0,0)
    st='M-42 80 Q-83 87 -88 124 L-81 198 L-93 258 Q-3 270 93 258 L83 189 L87 134 Q81 93 39 80Z'
    strokeFill(st,grad(-84,143,85,194,*kidCloth(1)),'46272b',1.67)
    path('M-82 178 Q-71 216 -26 220 L-68 197 Q-41 205 6 200 Q-55 198 -82 167Z M65 119 Q33 168 40 178 L78 165 L71 236 L96 270 L99 155Z','8c422d',.2)
    path('M-90 250 Q-4 265 89 250 M-86 114 Q-83 95 -51 87','ffd992',.74,1.9)
    rect(-23,43,48,50,'c27443',1,7)
    path('M-50 85 Q0 72 52 85 L60 97 Q-21 89 -56 99Z','273852')
    path('M-51 90 Q-11 82 52 90','e1c389',.78,1.25)
    backHair(t,2.8*sin(2*t)+6*flash(z,.71,.47));pop();pop()
    tint('0a1c39',.27+.087*cos(ph*.63))
    glow(px-50*k,foot-317*k,157*k,'9dc8fd',.21)
def woodWall(t,x):
    push(x,0)
    rect(-532,-12,542,1002,grad(-423,27,12,27,'1b1423','593024','311c25','814031','402525','1e1622','824032'))
    for j in range(42):
        u=-11*j+sin(j*39)*6
        stroke(u,-66,u+19*sin(j*16),200,u-21*sin(j*2),672,u+6,995,'feae67',.09+.06*cos(j*12),.89+2.3*(j%4==2))
    rect(-34,-8,4,994,'ffc588',.41)
    rect(-22,-8,24,994,'180e17',.45)
    ln(9,0,9,960,'abbad8',.87,2.1)
    for j in [114,716]:
        rect(-62,j,72,37,grad(0,j,0,j+38,'d2ae73','73533a','583332','2c1e24'),1,4)
        polishButton(-36,j+17,9,.8)
    pop()
def touchWall5(t,z):
    q=E(.03,1.48,z);p=E(1.84,4.29,z)
    deep5(t);woodWall(t,307-144*p)
    x=458-224*q+177*p;y=691-142*q+42*p+2*sin(z*6.9)
    a=-27+12*q+11*p;f=.16*(1-q)+.52*p
    shad5(.34*q,'110d20');fullHand(t,x-13,y+19,1.633,a,1,1,f,.31,0,460);pop()
    fullHand(t,x,y,1.633,a,1,1,f,.31,0,460)
    tint('0b1c39',.25);glow(96,407,256,'89c0e9',.11)
def retrieve(t,z):
    deep5(t);a=E(.2,2.38,z);b=E(2.58,5.06,z)
    rect(0,670,540,302,grad(14,667,11,950,('12172b',0),('0f1627',.91)))
    x=234+72*b;y=745-458*b
    ov(232,739,130+43*b,24+22*b,'0c0e1e',.87-.83*b)
    red5(t,x,y-126,126,233+22*b)
    # 先张指，落到球面再收拢。手腕与球从同一帧起离地。
    wx=x+69+146*(1-a);wy=y-210-443*(1-a)
    fullHand(t,wx+13,wy,1.04,210-19*a+6*b,-1,1,.042+.28*E(1.81,2.76,z),.39-.21*E(2.31,3.02,z),0,552)
    edge=E(.48,2.52,z)
    fullHand(t,x-90-211*(1-edge),y-178-366*(1-edge),1.02,139+22*edge-2*b,1,1,.042+.29*E(1.91,2.72,z),.53-.24*E(2.23,2.91,z),0,620)
    glow(171,593-237*b,151,'fe9c51',.21);tint('101937',.21)
def clutch(t,x,y,k,gaze,tilt,relief=0,eye=1):
    push(x,y,k)
    kidLegs5(t,1)
    for d in [-1,1]:
        ribbon4((67*d,115),(118*d,174),(109*d,242),25,23,kidCloth(1),'45272a')
    torso(t,1)
    cherub(t,1,dx=gaze,dy=-1+relief*3.5,joy=.06*relief,hurt=.48-.37*relief,op=.13+.071*sin(t*6),angle=tilt,bl=eye)
    red5(t,0,191,79,62+2.43*sin(t*1.9))
    for d in [-1,1]:
        wrist=(d*66,218+2.1*sin(t*2.7))
        ribbon4((d*109,242),(d*91,232),wrist,22,18,kidCloth(1),'372127')
        fullHand(t,*wrist,.462,-d*63,-d,1,.14,.37,0,0)
    pop()
