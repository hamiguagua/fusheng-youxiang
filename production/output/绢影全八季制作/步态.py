"""以每个镜头中独立角色的横向位移和脚跟落点计算换脚，中途不更换行走方向。"""
import bisect
_gaitOrder={};_gaitMoment=None
def stride(t,person,x,y,k,ph,travel,adult,boy):
 global _gaitMoment
 stamp=(N,J,T0)
 if _gaitMoment!=stamp:_gaitOrder.clear();_gaitMoment=stamp
 role=str(J)+person+str(_gaitOrder.get(person,0))
 _gaitOrder[person]=_gaitOrder.get(person,0)+1
 pilot=motionTable.get(str(N),{}).get(role)
 if not pilot or k<=.05 or abs(travel)<.001:
  return None,ph,travel,0
 ts,xs,vel=pilot
 def at(cue):
  if cue<=ts[0]:return xs[0]
  if cue>=ts[-1]:return xs[-1]
  z=bisect.bisect_right(ts,cue)
  return L(xs[z-1],xs[z],(cue-ts[z-1])/(ts[z]-ts[z-1]))
 # 双脚支撑到单脚摆动。用相邻两个着地时刻的横坐标确定每只脚的位置。
 speed=6.22+min(4.25,vel/104)
 ph=T0*speed+.28*int(boy)+.56*(N%7)
 vx=(at(T0+.133)-at(T0-.133))/.266
 if vel>25:
  travel=travel*E(1.5,44,abs(vx))
  if abs(vx)>18:travel=max(travel,.79*E(17,79,abs(vx)))
 direction=arSilk(vx/68)
 rest=(42 if boy else 39) if adult else 38
 targets={}
 for n in [-1,1]:
  angle=(ph+(.0 if n==1 else pi))%(2*pi)
  if angle>=pi:
   anchor=at(T0+(1.5*pi-angle)/speed)
  else:
   p0=at(T0+(-.5*pi-angle)/speed);p1=at(T0+(1.5*pi-angle)/speed)
   anchor=L(p0,p1,E(0,pi,angle))
  strideDelta=max(-104 if adult else -74,min(104 if adult else 74,(anchor-x)/k))
  targets[n]=n*rest+strideDelta
 return targets,ph,travel,direction
