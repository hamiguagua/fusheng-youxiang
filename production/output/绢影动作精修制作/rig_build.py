"""只读取上一版骨架，组合成当前版独立的动作模块。"""
from project import *
import textwrap
f=Basis(180)
f.bind(SHOW[101])
def exact(a,b,c):
 assert b in a,b
 return a.replace(b,c)
# 展开上一版的行走覆盖，保留戏服、年龄、走位、道具、角色分工。
preset=(SRC/'行步校片.py').read_text('utf8')
env={'base':SRC}
exec(textwrap.dedent(preset[preset.index("  file=base/'体态.py'"):preset.index("  exec(compile(code,'脚步")]),env)
a=env['code']
close=f.ns['actorText']
# 双臂的抬起与收回经过弧线。手掌向外翻或收向胸口按动作选择转动方向。
a=exact(a,'def starPlayer(','def _movingActor(')
a=exact(a,'  a=sat(motion)','  a=signalArm(motion,n,pose)')
a=exact(a,"point=pose=='point' and n<0 and a>.2","point=-E(.09,.83,a) if pose=='point' and n<0 else 0.")
a=exact(a,'   a1=rot0%360\n   rot=rot+(a1-rot)*a',"""   if not dance:
    arc=sin(pi*a)
    ex+=n*(21.7 if adult else 16.9)*arc
    ey-=(8.+(6.8 if adult else 4.9)*a)*arc
   rot=handAngle(rot,rot0,n,a,pose)""")
a=exact(a,'q=L(.47,.13 if', 'q=L(.62,.13 if')
a=exact(a,'q=L(.62,.13 if pose!=\'hold\' else .58,a)',"q=L(.62,.13 if pose!='hold' else .58,E(.054,.93,a))")
a=exact(a,'lift=-(abs(sin(ph))**1.65*5.4)*travel','lift=-(sin(ph)**2*6.38)*travel')
a=exact(a,'drive=10.2*travel*sin(ph-.35)','drive=8.86*travel*sin(ph-.23)')
a=exact(a,'if dance:lean=.76*tilt+1.58*sin(ph)',"""if dance:lean=.76*tilt+1.58*sin(ph)
 else:lean+=.51*liveTrack.force+.205*liveTrack.drift""")
a=exact(a,' c.scale(1.0-(.064 if adult and not boy else .015)*far-.12*abs(direction),1)',""" torsoYaw=0. if dance else liveTrack.force
 c.scale(1.0-(.064 if adult and not boy else .015)*far-.099*abs(direction)-.038*torsoYaw**2,1)
 c.translate(torsoYaw*3.4,0.)""")
a=exact(a,'  sx=n*(82 if adult else 62)+9*direction','  sx=n*(82 if adult else 62)+9*direction+2.7*torsoYaw\n  sy+=1.9*n*torsoYaw')
a=exact(a,'+.34*direction,max','+.255*direction,max')
a=exact(a,'pitch=(tilt-lean)*.81-direction*1.45','pitch=(tilt-lean)*.81-direction*1.28')
a=exact(a,'  swing=-n*travel*sin(ph+.23)','  swing=-n*travel*sin(ph+.14)')
a=exact(a,'q=.62;spread=.06;point=False;out=.67','q=.62;spread=.06;point=0.;out=.67')
a=exact(a,' a=signalArm(motion,n,pose)',' a=signalArm(motion,n,pose)')
a=exact(a,' if person==\'s\' and (not step or Y>2):',' if person==\'s\' and (not step or Y>2):')
# 特写仍用对应年龄的体量，和中景复用肩、腕和指关节求解器。
close=exact(close,'def starPlayer(','def _savedPlayer(')
close=exact(close,' push(x,y+rise+2.38*sin(t*2.21)*k,k)',''' push(x,y+rise+2.38*sin(t*2.21)*k,k)
 c.translate(0.,175.);c.rotate(.69*liveTrack.force+.22*liveTrack.drift);c.scale(1.-.032*liveTrack.force**2,1.);c.translate(0.,-175.)''')
close=exact(close,'  v=poseV;n=1 if sign>0 else -1','  n=1 if sign>0 else -1;v=signalArm(poseV,n,pose)')
close=exact(close,'   rot=L(rot,a0 if n<0 else 360+a0,v)','''   wrist=(wrist[0]+n*(24.2 if adult else 17.5)*sin(pi*v),wrist[1]-(7.+7.*v)*sin(pi*v))
   rot=handAngle(rot,a0,n,v,pose)''')
close=close[:close.index('  flatArm((sx,sy)')]+"""  point=-E(.095,.83,v) if pose=='point' and n<0 else 0.
  reach=v if pose in ('heart','fear','chin','pin','wave','hand','both','hold','palm','point','watch') and (n<0 or pose in ('fear','both','hold')) else 0.
  wristTo(t,sx,sy,*wrist,.65+.18*reach,n,adult,d,wa,rot,curl,spread,point,boy,boy and n==-1 and U>=9 and person!='b',.65+.35*reach)
"""+close[close.index(' if adult:grownCoat'):]
body=(SRC/'体态.py').read_text('utf8')
wrist=body[body.index('def wristTo'):body.index('def starPlayer')]
wrist=exact(wrist,' bend=(max(0,1-dist*dist))**.5',''' d2=1.-dist*dist
 bend=sqrt(.5*(d2+sqrt(d2*d2+.0025)))
 ext=abs(arSilk(r/(l1+l2)))''')
wrist=exact(wrist,' if dy<0:\n  ex+=n*min(-dy,110)*.31;ey+=min(-dy,150)*.34',''' fold=.5*(sqrt(dy*dy+100.)-dy)
 ex+=n*31.*tanh(fold/104.)
 ey+=45.*tanh(fold/143.)''')
# 袖口面向前臂。手和袖口共享腕根，尖角由袖口的前后两层遮住。
wrist=exact(wrist,'dirw=degrees(atan2(ey-y,ex-x))-90','dirw=degrees(atan2(ey-y,ex-x))-90.')
leg=body[body.index('def legSilk'):body.index('def legsForBody')]
leg=exact(leg,'air*9*n+2*n','air*(7*n-4*sideways)+1.3*n+2.4*sideways')
leg=exact(leg,'c.scale(n,1)','c.scale(n*(1.-.095*abs(sideways*n-sideways)),1)')
baseCode="""def signalArm(value,n,pose):
 a=sat(value)
 # 不同手的峰值略微错开，抓握、牵手保持原触点。
 if pose in ('fear','both','wave','hand','point','chin','pin','palm','watch','heart'):
  a+=((.035 if n<0 else -.052)-.027*liveTrack.force)*sin(pi*a)
 return a
def handAngle(rest,target,n,a,pose):
 # 掌心朝上并向外的动作沿同侧绕过肘尖。掌心朝内取直达角。
 if pose in ('wave','hand','point','both'):
  if n<0:target+=360.
 elif n>0 and pose in ('fear','hold'):target+=360.
 elif pose=='waltz':
  return target
 q=a-.058*sin(pi*a)
 return rest+(target-rest)*q+n*3.6*sin(2.*pi*a)*a*(1-a)
def starPlayer(t,person,x,y,k,emotion=0,turn=0,down=0,tilt=0,pose='rest',motion=0,talk=0,age=None,tears=0,step=0,closed=0):
 state=liveTrack.shoulder(t,person,x,y,k,emotion,turn,down,tilt,pose,motion,talk,age,tears,step,closed)
 liveTrack.drift=state[1]
 try:
  return _movingActor(t,person,x,y,k,emotion,turn,down,tilt,pose,motion,talk,age,tears,step,closed)
 finally:liveTrack.leave()
"""
(WORK/'actor.py').write_text(baseCode+'\n'+leg+'\n'+wrist+'\n'+close+'\n'+a,encoding='utf8')
