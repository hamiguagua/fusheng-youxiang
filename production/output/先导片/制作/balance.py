# The clockmender is seen from the back to keep his face a mystery.
def silhouetteHair(t):
    path('M-21 -63 L-18 3 L19 6 L21 -66',grad(-24,-17,20,-9,'f0a05b','724028','261a1b'))
    for j in [-1,1]:
        push();c.scale(j,1);ov(38,-66,8,12,'9b613f')
        path('M38 -62 Q46 -81 40 -53','f4bb7e',.68,1.7);pop()
    p='M-42 -63 Q-48 -79 -48 -91 L-55 -83 Q-54 -105 -37 -115 L-49 -115 Q-29 -122 -26 -126 L-39 -130 Q-25 -135 -6 -130 Q-13 -135 -9 -144 Q-4 -133 4 -133 Q26 -139 38 -127 L25 -127 Q40 -122 47 -109 L39 -113 Q58 -100 54 -84 Q52 -90 46 -90 Q51 -68 40 -56 Q38 -59 37 -61 L33 -43 L29 -49 L21 -35 L17 -41 L9 -34 Q1 -41 -6 -38 L-11 -32 L-16 -39 L-22 -32 L-32 -48 L-36 -42 Q-40 -54 -42 -63Z'
    path(p,grad(-53,-96,54,-63,'43231d','151722','070919','1b2430'))
    path(p,'fbb868',.65,1.1)
    c.save();c.clipPath(shape(p),doAntiAlias=True)
    for j in range(20):
        x=-45+j*5.1
        stroke(0,-127+sine(j),x+13,-143,x*1.23,-69,x,-52+15*sin(j*7),'9f8572' if x<0 else '7196a6',.1+.05*cos(j),1.9 if j%3 else .75)
    pop()
    path('M-46 -94 Q-54 -91 -54 -78 M-45 -112 Q-61 -101 -57 -93 M-34 -123 Q-47 -125 -54 -119 M-11 -132 Q-19 -140 -30 -135','ffce81',.83,1.22)
    path('M10 -130 Q35 -137 45 -117 M42 -107 Q62 -97 54 -74','88b8cd',.89,1.56)
    for i in range(3):
        push(-15+i*11,-126,1,8*sin(2.5*t+i))
        path('M-3 2 Q-13 -13 -27 -10 Q-7 -14 1 2','271d21');pop()
def sine(i):return 2*sin(i*53)
def string(x,y,t,j,power,loose=0):
    if power<.002:return
    distance=480+y
    x1=x+28*sin(j*8)+6*sin(t*.8+j*3)
    sag=(15+10*cos(t*3+j*5))*loose
    for n,q,w,alpha in ((1,'170f18',2.65,.81),(0,'e24721',1.7,.97),(-.5,'ffd98b',.44,.80)):
        stroke(x+n,y,x+2+n+sag,y-distance*.34,x1-sag*1.15,-222,x1+n,-480,q,power*alpha,w)
    ov(x,y,4.3,3.1,'a52c1b',power);ln(x-4,y+1,x+2,y-2,'ffd182',power,1)
def sleeve(side,A,B,t,v,strings,watchside=False):
    # Shoulder/elbow chain. Each segment retains its own length.
    elbow=(56+sin(radians(A))*83,17+cos(radians(A))*83)
    wrist=(elbow[0]+sin(radians(B))*76,elbow[1]+cos(radians(B))*76)
    push();c.scale(side,1)
    push(56,17,1,-A)
    path('M-25 8 Q-22 -22 -5 -20 Q20 -20 24 11 L20 35 L23 56 L18 86 L-18 89 Q-20 70 -19 55 L-23 46 Z',grad(-23,45,24,45,'080e1c','1a2b43','2d4459','142131'))
    path('M-5 -20 Q21 -20 24 11 L20 35 L23 56 L18 79','f2bc79' if side<0 else '6299bd',.9,1.45)
    path('M-8 7 L18 14 M-16 42 L15 48 L-11 50 M-17 61 L10 65 L-13 64','030e20',.68,2)
    path('M17 16 L14 42 M11 56 L15 68','9babb4',.36,1.33)
    ov(0,80,18,17,'202c40');pop()
    push(*elbow,1,-B)
    skin=grad(-19,32,14,32,mix('68382d','422117',v),mix('c17c55','af6632',v),mix('da995e','eaa457',v))
    path('M-15 -8 Q0 -18 15 -5 Q18 22 11 75 L9 87 L-10 87 Q-13 62 -16 39Z',skin)
    path('M-10 79 L11 78 Q16 88 12 103 Q10 111 8 117 Q4 120 3 116 Q-3 121 -6 112 L-11 108 L-15 100 Q-15 94 -10 79Z',skin)
    path('M-11 83 Q-17 90 -16 102 Q-12 113 -9 101 L-4 92','975432')
    path('M7 102 L4 115 M2 102 L0 116 M-3 100 L-4 112 M-9 103 L-7 108','572a21',.8,1)
    path('M15 -6 Q18 22 11 74 M11 81 Q17 97 9 115','ffcc83',.91,1.21)
    if v>.001:
        for i in range(7):
            xx=-10+3.4*i
            stroke(xx,15,xx+sin(i)*9,41,xx-7,46,xx*.79,72,'622b15',.94*v,.94)
        for i in range(3):ov(-3,37,2+i*1.8,4+i*2.8,'6f3112',.93*v,.7)
        ov(0,75,10,11,'622d1e',v);ov(0,75,8,8,'bc7b3e',v);ov(0,75,4,4,'582c1b',v)
    path('M-21 -9 Q1 -21 21 -11 L23 9 L19 21 L-20 17 L-22 4Z',grad(-20,-3,21,0,'1d2938','536378','2c4055'))
    path('M-21 3 L21 6 M-20 16 L19 20','8b9ca4',.81,1.05)
    if watchside:
        rect(-15,52,28,12,'351b19',1,2)
        ov(3,58,12,12,'5e3525');ov(3,58,11,11,'e5a54f');ov(3,58,9,9,'efd59c')
        ln(3,58,0,52,'16141a',1,1.1);ln(3,58,9,57,'16141a',1,1.1)
        glow(6,54,17,'ffca78',.18+.24*sin(t*3)**4)
    if strings>.001:
        for j in (0,1,2):
            ln(-12,70+j*3,12,72+j*3,'a62717',strings,1.8)
            ln(-10,69+j*3,11,71+j*3,'ff9764',strings,.62)
    pop();pop()
    string(wrist[0]*side,wrist[1],t,3+side,strings,1-E(.03,.74,v))
def youngman(t,lev,threads,k,where=360):
    # dark shoes meet two different floor planes
    push(270+4*sin(t*1.87),where+3*sin(t*2)-lev*14,k)
    for sign in (-1,1):
        push();c.scale(sign,1)
        push(23,145,1,sign*1.7*cos(t*1.3)+lev*3)
        path('M-6 193 Q10 187 32 192 Q39 212 51 219 Q60 229 44 232 L-6 233 Q-15 226 -6 193','090e1a')
        path('M-8 230 L50 229','e1b270',.66,1.2)
        path('M-23 -21 L25 -21 L35 60 L30 90 L34 118 L30 177 L34 198 L-6 201 L-9 130 L-16 96 L-25 18 Z',grad(-23,63,36,64,'080f1b','162335','293243'))
        path('M25 2 L35 59 L30 90 L34 118 L30 177','495163',.79,1.1)
        path('M29 103 L-4 118 L19 111 M-9 188 L15 178 L-8 185 M-8 66 L26 69 L-7 71','050b19',.88)
        pop();pop()
    push(0,0,1,-3+lev*5+sin(t*2)*1.15)
    path('M-33 -19 L-10 -25 L26 -21 Q58 -13 65 -1 L55 46 L53 107 L63 161 Q35 172 -6 168 L-66 163 Q-57 123 -57 61 L-63 -1 Z',grad(-66,82,72,91,'2d3745','101d2d','1c3045','0b1420'))
    path('M-56 55 Q-2 67 52 51 L55 100 L58 109 Q-19 141 -56 123','132034',.82)
    path('M-62 16 L-46 55 L8 69 L-43 63 L-31 105 L-53 87 M55 65 L17 112 L51 74 M-53 148 L44 127 L-55 156','445569',.31)
    path('M-62 9 Q-20 25 58 11 M-55 27 L-52 73 M-58 160 Q-1 168 58 157','7c8793',.57,1.2)
    path('M-61 -1 L-44 -12 L-29 -17 M-60 102 L-65 162','e6a96a',.93,1.54)
    path('M18 -22 Q45 -15 60 -7 M56 129 L63 160','57809f',.9,1.5)
    push(0,-4+4*lev,1,-7+9*E(.2,2,t)+5.1*lev+sin(1.9*t))
    silhouetteHair(t);pop()
    path('M-44 -7 L-32 -34 Q-3 -43 31 -36 L41 -8 L29 1 L-34 2 Z',grad(-37,-16,37,-16,'3a3b45','182437','2f4056'))
    path('M-32 -34 Q-3 -43 31 -36 L41 -8 M-40 -8 L31 -6','d1a578',.7,1.17)
    for sign in (-1,1):
        string(46*sign,-11,t,11+sign,threads,.1)
    v=lev
    sleeve(-1,7+54*v+2.4*sin(t*2.03),-2+134*v+3.7*sin(t*2.41),t,v,threads,True)
    u=E(.12,1,v)
    sleeve(1,10+u*32+1.6*sin(1.97*t),2+u*111+3.9*sin(2.32*t),t,v,threads,False)
    pop();pop()
def repair(t,mode=0):
    if mode==1:
        # The thread becomes taut before the wrist can rise.
        p=E(.65,2.8,t);cam(184-104*p,463-99*p,2.6+.12*p,4-6*p)
        lev=.03+.7*p;w=1
    elif mode==2:
        p=E(.16,2.93,t);cam(270,401+51*p,1.39-.38*p,0)
        lev=.73+.23*p+.04*sin(t*5);w=1
    else:
        p=E(0,3.7,t);cam(269+6*p,408-44*p,1.04+.43*p)
        lev=.02*E(2.9,4,t);w=E(1.48,3.28,t)
    shop()
    rect(-50,-80,706,1210,'080e19',.14)
    glow(89,469,133,'ff9629',.26+.13*cos(t*5)**2)
    glow(284,301,204,'85daff',.19+.04*sin(t*1.88))
    c.save();c.clipRect(s.Rect.MakeLTRB(201,156,356,490))
    rain(t+2,590,.28);pop()
    ov(272,755,112,19,'050d1a',.64)
    ov(278,758,84,11,'060c1a',.74)
    youngman(t if mode!=2 else t+2.8,lev,w,1.06)
    if mode==2:
        for i in range(4):
            for side in [-1,1]:
                x=268+side*(202+27*i)+4*sin(t*2+i)
                stroke(x,-120,x-9,121,x+16,631,x+3,990,'150915',.65,3.6)
                stroke(x,-120,x-9,121,x+16,631,x+3,990,'9e3920',.87,1.96)
    dust(t,188,.68)
    if mode!=1:horse(t,352,842,.54,-4+sin(5*t)*2.5)
    rect(-40,755,620,350,grad(0,759,0,995,('07101c',0),('05080e',.72)))
    pop()
