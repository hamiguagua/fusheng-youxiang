# 手腕为局部原点。每一指都有各自的近节、末节、指甲和关节弯折。
def ribbon4(a,b,c0,r1,r2,colors,edge,wd=1):
    ax,ay=a;bx,by=b;cx,cy=c0
    w=degrees(atan2(cy-ay,cx-ax))-90
    push(ax,ay,1,w)
    theta=-radians(w)
    X=(bx-ax)*cos(theta)-(by-ay)*sin(theta)
    Y=(bx-ax)*sin(theta)+(by-ay)*cos(theta)
    h=hypot(cx-ax,cy-ay)
    r=.5*(r1+r2)
    q=s.Path().moveTo(-r1,0).cubicTo(-r1,-r1*1.3,r1,-r1*1.3,r1,0)
    q.quadTo(X+r,Y,r2,h).cubicTo(r2,h+r2*.74,-r2,h+r2*.74,-r2,h).quadTo(X-r,Y,-r1,0).close()
    c.drawPath(q,paint(grad(-r,0,r,h*.1,*colors)));c.drawPath(q,paint(edge,.9,wd))
    c.save();c.clipPath(q,doAntiAlias=True)
    p=s.Path().moveTo(-r1*.76,-r1*.6).quadTo(X-r*.8,Y,-r2*.82,h)
    c.drawPath(p,paint('ffcf87',.43,1.5))
    p=s.Path().moveTo(-r*.57,h*.39).quadTo(X-r*.33,h*.61,r*.84,h*.57).quadTo(X,h*.66,-r*.57,h*.39)
    c.drawPath(p,paint('180e23',.171))
    p=s.Path().moveTo(r2*.89,h*.83).quadTo(0,h*.78,-r2,h*.62)
    c.drawPath(p,paint('fbdda1',.33,1.09))
    pop();pop()
def jacket4(t,boy,d,u=0,curl=False):
    push();c.scale(d,1)
    ribbon4((65,119),(107+18*u,148),(99+17*u,222+4*cos(t*2)),26,25,kidCloth(boy),'45272a')
    if not curl:ribbon4((99+17*u,222),(99+10*u,257),(102+6*u,423),25,22,kidCloth(boy),'45272a')
    if boy:
        path('M84 133 Q88 159 108 165 L88 161Z','8f4f2b',.42)
    else:
        stitch(107,186,.38,9,'f9cf91',.75);stitch(95,214,.32,-7,'f9cf91',.75)
    pop()
def cuff4(x,y,k,angle,boy=0,extent=0):
    push(x,y,k,angle)
    pal=[kidCloth(False),kidCloth(True),('172534','244149','496e6b','345859','132035'),('61262a','98412c','c25e34','a04230','5e2b2b')][int(boy)]
    if extent:
        end=extent
        q=s.Path().moveTo(-41,10).quadTo(-58,68,-69,end).lineTo(63,end).quadTo(61,83,43,10).close()
        c.drawPath(q,paint(grad(-63,23,61,31,*pal)));c.drawPath(q,paint('241623',.8,1.73))
        path('M-47 40 Q-18 69 46 38 Q-2 71 -44 56 L-49 98Z M41 45 Q23 117 43 168 Q11 129 26 101Z','140f20',.22)
        path('M-38 57 Q-52 83 -52 165 M47 59 Q58 110 52 136','ffe49e',.52,1.54)
        for i in range(4):
            if boy!=2:stitch(-18+i%2*39,86+38*i,.65,i*37,'ffdb88',.54)
    st='M-43 -4 Q1 4 42 -4 L46 24 Q7 37 -47 26Z'
    strokeFill(st,grad(-44,11,46,17,*pal),'46222a',1.32)
    if boy==1:
        path('M-43 -4 Q0 5 43 -5 L44 6 Q0 13 -42 7Z','263b48')
    else:
        path('M-43 -3 Q0 5 43 -4 L44 2 Q0 10 -42 3Z',grad(-44,0,44,4,'bd7131','ffdc7d','c1843c'))
    path('M-45 19 Q1 31 45 18 M-43 7 Q0 16 42 6','ffce77',.86,1.46)
    for i in range(-3,4):
        x=i*11;y=18-4*(i/3)**2
        poly([(x-4,y),(x,y-4.2),(x+4,y),(x,y+4.2),(x-4,y)],'f7d28e',.79,1.03)
    pop()
def fingertip4(i,a,b,u,fold,adult=False):
    x,y=a;xx,yy=b
    # 在指根处旋转，最后一个关节单独向内收。
    th=degrees(atan2(xx-x,y-yy))
    h=hypot(yy-y,xx-x)
    r=[9.43,9.69,8.93,7.67,11.62][i]
    push(x,y,1,th)
    curl=fold*(1 if i!=0 else -.17)
    slant=(1 if i in [1,2,3] else -1)*(.47+fold*1.23)
    end=r*(.79+.13*fold)
    q=s.Path().moveTo(-r*1.09,7).quadTo(-r*1.14,-h*.31,-r,-h*.52).quadTo(-r*.92,-h*.68,-end+slant,-h)
    q.cubicTo(-end+slant,-h-end*1.21,end+slant,-h-end*1.3,end+slant,-h)
    q.quadTo(r+.71,-h*.44,r*.99,-h*.42).quadTo(r*1.11,-h*.27,r*1.1,5).close()
    c.drawPath(q,paint(grad(-r,0,r,-1,'d87d50','ffd18b','ffd798','f1a365','d97849')))
    c.drawPath(q,paint('833424',.89,1.18))
    if h>13:
        y1=-h*.55
        stroke(-.64*r,y1,0,y1-1.1,.21*r,y1-.72,r*.62,y1+.34,'ae5030',.67,.94)
        if h>29:
            ln(-.41*r,y1+2.1,r*.27,y1+2.17,'ab452b',.68,.74)
            stroke(-r*.5,-h*.76,-r*.3,-h*.79,r*.31,-h*.78,r*.47,-h*.75,'af4d31',.63,.77)
        pathx=s.Path().moveTo(-r*.74,-h*.28).quadTo(-r*.67,-h*.62,-end*.84,-h)
        c.drawPath(pathx,paint('fff2b3',.87,1.36))
    nail(slant,-h+.64,end*1.43,min(end*(1.55-.4*curl),h*.84),.7,adult,.89)
    pop()
def hand4(t,x,y,k,ang,d=1,close=0,spread=0,point=0,adult=False,shade=False):
    push(x,y,k,ang);c.scale(d,1)
    if shade:
        ov(-1,-46,39,52,'39121c',.21);ov(1,-95,36,27,'43131a',.23);pop();return
    v=close
    for i in [3,2,1,0]:
        u=E(.03*(3-i),1-.043*i,v)
        z=E(.0,1.,point) if i>0 else 0
        yb=[-75,-78,-74,-65][i]
        xt=[-37,-10,16,43][i]+[-14,-5,4,13][i]*spread
        yt=[-126,-137,-128,-102][i]
        x0=[-27,-8,11,28][i];y0=yb+6.1*u
        xx=L(xt,x0+[2,2,-1,-6][i],u);yy=L(yt,yb-[23,19,12,9][i],u)
        xx=L(xx,x0+[0,5,9,9][i],z);yy=L(yy,yb-[0,26,19,13][i],z)
        fingertip4(i,(x0,y0),(xx,yy),u,max(u,z),adult)
    st='M-26 9 Q-24 -6 -35 -25 Q-43 -43 -40 -61 Q-37 -77 -28 -78 Q-17 -74 -8 -80 Q1 -75 12 -76 Q19 -70 29 -70 Q41 -69 38 -51 Q38 -28 29 -12 L27 10Z'
    path(st,grad(-40,-53,36,-28,'e58a50','ffc97d','f8bd7b','cb6942'))
    path('M-26 9 Q-24 -6 -35 -25 Q-43 -43 -40 -61 Q-37 -74 -37 -75 M37 -62 Q42 -41 29 -12 L27 10','7f3022',.89,1.31)
    path('M9 -70 Q11 -50 10 -26 Q16 -65 15 -69 M-12 -75 L-8 -44 Q-6 -58 -7 -75 M27 -62 L20 -33 Q30 -48 31 -65','bd5e39',.21)
    path('M-30 -61 Q-36 -52 -31 -34 M-22 -64 Q-20 -38 -15 -31 M6 -64 L4 -43','ffe2a3',.69,1.29)
    for i,(a,b) in enumerate([(-27,-70),(-9,-72),(11,-69),(28,-63)]):
        stroke(a-4,b+2,a-2,b-2,a+3,b-.7,a+5,b,'a04124',.46+.39*v,.99)
    # 拇指根从掌侧连续生出，指节围绕虎口轻微内旋。
    a=E(0,1,close+.8*point)
    push(-28,-28,1,16*a-9*spread)
    q='M7 12 Q-1 10 -11 1 L-31 -22 Q-41 -35 -33 -41 Q-26 -47 -17 -36 L-2 -21 Q4 -18 7 -12Z'
    path(q,grad(-25,-39,-7,3,'ffe0a1','f9b274','d67b49'))
    path('M3 12 Q-1 10 -11 1 L-31 -22 Q-41 -35 -33 -41 Q-26 -47 -17 -36 Q-6 -23 3 -18','7c3020',.92,1.33)
    path('M-30 -39 Q-24 -42 -18 -33 L-12 -26 M-32 -28 Q-20 -13 -15 -9','ffe5ac',.91,1.31)
    nail(-26,-32,12.4,14.3,-43,adult,.94)
    path('M-21 -14 Q-18 -18 -13 -19 M-21 -10 L-15 -14 M-8 1 Q-4 -3 3 -3','a0442c',.71,1.09);pop()
    path('M-27 -9 Q0 -1 28 -11 L27 4 L-26 4Z','7e3025',.18)
    pop()
def fullHand(t,x,y,k,ang,d,boy=0,close=0,spread=0,point=0,extent=470):
    hand4(t,x,y,k,ang,d,close,spread,point,boy>1)
    cuff4(x,y,k,ang,boy,extent)
def sleevePortrait(t,x,y,k,boy,turn=0,wind=0,bend=False,**mood):
    push(x,y+2.7*sin(t*2.34),k,turn)
    path('M-76 212 L-86 429 L-4 429 L0 289 L7 429 L86 429 L79 215Z',grad(-78,272,77,273,'121826','29364a','151c2b','314054','181928'))
    for d in [-1,1]:jacket4(t,boy,d,0,bend and d==-1)
    torso(t,boy,wind)
    cherub(t,boy,wind=wind,**mood);pop()
