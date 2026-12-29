# 第三集。三地互相借光，同一扇窗三次出现。
titles=['出生礼','接班人','摇篮曲']
dur=[64,68,64]
blurb=['同一扇窗下，天一齐亮了。','那年没穿上的，袖子还很长。','后来，谁也没唱完。']
shots=[
[2,6.33,10.38,14.26,17.8,21.48,25.38,29.41,33.2,37.4,41.9,45.12,49.93,53.1,56.84,59.24,62],
[2,6.78,11.1,15.7,18.7,22.6,27.9,31.57,35.56,39.76,43.57,47.1,51.8,55.45,58.83,62.6,66],
[2,6.8,10.4,13.26,17.5,22.3,26.54,30.32,34.56,37.24,41.75,45.6,49.7,53.55,56.45,59.6,62]]
bg=[s.Image.open(str(here/(nm+'.png'))) for nm in ['三扇窗','旧制服','隔院月']]
assert all(bg)
def board(t,i,zone=0):
    raw(i)
    if i==0:
        glow(31,285,87,'ffab38',.29+.07*sin(6*t))
        glow(148+58*sin(.41*t),326,281,'ffe19d',.203+.064*sin(1.58*t))
        # 三扇窗下三块互相重叠的光，跟着枝叶颤动
        for j in range(3):
            x=82+151*j
            push(x,575,1,-.9+1.03*sin(.72*t+j))
            p='M0 0 L103 0 L45 350 L-166 350Z'
            path(p,grad(25,-1,0,350,('ffedaf',.14),('efeecb',.07),('d0ecff',0)))
            pop()
        if zone:tint('071732',zone*.57)
    if i==1:
        glow(36,323,122,'ff9029',.39+.06*sin(t*5.09))
        glow(362,190,112,'aeedff',.24+.06*cos(t))
        c.save();c.clipRect(s.Rect.MakeLTRB(153,147,397,368))
        for j in range(18):
            x=156+j*53%137;y=181+(j*71)%159
            push(x,y,.58,115+11*sin(.92*t+j)+j*36)
            path('M0 0 Q8 -29 29 -41 Q12 -14 0 0','102232',.45);pop()
        pop()
        glow(61,689,195,'ff9e31',.14+.028*sin(t*2.6))
        if zone:tint('08172d',.42*zone)
    if i==2:
        glow(357,59,127,'fff5c6',.25+.073*cos(.37*t))
        for j in range(2):
            x=86+419*j; y=430+19*j
            glow(x,y,127,'ff982e',.4+.068*sin(1.7*t+j))
        for j in range(17):
            x=309+4.56*j;y=194+19*(j%4)/4
            ln(x,y,x+6.2*sin(1.18*t+j),y,'ffeaa9',.47+.31*cos(3*t+j),.97)
        if zone:tint('080e2b',zone*.37)
def tiltPetal(x,y,k,rot,alpha=1):
    push(x,y,k,rot)
    path('M0 9 C-9 1 -7 -9 -2 -8 L0 -6 Q4 -12 7 -5 Q11 2 0 9Z',grad(1,-6,1,10,'fff3c8','fbbca8','b04147'),alpha)
    path('M-4 -6 Q-4 2 0 8 M3 -6 L0 4','fff3eb',.8*alpha,.87)
    pop()
def airkin(t,n=37,p=.67):
    for j in range(n):
        a=t*(.41+j%4*.08)+j*49
        x=273+233*sin(j*18.47)+22*sin(a)
        y=146+(j*431)%626+24*cos(a*.61)+11*sin(2*a)
        b=(.55+.42*cos(2.2*a))*p
        glow(x,y,8.1+(j%3)*2.4,'ffdf53',.64*b)
        ov(x,y,1.43,1.63,'ffffb9',b)
def end3(t,e):
    if t<dur[e]-4:dust(t,[127,96,84][e],.52 if e<2 else .43)
    vignette([.206,.24,.16][e]);frameEnd(t,e)
def freshwood(t,i):
    c.drawImageRect(secondBG[i],s.Rect.MakeWH(540,960),s.SamplingOptions(s.FilterMode.kLinear))
def floatcam(t,start,end,x0,y0,scale,x1,y1,endk,a=0,b=0):
    q=E(start,end,t);cam(L(x0,x1,q),L(y0,y1,q),L(scale,endk,q),L(a,b,q))
def polishButton(x,y,r,q=0,ang=0):
    push(x,y,r,ang)
    ov(.13,.23,1.11,1.04,'110d1b',.53)
    ov(0,0,1,1,grad(-.85,-.8,.7,.79,'79401f','e9a74f','f9d984','7f4023'))
    ov(0,0,.76,.76,'64361f',.8,.13)
    ov(0,0,.63,.63,'f9c765',.95,.092)
    if q:
        for i in [-1,1]:ov(i*.28,0,.117,.169,'351e23')
        ln(-.29,0,.29,0,'ffeea1',.88,.092)
    else:
        path('M0 -0.55 L0.12 -0.13 L0.55 0 L0.12 0.13 L0 0.55 L-0.12 0.13 L-0.55 0 L-0.12 -0.13Z','71401c',.85)
    path('M-0.88 -0.21 Q-0.76 -0.87 -0.04 -0.92','ffefbf',.84,.13)
    pop()
def showTitle(t,e,y=798):
    p=E(.44,1.39,t)*E(4.83,4.0,t)
    if p<.006:return
    rect(-20,y-259,600,550,grad(0,y-257,0,y+143,('020916',0),('061323',.66),('040e1b',.84)),p)
    label(epnames[e]+'  ·  第一季',270,y-95,16,'edd7a9',p,4,'STSONG')
    title(titles[e],270,y+7-9*p,81,p)
    label('第三集',270,y+47,15,'fbd5a1',p,7,'STKAITI')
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
    title(titles[e],270,477,94,a)
    ln(204,539,259,539,'eac293',.68*a,.76);ln(281,539,336,539,'eac293',.68*a,.76)
    poly([(270,535),(274,539),(270,543),(266,539)],'f8c77f',a)
    label(epnames[e]+'  ·  第一季',270,595,22,'fbe8c3',a,2)
    label(season[e]+'   第三集',270,638,17,'ecd8ac',a,3,'STSONG')
