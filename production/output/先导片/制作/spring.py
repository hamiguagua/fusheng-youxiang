# Childhood / second bank
def youthHead(t,f,boy):
    skin=grad(10,-12,31,49,'e48b4d','ffdc9d','e9975c')
    dark=grad(-11,-44,7,27,'49292a','261b23','140f21')
    push(0,0,1,-5+1.5*sin(f))
    if not boy:
        push(-19,-10,1,8*sin(2*f))
        path('M3 -13 Q-20 0 -44 -1 Q-33 8 -18 5 Q-41 13 -49 5 Q-29 34 -6 22 Q-16 29 -31 28 Q-10 34 12 22','291a21');pop()
    path('M-24 -16 C-9 -44 25 -39 31 -13 L31 -5 L38 2 L33 4 Q33 9 30 10 Q30 23 21 24 L6 25 Q-8 22 -18 14 Z',skin)
    path('M30 -14 L31 -6 L38 2 L33 4 M30 11 Q29 25 20 24','fff6d7',.99,1.8)
    path('M30 9 Q24 11 19 9 Q22 18 29 15','753128')
    path('M29 10 L21 10 L25 12','fff4d0')
    if sin(1.9*t)<.98:
        ov(22,-4,3.45,5.9,'301924');ov(23,-6,1.55,1.77,'fff7ce')
    else:path('M16 -1 Q21 -7 26 -2','221820',1,1.5)
    path('M15 -12 Q19 -16 26 -14','412022',1,1.3);ov(13,7,5.5,2.6,'f66845',.52)
    if boy:
        p='M-15 23 Q-31 14 -33 2 L-40 8 L-37 -13 L-43 -12 Q-38 -27 -21 -31 L-31 -35 Q-6 -48 4 -42 L-2 -48 Q22 -44 29 -31 L40 -34 Q36 -25 29 -24 Q36 -19 37 -12 Q28 -14 21 -22 L24 -15 L11 -22 Q14 -13 8 -7 L4 -13 L-3 9 L-10 19 Z'
    else:
        p='M-17 29 Q-48 33 -55 18 L-45 22 Q-57 16 -61 7 Q-44 11 -38 -12 C-30 -51 17 -53 31 -25 Q33 -25 36 -13 L27 -18 L21 -25 Q22 -18 9 -13 L6 -7 L2 -13 L-1 8 Q0 26 12 30 Q-1 34 -17 29Z'
    path(p,dark);path(p,'a4552d',.86,.9)
    path('M-28 -28 Q0 -52 28 -28','ffeeaa',.94,1.3)
    path('M-37 -8 Q-28 -37 4 -37 M-43 6 Q-30 -12 -29 -16','ffa558',.43,1.4)
    ov(-5,4,5,6,'e58959');ov(-4,5,3,4,'ac533e',.65)
    if not boy:
        for j in [0,1]:
            ln(-19,-12+6*j,-2,-18+6*j,'ffe36b',1,3)
            ln(-19,-13+6*j,-2,-19+6*j,'fff2bb',1,.9)
    pop()
def kid(t,x,y,k,boy=False,still=False):
    f=t*(8.5 if boy else 7.51)+boy*2.36
    top='f6d392' if boy else 'b53121'
    shade='bd7d54' if boy else '77241e'
    pants='2a4051' if boy else 'edd4a4'
    shadow='132638' if boy else 'cf8b54'
    flesh='efaa6e';dark='713726'
    bob=0 if still else 2-10*(.5-.5*cos(2*f))
    push(x,y+bob,k)
    c.rotate((0 if still else 6.0+2.8*cos(f*2)),0,-70)
    def leg(a):
        q=f+a
        A=7+48*sin(q) if not still else 7*cos(a)
        B=A-(29+46*max(0,-cos(q))) if not still else A
        # limb arcs, a soft bend under the torso and a lifted trailing ankle
        if not still:B=A-(10+63*max(0,-sin(q+.64)))
        push(-3,-72,1,-A)
        ln(0,-2,0,37,dark,1,17)
        ln(0,-1,0,37,flesh,1,15)
        if boy:
            rect(-13,-6,26,37,shadow if a else pants,1,5)
            rect(-14,24,28,6,'415367',1,2)
        push(0,38,1,A-B)
        path('M-8 -2 L-5 32 L4 32 Q7 22 7 -1 Q0 -7 -8 -2',grad(-6,1,5,30,'b86038','ffd896'))
        if boy:rect(-7,22,13,11,'fce7bf',1,2)
        push(0,32,1,12*sin(q) if not still else 0)
        path('M-7 -4 L3 -4 L7 -2 Q21 -3 21 6 Q8 10 -7 6 Z','361c18')
        path('M-6 6 Q10 9 21 6','ffda8b',1,1.6);pop();pop();pop()
    def arm(a):
        if boy:
            ang=11+6*sin(f);fore=108
        elif a:
            ang=99+7*cos(f) if not still else 63;fore=ang+36
        else:ang=-40+32*sin(f);fore=ang+32
        push(0,-115,1,-ang)
        ln(0,0,0,27,shade if a else top,1,20)
        ln(-8,4,-9,24,'f6aa60',.58,1.6)
        rect(-11,21,22,7,'ffdd94' if boy else '8d281f',1,2)
        push(0,27,1,ang-fore)
        ln(0,0,0,27,shade,.85,12)
        ln(.82,0,.82,27,flesh,1,9.8)
        ov(0,28,7,8,'ffcb85')
        if not boy and a:
            for i in range(4):ln(-4+i*3,30,-6+i*4,38-abs(i-1)*2,'ffd28e',1,2.84)
        pop();pop()
    leg(pi);arm(pi);leg(0)
    if not boy:
        push(0,-86,1,4*sin(f))
        path('M-19 -18 Q-22 -3 -51 33 Q-18 48 28 36 Q18 10 14 -17 Z',grad(-43,6,21,2,'c57f49','f8dfaf','fff0bb'))
        path('M-51 33 Q-13 47 28 36 M-18 -4 L-28 32','fff7d1',.98,2)
        pop()
    path('M-14 -123 L10 -124 Q21 -97 17 -71 L-26 -65 Q-14 -97 -14 -123',grad(-17,-110,21,-98,shade,top))
    if boy:
        path('M-17 -121 L-11 -124 L7 -96 L17 -97 L20 -68 L-20 -62 L-20 -84 L-5 -95 Z',grad(-17,-80,22,-70,'213044','385066'))
        ov(4,-95,2,2,'ffc667')
    else:
        path('M-14 -111 Q-30 -94 -46 -95 L-32 -82 L-52 -76 Q-23 -60 -5 -98','a8251e')
        path('M11 -123 L15 -85 L4 -67 L19 -67 L19 -91','fcdba1')
        for j in range(2):ln(6,-107+j*12,15,-108+j*12,'ffde8b',1,2.25)
    ln(-2,-116,-1,-137,'d47b46',1,15)
    if boy:horse(t,24,-69,.265,7*sin(f))
    arm(0);push(3,-145,1,-6 if not still else 0);youthHead(t,f,boy);pop();pop()
def summer(t):
    u=E(-1,6,t)
    cam(237+52*u,563-61*u,1.24-.14*u);field(1)
    glow(464,187,370,'ffe183',.21)
    # Three distant birds in perspective
    for j in range(5):
        push(87+54*t-16*j,235+20*sin(j*12)-6*t,.36+.16*sin(j*.76))
        h=-8+24*sin(t*6+j)
        stroke(-33,h,-21,-7,-8,-7,0,0,'ffffdc',.9,3)
        stroke(0,0,12,-6,22,-12,33,h,'ffffdc',.9,3);pop()
    v=E(1.1,4.4,t)
    for j in [1,0]:
        z=(1.14 if j==0 else .98)+.06*u
        x=58+90*t-143*j; y=754-9*j
        ov(x-28,y-4,101,10,'30551c',.31)
        kid(t,x,y,z,bool(j))
    bird(t,163+75*t+32*sin(t*2.64),491-t*47+39*sin(t*3.1),.81+.24*cos(t*2),-11-15*sin(t*2),1.32)
    pop()
    u=random.Random(142).uniform
    for j in range(103):
        base=u(-10,820);speed=u(133,228);x=(base-speed*t*2.05)%800-115;y=u(866,1060)
        h=u(25,111);dd=-27+14*sin(t*3+base)
        stroke(x,y,x+15,y-h*.53,x+dd+13,y-h*.8,x+dd,y-h,'607827' if j%2 else '94ae38',.81,1.2+h/79)
        if j%6==0:
            push(x+dd,y-h,u(.2,.8),base*5+t*9)
            for i in range(7):c.rotate(360/7);ov(0,-12,4,11,'fff5c0',.92)
            ov(0,0,5,5,'deb01b');pop()
    leaves(t,13,False,1.16,-87);dust(t,173,.88)
def two(t,child):
    if child:
        push(208,598,.705)
        c.scale(-1,1)
        kid(t,0,0,1,False,True)
        bird(t,77,-176,.38,3);pop()
        push(331,598,.745)
        kid(t,0,0,1,True,True);pop()
    else:
        push(223,592,.457);c.scale(-1,1)
        path('M-66 -230 L-70 -12 L-30 -12 L-11 -167 L8 -8 L45 -8 L58 -235','111824')
        for x in [-48,30]:
            push(x,-9)
            path('M-22 -14 L18 -11 Q62 -7 54 4 L-19 7 Z','18121a')
            pop()
        path('M-71 -408 Q-99 -331 -130 -148 L73 -152 Q80 -314 52 -403 Z',grad(-108,-335,64,-378,'0e1018','182d31','16262c'))
        path('M-70 -382 Q-96 -341 -115 -299 L-158 -263 L-87 -278 L-47 -335','1b343c')
        push(-12,-393,.59)
        face(t,-3+sin(t),.46,1,1)
        path('M-72 40 Q-159 95 -263 69 Q-348 42 -438 105 L-432 68 Q-369 13 -277 23 Q-171 48 -66 21',grad(-90,30,-438,74,'be3626','6d1815','d54a2f'),.98)
        scarf(t,.68);pop()
        path('M-76 -370 L-87 -288 L-56 -259 L-39 -369','173039')
        ln(-14,-239,-3,-146,'df9d58',.93,2.3)
        lamp(-3,-118,.46,t,.8)
        pop()
        push(315,644,.55)
        youngman(t,0,0,1,0)
        pop()
def walkers(t,a=1):
    # Foreground on a stone parapet and a generational reflection beneath it.
    push(270,555,.92)
    c.translate(-270,-598)
    two(t,False);pop()
def shore(t):
    river(1+t*.32)
    rect(-5,0,555,573,grad(0,0,0,572,('10152a',.21),('ffe4b7',.02),('f9982a',.09)))
    glow(293,483,245,'ffb53f',.29)
    rect(-20,572,620,490,'051527',.47)
    leaves(t,22,True,.84,-33)
    # reflections
    push(270,589,.96);c.scale(1,-1.13);c.translate(-270,-598)
    two(t,True);pop()
    rect(-15,585,650,359,grad(0,585,0,934,('213246',.21),('071423',.14),('070d1a',.8)))
    rect(-5,551,552,37,grad(0,551,0,588,'453b32','131822','070d17'))
    for j in range(23):
        x=-81+37*j;y=551+.8*sin(j)
        rect(x,y,36,14,'272625',.93,1.8);ln(x,y,x+34,y-.18,'ffd485',.57,1.24)
        rect(x-18,y+15,35.2,17,'19202a',.87,1.2)
    push(270,552,.92);c.translate(-270,-598)
    # Against the skyline, each adult looks out in a different direction.
    push(207,598,.49);c.scale(-1,1)
    for x in [-38,22]:
        push(x,0)
        path('M-22 -215 L18 -196 L15 -20 L23 -12 Q61 -2 48 0 L-18 0 Z','111524')
        pop()
    path('M-65 -420 Q-122 -312 -139 -117 L76 -112 L58 -396 Z',grad(-95,-288,46,-332,'081623','193234','15232a'))
    push(-10,-408,.63)
    face(t,-6+sin(t),.64,1,1)
    v=24*sin(3*t)
    stroke(-90,49,-249,142+v,-228,27+v,-374,82+v,'8d1d1b',1,44)
    stroke(-75,31,-246,63-v,-290,203+v,-409,171-v,'6d181c',.99,27)
    scarf(t,.8);pop()
    path('M-66 -366 Q-87 -261 -47 -213 L-13 -211 L-27 -329','13282f')
    ov(-34,-209,12,18,'b97654')
    ln(-37,-220,-17,-151,'ffc489',.96,1.9);lamp(-12,-155,.52,t,.82)
    pop()
    push(179,390,.56);youngman(t,0,0,1,0);pop()
    pop()
    for i in range(10):
        y=596+15*i+3*cos(t*3+i)
        ln(219+65*sin(5*i+t),y,250+65*sin(5*i+t),y,'ffd88c',.28+.2*sin(t*2+i),.95)
    rect(0,720,540,248,grad(0,718,0,969,('021723',0),('030c19',.6)))
    for j in (0,1):
        a=E(.10+.97*j,.73+.97*j,t)*E(4.74,4.08,t)
        label(('一个回头，','一个答应。')[j],270,781+42*j,25,'ffedc5',a,6)
    dust(t,130,.52)
def ending(t):
    field(0);rect(0,0,540,960,grad(0,20,0,966,('030e1a',.9),('08101a',.78),('020712',.73)))
    glow(271,445,312,'9c522c',.19);dust(t,200,.68)
    leaves(t,14,True,.81,-37)
    a=E(.6,1.35,t)
    push(270,446,1+.036*E(0,4,t));c.translate(-270,-446)
    label('先导片 · 小名',270,305,17,'eac48d',a,9,'STSONG')
    for i,ch in enumerate('浮生有相'):
        v=E(-.13+i*.139,.63+i*.139,t)
        x=270+(i-1.5)*110
        y=459+7*cos(i*2.6)+14*(1-v)
        push(x,y,1,-4+sin(i*12.1)*3.8)
        label(ch,0,0,122,'925022',v,0,'STXINGKA',True)
        label(ch,-.9,-1.6,122,'ffdda1',v,0,'STXINGKA',False);pop()
    ln(207,528,259,528,'deb477',.67*a,.7);ln(281,528,333,528,'deb477',.67*a,.7)
    poly([(270,524),(274,528),(270,532),(266,528)],'ffc672',a)
    for j,name in enumerate(('纸上身','一身轻重','恰逢春')):
        label(name,270+(j-1)*135,594,23,'ffe2a2',E(1.21+j*.12,1.91+j*.12,t),3,'STKAITI')
    for j in (204,336):ov(j,586,1.45,1.45,'ba5a38',a)
    pop()
    star(148,438,4.2,exp(-((t-1.25)/.41)**2)*.77)
