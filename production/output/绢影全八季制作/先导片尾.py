# 钟声落到江面。开场那张纸成为一只折鸟，向画外飞去。
def titleEnd(t):
 global T0
 T0=t
 u=E(0,5.8,t)
 stageSilk(12,5.6+t*.94,.12)
 tint('080910',.26+.13*u)
 rect(-4,36,548,720,rainbow(0,36,0,755,('080911',0.),('110e0e',.38),('130d0d',.81),('0d0b0c',.61),('0c0a0b',.04)))
 q=E(.08,.96,t)
 # 一圈极细的黄铜，先露上半圈，再倒映于水。
 X,Y=268,354
 for r,w,opacity in [(139,.73,.6),(142,.43,.35),(146,1.,.1)]:
  ctx0=c
  c.drawArc(s.Rect.MakeLTRB(X-r,Y-r,X+r,Y+r),-100+5*t,355*E(.07,2.36,t),False,paint('dfa259',opacity*q,w))
 for i in range(48):
  w=sin(13*i)
  phi=6.283*(.02*t+i/48)
  x=X+(142+w*3)*cos(phi);y=Y+(142+w*3)*sin(phi)
  ov(x,y,.49+.32*w,.68,'ecad57',q*(.4+.31*cos(t*1.6+i)))
 for j in range(6):
  x=52+(j*172+36*t+17*sin(1.32*t+j))%542
  y=(159*j+39*t+8*sin(j*4.7+.97*t))%1010
  leaf(x,y,.18+.051*(j%3),j*67+t*23.3,j+t,True)
 # 江面两抹月光
 glow(X,Y+21,154,'fdb646',.071*q)
 for j in range(15):
  x=265+(51+3*j)*cos(j*4.67+.7*t);y=765+3.1*j+4*sin(t*1.3+j)
  h=10+8*sin(t*1.3+3*j)
  stroke(x-h,y,x-5,y+.67,x+4,y-.74,x+h,y,'febf65',q*(.18+.12*cos(t+j)),.72)
 # 题字与这套电影的片尾共用字形
 push(270,447,1.036-.056*E(.24,5,t));c.translate(-270,-447)
 a=E(.38,1.36,t)
 scriptSilk('浮生有相',270,476+6.5*(1-a),114,a)
 pop()
 b=E(1.32,2.12,t)
 for sign in [-1,1]:
  ln(270+sign*8,538,270+sign*(8+b*62),538,'e6bc79',.78*b,.82)
 path('M266 538 L270 534 L274 538 L270 542Z','e5b16b',b)
 label('纸上身    一身轻重    恰逢春',270,601+3*(1-b),22,'f0d398',b,2.25,'STKAITI')
 # 同一张纸两个独立的折翼，穿过金环后远去
 w=E(.06,4.94,t)
 px=-52+653*w;py=346-64*sin(pi*w)-16*w+8*sin(t*4.29)
 paperbird(t,px,py,.71-.37*w,-11+13*w,1.,1,q)
 glow(px,py,29,'ffd17e',.21*q)
 for j in range(22):
  h=(.15*t+.13*j)%1
  ov(px-84*h,py+17*h+4*sin(t+j*3.4),1.0-.76*h,.99-.73*h,'f5ba60',.61*(1-h)*q)
 vignette(.12)
