# 纸上身 · 第一声
wish=['平安','听话','第一名','有出息','嫁得好','懂事']
def placard(name,x,y,k=1,r=0,cord=0,fold=0,style=0):
    push(x,y,k,r)
    if cord:
        stroke(0,-130,9,-196,-32,-379,-18,-1050,'3e1a1a',.94,3.6)
        stroke(0,-130,9,-196,-32,-379,-18,-1050,'c73320',.98,2.4)
    c.scale(1-.26*fold,1)
    rect(-48,-145,110,296,'190f17',.3,3)
    rect(-55,-151,110,295,grad(-51,-141,39,110,*[('fff0bf','edc382','cf9d69'),('ffedc0','ffecc7','e2c494'),('f3cc97','f6dc9a','e0aa6e')][style%3]),1,3)
    for X in [-49,49]:ln(X,-144,X,137,'ae391e',.73,1.18)
    for y0 in [-144,137]:ln(-49,y0,49,y0,'ae391e',.75,1.17)
    ov(0,-130,5.5,5.5,'683827')
    if cord:ov(0,-130,3.4,3.4,'e34922')
    if name:
        for j,ch in enumerate(name):label(ch,0,5+(j-(len(name)-1)*.5)*57,47,'43251d',1,0,'STXINGKA',False)
    rj=random.Random(400+style).uniform
    for i in range(62):
        x0=rj(-51,49);y0=rj(-145,140)
        ln(x0,y0,x0+rj(1,4),y0+rj(-3,3),'874024',.17,.68)
    if fold:
        for i in range(4):
            xp=i*18-39;v=fold*(7+5*sin(i+1))
            poly([(xp,143),(xp+v,49),(xp+v*1.5,143)],'6e391c',.4*fold)
            ln(xp,143,xp+v,49,'ffedbe',.7*fold,1.31)
    pop()
def grip(t,idx,x,y,k,lift=0,close=0,angle=0,show=''):
    push(x,y-lift,k,angle+1.93*sin(t*1.98+idx))
    sf0=[1,-1,1,-1,-1,1][idx]
    def mirror():
        push();c.scale(sf0,1)
    skin=grad(-19,54,61,237,'e5af75','cc8153','8c4735')
    col0=['214040','502525','1d3341','463735','3f2233','183039'][idx]
    mirror()
    # curved palm and sleeve independent of the note
    path('M-26 263 Q-18 198 -51 134 Q-83 97 -50 68 L40 47 Q81 42 89 74 L83 157 Q75 183 57 196 L82 266Z',skin)
    path('M-29 225 L-58 245 L-50 299 L145 767 L344 732 L102 226 L91 191 L-25 218Z',grad(-28,233,87,179,'0b151e',col0,'161c28'))
    path('M-46 238 L-46 215 L83 182 L93 211 Z',grad(-47,202,70,219,'644936','d2af78','927451'))
    path('M-42 249 L94 216 M-31 258 L100 224','c09150',.73,1.68)
    pop()
    push();c.scale(sf0,1);path('M-62 120 Q-61 161 -29 184 L-18 204 L32 154 L-12 87 Z',skin);pop()
    placard(show or wish[idx],0,0,1,0,0,close,idx)
    mirror()
    for j in range(4):
        push(55-4*j,55+23*j,1-j*.04,-3+5*j)
        d=11+13*close
        p=s.Path().moveTo(17,-14).cubicTo(-d,-16,-d-4,-6,-d,4).cubicTo(-d+4,15,3,12,19,14).cubicTo(41,17,41,-14,17,-14)
        c.drawPath(p,paint(grad(-d,-8,23,15,'efb27b','cc754d','925039')));c.drawPath(p,paint('803b29',.95,1.12))
        ln(-d+5,-9,9,-10,'ffd38c',.94,1.6);pop()
    push(-49,135,1,-5-16*close)
    path('M-4 34 Q-29 6 -19 -39 Q-8 -99 16 -89 Q28 -80 23 -61 L24 -9 Q23 14 9 34',grad(-22,0,25,-48,'ba6640','e8a86d','eba363'))
    path('M-6 -62 Q-2 -88 12 -86 Q23 -83 19 -61 Q7 -54 -6 -62','eeb480')
    path('M-15 -47 Q0 -39 13 -42 M-16 -30 Q0 -27 11 -30','9d502c',.66,1.4);pop();pop();pop()
def clothtop(t,warm=0):
    rect(-180,-600,990,2300,grad(-120,-80,610,1000,*[('47373b','aa7657','704735'),('3f2e29','cd9363','6d452e')][warm]))
    for i in range(34):
        y=-47+i*31;ln(-111,y,661,y+4,'321b19',.37,1.74);ln(-111,y-1,661,y+3,'f1b578',.29,1.02)
    ov(270,497,328,490,grad(18,91,502,691,'8a5432','ffd297','885337'))
    for i in range(21):
        ov(270,497,322-i*1.3,489-i*2,'49231a',.4,1.3)
    ov(270,498,293,450,grad(100,21,541,960,'723e33','e2bc87','a86f45'))
    for i in range(24):
        push(270,503,1)
        c.scale(1,1.52);c.rotate(i*15)
        path('M0 -145 L-51 -262 Q-18 -301 3 -298 L15 -280 Z',grad(-52,-286,16,-214,'fbddaf','b68458','8c5536'),.31);pop()
    dust(t,115,.38)
def infant(t,giggle=0,cry=0,bl=1,look=0,angle=0,warm=0,size=1.53):
    clothtop(t,warm)
    baby(t,272,356,size,giggle,cry,bl,look,angle)
    glow(472,173,220,'ffdd99',.18+.06*sin(t*3.3))
    for j in range(6):
        push(68+j*36+sin(t*.87+j)*13,130-j*19+16*cos(t*.68+j),1,14*j+15*cos(.7*t))
        ov(0,0,30,64,'43251e',.075)
        pop()
def holderSet(t,before=0,close=0):
    for i in (0,3,1,4,2,5):
        a=E(-1.+i*.31,1.4+i*.31,t)
        x0=[43,157,268,480,390,113][i];y0=[532,618,586,549,650,792][i]
        if i==5 and before:continue
        grip(t+i,i,x0,y0+227*(1-a),[.61,.78,.83,.68,.73,.93][i],28*close,close,[-18,-9,4,15,8,-17][i])
def mark(t,e=0):
    push(270,520,.96,-5)
    rect(-224,-207,451,413,'5b3624',.56,4)
    rect(-231,-211,449,408,grad(-114,-220,149,203,'e7cc92','fff0cb','f4d399'))
    rj=random.Random(91).uniform
    for _ in range(340):
        u=rj(-225,219);v=rj(-212,194);ln(u,v,u+rj(-3,4),v+2,'8c4d2e',.14,.82)
    u=E(.3,2.48,t)
    p=shape('M-121 34 Q-92 24 -68 -6 Q-117 -43 -88 -77 Q-77 -54 -29 -42 Q32 -31 31 -21 Q89 -72 123 -58 Q77 -39 63 -8 Q46 31 9 33 Q-17 32 -40 21 L-121 34')
    meas=s.PathMeasure(p,False);out=s.Path();meas.getSegment(0,u*meas.getLength(),out,True)
    c.drawPath(out,paint('81432a',.93,3.7))
    if u>.99:ov(37,-9,3.1,3.1,'834526',E(2.67,3.04,t))
    pop()
def visitA(t):
    if t<5:
        u=E(0,5,t);cam(270,480-u*32,1+.13*u);board(t,0,1);pop();dust(t,89,.6);showTitle(t,0)
    elif t<10:
        z=t-5
        board(t,0,.26);tint('060d17',.48)
        M.watch(243+26*sin(z*.39),549-40*E(.04,4.7,z),1.17+.17*E(0,4,z),-32+4*sin(z*.55),82,19,234+6*int(z),z*.58)
        dust(t,74,.66)
    elif t<24.5:
        j=np.searchsorted([14.1,17.6,20.5,22.83],t,side='right')
        z=t-[10,14.1,17.6,20.5,22.83][j]
        cam([234,281,260,282,267][j],455,1.23+.13*E(0,3.6,z));board(t,0,1)
        tint('070d1b',.49);pop()
        grip(t,int(j),[246,307,230,295,249][j]+12*sin(t*1.9),[454,387,479,382,396][j],[1.26,1.86,1.63,1.96,1.68][j]+.145*E(0,3,z),-165*E(.7,-.3,z),E(2.91,3.65,z),[-5,8,-13,4,-8][j])
        dust(t,79,.49)
    elif t<30.5:
        z=t-24.5
        cam(270,504-17*E(0,6,z),1.18-.14*E(0,6,z));board(t,0,.86)
        holderSet(z,1,0);pop()
    elif t<34.25:
        z=t-30.5;u=E(0,3.74,z)
        cam(270,376-44*u,1.64+.61*u);board(t,0,1-E(2.04,2.8,z))
        rect(270,268,2+11*u**5,338,'fff4bd',u*.86)
        glow(271,410,278,'ffecb3',u**3*.99);pop()
        tint('fff0cf',E(3.39,3.78,z)*.94)
    elif t<39.7:
        z=t-34.25;cam(263,392,1.31-.28*E(0,4.8,z))
        cry=E(.15,.6,z)*(.78+.2*cos(z*5.24))*(1-E(3.38,4.88,z))
        infant(z,0,cry,E(3.9,5.5,z),0,2.4*sin(1.8*z))
        pop();tint('ffefc3',.72*E(.46,0,z))
    elif t<44.45:
        z=t-39.7
        cam(270,519,1.06+.24*E(0,4.5,z));board(t,0)
        glow(270,419,204,'ffdb80',.29)
        holderSet(z+5,0,E(.27,1.1,z));pop()
    elif t<55.65:
        z=t-44.45
        cam(270,437-41*E(0,10,z),1.02+.17*E(0,10,z));infant(t,0,0,1-.95*flash(z,3.58,.11)-.97*flash(z,6.98,.127),4.3*sin(z*.99),-2.7*cos(z*.7))
        # Loose tags draw a grid of shadows across the quilt.
        for i in range(5):
            m0=E(.08+i*1.04,1.53+i*1.04,z)
            x=50+i*111+8*cos(z*2+i*5)
            rect(x-19,0,14,1010,'2b1020',m0*.17)
            rect(-40,270+95*i,685,10,'301522',m0*.12)
            h=[413,119,50,132,382][i];a=-294+(h+294)*m0
            placard(wish[i],x,a,.91,8*cos(2*z+i),1,0,i)
        pop();tint('121224',.17*E(3,7,z))
    elif t<61.5:
        z=t-55.65;cam(266,390,1.52-.17*E(0,6,z))
        infant(t,0,0,.91-.86*flash(z,2.93,.12),-4+9*E(.74,1.29,z),-4+10*E(1.02,2.7,z))
        push(-180+954*E(-.96,5.54,z),388-126*sin(.61*z),1.3,-14)
        a=34+44*sin(t*6.3)
        poly([(-84,12),(-11,-11),(20,-38),(39,-27),(4,-23),(-32,16)],'442123',.42)
        poly([(-68,9),(-115,-a),(-15,-9)],'442123',.36)
        poly([(-57,2),(-81,a),(-7,-11)],'442123',.42);pop();pop()
    elif t<68:
        z=t-61.5;clothtop(t)
        for i in range(5):placard(wish[i],85+93*i,205+15*cos(i),.67,10*sin(i),0,0,i)
        mark(z)
        paperbird(z,65+116*(z-2),714-121*(z-2),.85+z*.035,-21,1,1,E(1.58,2.3,z))
        dust(t,154,.5)
    else:endcard(t-68,0)
    vignette(.22)
