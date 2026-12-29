# 第四集。幼童的脸、眼睛、穿着与固定识别物。面部三个层次独立运动。
def gl(t,a,b,w=.29):
    return E(a,a+w,t)*E(b,b-w,t)
def blip(t,*marks):
    return max(0.,1-max([flash(t,p,.095) for p in marks]+[0]))
def shinePin(u,v,angle=0):
    push(u,v,1,angle)
    ln(-21,1.7,21,1.7,'130f21',.87,6.1)
    ln(-21,0,21,0,'d58327',1,5)
    ln(-21,-.83,20,-.83,'ffda60',1,3.39)
    ln(-19,-1.44,18,-1.44,'fff1ab',1,1.27)
    ov(19,-.74,2.38,2.38,'ffe089');pop()
def drop4(x,y,w,h,a):
    if a<.009:return
    push(x,y,w/6)
    c.scale(1,h/w*.69)
    p='M0 -9 C0 -5 -7 0 -5 5 C-4 11 6 9 5 3 Q4 -1 0 -9Z'
    path(p,grad(0,-5,3,8,('fdfcd8',.75),('bce2e6',.78),('61a2b4',.86)),a)
    path(p,'643226',.49*a,.58);path('M-2 -1 Q-5 3 -2 5','fffde4',.93*a,1.46)
    ov(2.26,4.58,1.22,1.14,'fff9c9',a);pop()
def cherub(t,boy,dx=0,dy=0,joy=0,hurt=0,shut=0,op=0,tear=0,flow=0,angle=0,nod=0,wind=0,bl=1):
    # Children share the eye construction of the infant cels. The gaze precedes a head turn.
    push(1.31*dx,4*nod+.55*sin(2.19*t),1,angle+.81*sin(1.67*t))
    face='M-88 -26 C-84 -94 64 -119 86 -30 L89 13 C99 53 52 85 18 91 Q-3 97 -31 88 C-82 71 -96 45 -89 14Z'
    hair=grad(-52,-112,62,74,'49232a' if not boy else '45302d','261a26','111421','181422')
    if not boy:
        push(0,-48,1,wind*4.5+.93*sin(1.94*t))
        path('M-101 33 Q-103 -62 -28 -65 Q99 -77 102 38 Q108 98 122 125 Q82 145 39 124 L-33 139 Q-91 144 -121 119 Q-108 107 -101 33Z',hair)
        path('M-103 41 Q-107 105 -117 118 Q-87 134 -58 129 M104 69 Q107 113 119 124 L99 129','fab466',.77,1.13)
        for d in (-1,1):
            push();c.scale(d,1)
            path('M102 109 Q97 101 91 72 Q89 91 99 125 L104 131 L87 127 Q78 81 82 74','8c5140',.52)
            pop()
        pop()
    for d in (-1,1):
        push();c.scale(d,1)
        ov(87,16,14,18.9,'6b342a');ov(86.5,16,13.7,17.8,grad(86,1,90,34,'ffd394','ed955a','b3543b'))
        path('M90 9 Q100 3 96 17 Q91 22 92 25 M94 15 Q89 11 88 20','994126',.79,1.37);pop()
    strokeFill(face,grad(-79,-60,65,85,'af593c','ffbf79','ffc088','df8851'),'62282a',1.47)
    c.save();c.clipPath(shape(face),doAntiAlias=True)
    glow(-21,4,118,'fff2bf',.37);glow(-56,17,58,'ffe999',.2);glow(7,62,65,'ffda93',.32)
    path('M-99 1 L-74 43 Q-51 79 -6 86 Q25 92 68 58 L96 35 L84 105 L-90 110Z','b64c2e',.22)
    path('M-93 7 Q-78 74 -22 85 Q-71 81 -99 45 M58 70 Q78 59 88 39 Q92 45 84 56Z','ffde93',.83)
    if not boy:
        path('M-93 -53 L89 -80 L91 29 L74 -34 L27 -26 L20 -43 L21 -27 L-9 -23 L-11 -33 L-15 -22 L-64 -21 L-74 -31 L-85 17Z','ab4c2a',.23)
    else:
        path('M-90 -79 L96 -73 L91 20 L69 -36 L61 -28 Q48 -28 32 -49 Q26 -27 -6 -21 L5 -33 Q-31 -13 -55 -22 L-46 -32 L-76 -20 L-83 11Z','983520',.21)
    push(1.18*dx,1.7*nod+.47*dy)
    for d in (-1,1):
        glow(60*d,35,33,'f05237',.47+.17*hurt)
        for j in range(4):ln(d*(49+5.6*j),34+j%2*2,d*(47+5.6*j),39+j%2*2,'c55639',.58,.87)
        v=1.13 if boy else 1.18
        push(37*d,6,v)
        c.save();c.clipRect(s.Rect.MakeLTRB(-29,-19,29,21))
        jointEye(1.,0,0,bl*(1-shut)*(1-.19*hurt),dx,dy,joy*.59,d);pop()
        push(0,-22-hurt*2,1,d*(hurt*18+joy*-5.1));c.scale(d,1)
        path('M-16 2 Q-17 -1 -14 -2 Q3 -8 17 2 Q5 -2 -9 1Z','512222',.94)
        if boy:path('M-15 1 Q0 -4 14 1','512122',.71,1.98)
        pop()
        if tear>0:
            a=tear*(.83+.14*cos(t*3.3+d))
            s0=1-shut
            stroke(-13*d,6+2*s0,-5*d,7+7*s0,6*d,8+7*s0,15*d,4+3*s0,'e1fcf2',a,2.01)
            ov(d*12,7+3*s0,3.7,2.03,'fffddb',a)
            fall=sat(flow*1.16-(.26 if d>0 else 0))
            if fall>0:
                h=9+53*fall;w=d*(11-11*fall)
                stroke(12*d,7+3*s0,16*d,18,10*d,7+30*fall,w,h,'e1fcf9',.54*a,2.87)
                stroke(12*d,7+3*s0,15*d,18,10*d,7+30*fall,w,h,'fffde3',.81*a,.83)
                drop4(w,h,4,7,a)
        pop()
    path('M-1 23 Q-6 30 0 31 L5 30','b15631',.86,1.21)
    ov(-2,23,2.41,1.55,'fff2b4')
    if not boy:ov(65,28,1.13,1.08,'923d2e',.86)
    width=11+6.3*joy+3*hurt+6*op
    ys=54-4.2*joy+3*hurt
    ctr=56+7.4*joy-7.6*hurt+1.06*sin(t*16)*hurt-6*op
    lip=s.Path().moveTo(-width,ys).quadTo(0,ctr,width,ys).quadTo(1,ctr+4.01+20*op+3*joy,-width,ys)
    c.drawPath(lip,paint('76282a'));c.drawPath(lip,paint('7e3027',.92,.78))
    if op>.17:
        c.save();c.clipPath(lip,doAntiAlias=True)
        ov(0,.5*(ctr+ys)+4.94+9*op,12,3.9,'ef8762');ov(-2,ys-4.28-4*hurt,22,3.67,'ffe6ad',.81);pop()
    ln(-3,62+6*op,4,62+6*op,'ffe5a7',.85,1.5)
    pop();pop()
    if boy:
        lock='M-86 12 Q-100 -29 -91 -65 L-106 -60 Q-94 -85 -60 -100 L-74 -110 Q-51 -122 -15 -118 Q-3 -138 18 -141 Q8 -132 10 -119 Q42 -122 61 -110 L56 -105 Q83 -103 99 -74 L91 -75 Q108 -50 87 13 L77 -34 L69 -48 L62 -35 Q41 -41 33 -60 Q27 -34 -7 -28 L4 -41 Q-17 -18 -56 -29 L-46 -39 L-76 -29Z'
    else:
        lock='M-92 23 Q-119 -49 -84 -92 Q-51 -133 -1 -127 Q61 -130 88 -87 Q105 -62 101 -6 L96 56 L82 78 L83 19 L73 -40 Q56 -33 30 -32 L21 -51 L22 -34 L-10 -31 L-14 -47 L-19 -29 L-61 -30 L-69 -42 L-79 -28 L-84 41 L-87 72 L-99 60Z'
    strokeFill(lock,hair,'351922',1.15)
    c.save();c.clipPath(shape(lock),doAntiAlias=True)
    for j in range(17):
        u=-88+11*j
        stroke(14+u*.33,-126,2+.86*u,-108,u-3,-73,u-4+12*sin(j*33),-29+5*sin(j),'de8d50',.18+.14*abs(sin(j)),.68+abs(cos(3*j))*.64)
    path('M-90 -68 Q-73 -94 -30 -93 L-42 -88 Q-19 -91 7 -83 Q-30 -84 -67 -71 L-60 -77Z','cf7554',.21)
    path('M42 -86 Q80 -75 95 -39 L83 -54 L84 -43 Q79 -64 42 -86','bc6441',.21)
    if boy:
        path('M3 -112 Q-24 -92 -48 -87 M-86 -66 Q-61 -81 -33 -85 M27 -75 Q5 -39 -33 -32 M45 -72 Q47 -55 66 -42','ffbe72',.39,.96)
    else:
        path('M-56 -113 Q-1 -130 42 -107 M63 -95 Q91 -70 91 -9 M69 -68 Q72 -43 68 -31 M53 -61 L51 -43','fbb06c',.39,1.12)
    pop()
    path('M-91 -69 Q-80 -100 -26 -113 M-69 -96 Q-48 -114 -14 -115 M63 -97 Q88 -79 93 -56','ffcb78',.81,1.5)
    if not boy:
        shinePin(-69,-57,-23);shinePin(-67,-45,-23)
        star(-78,-44,1.38,.31+.51*flash(t%4.6,1.8,.25))
    else:
        path('M-18 -111 Q-18 -130 8 -141 L3 -134 Q-12 -124 -13 -110','e69552',.73)
        path('M-24 -105 Q-32 -120 -45 -120 Q-29 -114 -25 -99','57332d')
    pop()

def frog4(x,y,k=1,blue=True):
    push(x,y,k)
    q='193748' if blue else '812620'
    path('M-11 0 L7 0 Q15 -9 18 -4 Q21 2 9 0 Q22 0 18 5 Q15 9 7 0 M-9 0 Q-18 9 -19 4 Q-23 0 -9 0 Q-22 0 -19 -4 Q-16 -9 -9 0',q,1,2.72)
    ln(-12,-1,9,-1,'fcd27d',.6,.82);ov(1,0,3.4,3.98,q);ov(0,-.81,1.82,1.67,'daa54b',.86);pop()
def kidCloth(boy):
    if boy:return ('814925','cd803e','f0b963','edb35b','9f592f')
    return ('132035','214053','40666b','345563','172d3b')
def torso(t,boy,wind=0):
    # 固定衣领坐标。星落在右侧衣襟，和抬手时的肘部独立。
    palette=kidCloth(boy)
    st='M-86 124 Q-82 101 -43 83 L-22 71 L24 69 L39 80 Q80 92 87 119 L75 176 L95 257 Q13 278 -95 258 L-78 152Z'
    strokeFill(st,grad(-93,141,96,173,*palette),'381e21',1.27)
    path('M-81 127 Q-67 123 -62 145 L-57 223 L-80 211Z M80 124 Q67 153 54 142 L75 225 L62 235 L85 247Z M-94 257 Q-43 241 9 258 Q60 261 91 245 L97 265 L-89 268Z','281721',.17)
    path('M-73 162 Q-72 180 -54 174 M-85 246 Q-9 265 90 247 M-88 255 Q-9 272 89 255','ffcf7f',.61,.99)
    rect(-22,33,44,71,grad(0,61,0,104,'753728','e99959'),1,7)
    if boy:
        path('M-50 84 Q-14 106 3 103 L43 81 L53 94 Q40 107 8 120 L8 262 L-4 262 L-4 120 L-53 98Z',grad(-50,93,45,104,'162233','315066','1f2e41'))
        path('M-46 91 Q4 126 48 89 M3 113 L3 258','ffe0a1',.75,1.04)
        for j in range(4):frog4(1,134+32*j,.83,True)
        path('M26 164 L62 163 L62 185 Q59 198 44 198 Q26 196 26 186Z','8c4d2b',.61,.98)
        ln(26,167,62,166,'ffc97a',.97,1.27)
        path('M30 191 L40 180 L44 186 L51 177 L59 190','234354',.72,1.02)
    else:
        for j in range(14):
            x=(30+j*73)%135-62;y=139+j*23%115
            stitch(x,y,.29+.07*sin(j*11),j*72,'b7c6a1',.63)
        path('M-46 95 L51 140 L57 188 L76 253 M-44 90 L55 136 L61 187 L79 251','f0b15d',.92,1.16)
        for i in range(3):frog4(52+i*5,142+i*33,.62,False)
        push(-39,97,1,6*wind+3.6*sin(t*1.57))
        path('M0 2 Q-21 30 -8 96 L6 85 L24 91 Q5 59 17 18Z',grad(-10,7,14,15,'731c20','cd3723','9a1e1e'))
        path('M-4 22 Q-11 61 -8 94 M-9 84 L6 74 L19 81','ffb352',.87,1.1)
        stitch(4,65,.48,0,'ffbd73',.94);pop()
        path('M-52 73 Q-15 89 47 73 L51 102 Q26 118 -25 117 Q-42 117 -56 94Z',grad(-46,89,48,109,'851d1c','ce4122','aa231e','701b23'))
        path('M-48 95 Q-17 118 48 94 M-27 110 Q-6 108 18 104','ff994a',.72,1.37)
        ov(-38,103,13,11,'aa2b23');path('M-50 104 Q-46 93 -33 96','ffbc6d',.8,1.8)
def childBust(t,x,y,k,boy,turn=0,shift=0,wind=0,**mood):
    push(x,y+2.7*sin(t*2.34),k,turn)
    torso(t,boy,wind)
    cherub(t,boy,wind=wind,**mood)
    pop()
