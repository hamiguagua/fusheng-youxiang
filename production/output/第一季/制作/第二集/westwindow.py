# 纸上身 · 名字
# 风在男人和长辈说话时停住。等他们都等着，叶子的影子再次摇晃。
def windClock(t):
    return t if t<42 else (42+min(1,t-42)*(.5+.5*max(0,43-t))+max(0,t-51.38)**1.21)
def ginkgoShadow(t,x,y,k,angle,alpha=1,dark='402124'):
    push(x,y,k,angle)
    c.scale(.87+.13*sin(t*2.87),.91+.09*sin(3.64*t))
    path('M0 3 C-3 -19 5 -21 -2 -33 L-8 -44 Q-6 -29 -7 -23 L-47 -50 Q-55 -63 -39 -66 Q-38 -79 -25 -76 Q-16 -87 -7 -80 L-2 -67 L3 -80 Q19 -87 23 -76 Q40 -78 38 -69 Q52 -65 46 -54 L7 -23 L6 -44 L3 -32 Q6 -15 0 3Z',dark,alpha)
    for j in (-27,-10,17,30):ln(1,-31,j,-69,'f8cd84',.17*alpha,.76)
    pop()
def branch(t,vis=1):
    z=windClock(t)
    c.save()
    c.clipRect(s.Rect.MakeLTRB(129,174,414,452))
    push(106,169,1,-4+5.7*sin(z*1.8)+1.4*sin(z*4.11))
    path('M-58 9 Q67 40 136 118 C156 139 203 140 261 147 Q165 144 143 136 Q102 111 60 87 L-29 75 Z','2a1c27',.62*vis)
    path('M6 53 Q77 91 75 185 Q63 97 -9 73 M99 102 Q150 69 200 71 Q123 80 112 111 M161 135 Q186 185 221 201 Q174 181 158 137','35202b',.57*vis)
    for j,(x,y,theta,k) in enumerate([(37,81,-139,.55),(64,106,146,.69),(75,165,-130,.48),(71,157,154,.66),(65,138,-113,.35),(133,85,-9,.6),(161,75,55,.57),(201,71,67,.61),(109,102,-22,.5),(180,142,117,.55),(221,145,76,.54),(259,147,118,.64),(149,133,165,.57)]):
        ginkgoShadow(z+j,x,y,k,theta+14*cos(z*2+j*.7),.47*vis)
    # The one large leaf that catches her attention.
    a=147+30*sin(2.07*z)+5*cos(z*4.31)
    ginkgoShadow(z,216,199,.83,a,.77*vis,'362028')
    pop();pop()
def babyLight(t,bright=1):
    z=windClock(t); x=269+161*sin(z*1.82);y=380+40*cos(z*2)
    glow(x,y,229,'ffde65',.51*bright)
    push(x,y,1,17*sin(1.76*z))
    path('M-356 -186 Q-110 -95 2 128 Q-92 -92 -358 -229','522429',.16*bright)
    for i in range(4):ginkgoShadow(z+i,-155+52*i,-59+50*i,1.33-i*.083,100+19*cos(2.14*z+i),.25*bright)
    pop()
def reed(t,x,y,k,theta,side,op):
    # A profile cut from the shadow cast by a paper lantern.
    push(x,y,k,theta);c.scale(side,1)
    q='2a1921'
    c.saveLayerAlpha(s.Rect.MakeLTRB(-185,-185,170,322),205)
    path('M-117 285 L-136 -38 Q-114 -109 -71 -110 Q7 -129 38 -58 Q51 -32 46 -14 L67 12 Q70 16 50 19 L52 25 L34 27 L28 51 Q35 75 22 79 L18 138 Q94 164 132 280Z',q,1)
    path('M32 18 L50 23 L54 29 L27 30Z',q,1)
    push(28,31+op*9,1,-4+12*op)
    path('M-4 2 Q13 -2 23 3 L21 7 Q24 24 17 32 L-9 37 Z',q,1);pop()
    if side==1:
        ov(-59,-120,50,48,q,1)
        ln(-134,-143,-37,-93,q,.7,6)
    else:path('M-69 -101 Q13 -121 28 -80 L51 -92 Q55 -70 30 -58 L12 -64 L-63 -31Z',q,1)
    pop();pop()
def argue(t,z):
    cam(272,317,2.06+.43*E(0,5.2,z));board(t,0)
    c.save();c.clipRect(s.Rect.MakeLTRB(129,173,414,453))
    f=E(0,4,z)
    for i in [-1,1]:
        a=sin(10.13*z+i)*.5+.5
        x=271+i*(119-45*f-15*a)
        reed(t,x,344+sin(z*3+i)*5,.72+f*.16,-i*(7+4*sin(3.37*z+i)), -i,a if sin(3*z)*i>0 else 0)
    pop();pop()
    call('“圆圆好听。”',z,.1,2.5,775)
    call('“隔壁就有个圆圆。”',z,2.53,2.81,775)
def grown(t,who,z,name,sentence):
    board(t,0,.11);tint('13162a',.25)
    sgn=1 if who==0 else -1
    u=E(-.13,1.19,z)
    family(t,who,270-90*sgn-sgn*151*(1-u),403+13*sin(.9*z),1.48,sgn*8,1-E(2.77,3.27,z))
    grip(t,who,270+121*sgn-23*sgn*u,491+251*(1-u),1.1,15*cos(z*2.5),.2*flash(z,3.43,.36),8*sgn,name)
    glow(469,401,216,'ffbd72',.27)
    call(sentence,z,.43,3.46,787)
def bothTags(t,z,still=False):
    v=E(0,4.35,z)
    board(t,0,.13);tint('0a1221',.18)
    cradle(t,.38,False,0,3*sin(t))
    for i in (0,1):
        d=i*2-1
        a=1.2 if still else (1.2+.37*v)
        u=(.4+.6*flash(z,.95+1.89*i,.72)) if still else E(-.22+i*.33,1.4+i*.31,z)
        grip(t,i,270+d*((188-72*v+161*(1-u) if not still else 153+89*(1-u))),495-54*u+13*d,a,23*u,0 if still else .42*v,-d*(11+9*u),['圆圆','安安'][i])
    if still:
        call('“圆圆？”',z,.05,1.81,775)
        call('“安安？”',z,1.8,1.87,775)
def quilt(t,mood,dx,tilt,bl,zoom,shadow=0):
    cam(270-3*dx,383,zoom)
    infant(t,mood,0,bl,dx,tilt,0,1.53)
    if shadow:babyLight(t,shadow)
    pop()
def nickAtWindow(t,mag,z):
    cam(271+12*sin(.66*z),326+27*E(0,3.5,z),mag)
    board(t,0,.95);pop()
    dust(t,146,.46)
def posterA():
    cam(270,388,1.44);board(1.94,0,1);pop()
    push(270,531,1.37,-9);baby(2.9,0,0,1,.89,0,1,4,-2);pop()
    placard('圆圆',73,593,.84,-16,1,0,2)
    placard('安安',468,584,.84,19,1,0,1)
    glow(270,629,186,'ffcd70',.24)
    leaf(350,415,.96,37,0,True);vignette(.73)
def visitA(t):
    if t<5:
        u=E(0,5,t);cam(270,480-47*u,1+.17*u)
        board(t,0,.47);cradle(t,.69,False,.04,2)
        pop();showTitle(t,0)
    elif t<9:
        z=t-5
        cam(270,463,1.07+.13*E(.02,4,z));board(t,0)
        family(t,0,69,382,1.24,-9,1-E(2,3,z));family(t,1,474,387,1.22,13,.51)
        cradle(t,.61,False,0,4*sin(t))
        pop();call('“小名，想好了没？”',z,.31,3.42,786)
    elif t<13.45:grown(t,0,t-9,'圆圆','“脸这么圆，叫圆圆。”')
    elif t<17.79:grown(t,1,t-13.45,'安安','“叫安安，平平安安。”')
    elif t<21.55:
        z=t-17.79;u=E(.54,2.04,z)
        quilt(t,0,7-14*u,4-9*u,1-.98*flash(z,1.1,.13),1.12+.22*u)
    elif t<26.88:argue(t,t-21.55)
    elif t<31:
        z=t-26.88;bothTags(t,z)
        tint('111525',.42*E(2.36,4.1,z))
    elif t<34.5:
        z=t-31;u=E(.5,3.41,z)
        quilt(t,0,-2+10*u,-2+12*u,E(.39,1.16,z),1.47-.29*u,.07+.37*u)
    elif t<37.67:nickAtWindow(t,2.1+.31*E(34.5,37.67,t),t-34.5)
    elif t<41.2:
        z=t-37.67;u=E(.29,1.81,z)
        quilt(t,u*(.93+.05*sin(t*11)),5*cos(z*1.8),6*cos(z*1.67),1,1.18+.14*u,.87)
    elif t<44.58:
        z=t-41.2;board(t,0,.37)
        family(t,0,266,469-52*E(.11,1.08,z),1.88,7*sin(z),1-E(1.98,2.72,z))
        call('“瞧，她应我了。”',z,.05,3.16,785)
    elif t<48.26:bothTags(t,t-44.58,True)
    elif t<51.64:
        z=t-48.26
        quilt(t,.13*E(.56,0,z),.86,0,1-.98*flash(z,1.68,.15),1.27-.1*E(0,3.3,z),.23)
    elif t<54.83:
        z=t-51.64;nickAtWindow(t,2.4-.37*E(0,3.21,z),z)
    elif t<60:
        z=t-54.83;u=E(.45,1.86,z)
        quilt(t,u*(.92+.08*cos(z*10.3)),5*sin(t*1.7),5*sin(z*2.1)+u*1.7*sin(10*z),1,1.24-.28*E(.5,5.1,z),.97)
        glow(395,531,228,'ffe2a1',.21*u)
    else:settle(t-60,0)
    if t<60:dust(t,85,.49)
    vignette(.21)
    frameEnd(t,0)
