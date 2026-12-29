# 每只脚围绕足底坐标单独支撑。速度取自角色在这个镜头内的轨迹。
def stride(t,person,x,y,k,ph,travel,adult,boy):
 curve=liveTrack.curves.get((J,liveTrack.id))
 if abs(travel)<.001 or k<.05 or curve is None:return None,ph,travel,0.
 xs,ys,start,end,vel=curve
 def at(tp):return float(xs(max(start,min(end,tp))))
 now=T0
 v=(at(now+.092)-at(now-.092))/.184
 v2=(at(now+.187)-at(now-.187))/.374
 sp=abs(v)*.64+abs(v2)*.36
 # 大幅横向移动缩短周期，原地人物保持身体的起伏但不作踏空步。
 speed=5.79+min(4.66,vel*.0164)
 ph=(now-start)*speed+.32*int(boy)+.531*(N%7)+.581*(ord(person)%4)
 q=E(.85,18.,sp)
 if vel<.48:q=.16
 travel=sat(travel)*(.09+.91*q)
 direction=.98*tanh((v*.65+v2*.35)/92.)
 rest=(42 if boy else 39) if adult else 38
 targets={};strideLen=136 if adult else 109
 for n in (-1,1):
  a=(ph+(.0 if n==1 else pi))%(2*pi)
  if a>=pi:
   anchor=at(now+(1.5*pi-a)/speed)
  else:
   back=at(now+(-.5*pi-a)/speed);forward=at(now+(1.5*pi-a)/speed)
   f=a/pi
   anchor=L(back,forward,f*f*f*(10+f*(6*f-15)))
  r=(anchor-x)/max(k,.13)
  if abs(r)>strideLen*.79:r=motionMath.copysign(strideLen*(.79+.21*tanh((abs(r)/strideLen-.79)/.21)),r)
  targets[n]=n*rest+r
 targets[0]=direction
 return targets,ph,travel,direction
def legsForBody(t,stage,boy,drive,travel,phase,h,footX=None):
 adult=stage>=3;size=1 if adult else .739
 width=(38 if boy else 35) if adult else 34
 side=footX.get(0,0) if footX else 0
 # 有明显横向运动时远腿始终在后。正向行走时，按离摄影机的远近遮挡。
 legz=[]
 for n in (-1,1):
  s0=n*sin(phase);fw=n*cos(phase)
  air=max(0.,s0)**1.74*travel
  advance=fw*travel
  r=size*(1.+.056*advance*(1.-.85*abs(side)))
  x=n*(width+4+4*travel)-drive+(7*advance+3*air)*size
  if footX:x=footX[n]-drive+air*(6*n+side*4)
  depth=12.6*(1.-.91*abs(side))*size*advance
  if footX and 0 in footX:
   depth=depth*(.22+.78*air)-2.8*n*side
  y=h-23.7*r-40.*size*air+depth
  hipX=n*width
  hipY=303 if adult else 208
  kneeX=L(hipX,x,.493)+n*(3+7*air)+side*(10+21*air)*size
  knee=(kneeX,L(hipY,y,.489)-7*air)
  layer=advance if not footX else n
  legz.append((layer,n,x,y,air,r,knee,hipX,hipY,depth))
 for off,n,x,y,air,r,knee,hipX,hipY,z in sorted(legz):
  ov(x+5*n,h+1+z,47*r,9*r,'0e0d0e',.19*(1-air))
  ov(x+8*n,h+z,30*r,4*r,'0e0b09',.42*(1-air))
  legSilk(n,(hipX,hipY),(x,y),knee,r,air,boy,side)
