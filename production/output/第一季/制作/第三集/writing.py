# 以笔尖为接触点重建书写动作。勾线笔单独画受力的锋尖，指腕只做真实的移位与转动。
def oldhand(t,x,y,k,tilt,hold=True,force=.4,table=False):
    pivot=tilt*.63-7.51+.72*sin(1.52*t)
    if t<8:
        pivot-=3
        y+=8
        x+=10
        k*=.782
    flex=force*(.63+.28*sin(3.16*t))
    push(x,y,.376*k,pivot)
    # 笔毫单独承力。提腕时回直，落笔时弯向运笔反方向。
    dx=8*flex;dy=17*flex
    push(-261+dx,-1011+dy)
    inkHand(t,flex);pop()
    p=s.Path().moveTo(-1.16*flex,0).cubicTo(1-17*flex,-27,1-13*flex,-92+dy,15+dx,-142+dy).lineTo(51+dx,-135+dy).cubicTo(45+dx,-63+dy,14+dx,-24,4.86*flex,0).close()
    c.drawPath(p,paint(grad(11,-127,40,-119,'201619','452e23','22191f','130f19')))
    c.save();c.clipPath(p,doAntiAlias=True)
    for j in range(7):
        v=12+dx+4.17*j
        stroke(v,-144+dy,v-12,-77+dy,j*1.84-10*flex,-34,0,0,'bf8c5a',.18+.07*sin(j),1.68)
    pop()
    if flex>.28:ov(1,-1,4.5*flex,2.12*flex,'1b121b',.94)
    pop()
def crayonMark(t):
    j0=sat((t-1.07)/2.12)*7
    X,Y=kidStroke[0][0]
    for j,points in enumerate(kidStroke):
        if j>j0:break
        n=len(points)-1
        v=sat((j0-j)/.72)*n
        for m0 in range(n):
            u=sat(v-m0);a,b=points[m0];x,y=points[m0+1]
            X=L(a,x,u);Y=L(b,y,u)
            if u>0:ln(a,b,X,Y,'583125',.98,1.7)
            if u<1:break
        if j<6 and j0-j>.72:
            X=L(X,kidStroke[j+1][0][0],E(.72,1,j0-j));Y=L(Y,kidStroke[j+1][0][1],E(.72,1,j0-j))
    a=E(.97,-.11,t);r=E(3.21,5.18,t)
    X+=267*a+501*r;Y+=106*a-114*r-18*flash(t,3.6,.25)
    # 单独的画笔姿势。前臂绕手腕按笔尖的路径偏转，笔尖抬起时投影和纸面分开。
    up=max(a,r,flash(t,3.39,.15),sin(pi*sat(((j0%1)-.72)/.28)) if j0<7 else 0)
    tilt=22+.63*sin(t*3.06)+sin(j0*1.82)*1.32+1.63*up+13*a+14*r
    push(X+2+up*3,Y+3+up*3,.181,tilt)
    ov(516,-259,488,242,'5e1f18',.13);ov(317,-115,252,78,'612315',.11);pop()
    push(X,Y-3.6*up,.181,tilt)
    c.translate(-170,-918)
    childHand(t,up);pop()
if edition==1:
    wideDrawing=drawing
    def drawing(t,fold=0,finish=False):
        if finish:
            wideDrawing(t,fold,True);return
        p=E(.08,1.39,t)*(1-E(3.57,5.7,t))
        cam(270-49*p,480+34*p,1.032+.42*p)
        wideDrawing(t);pop()
