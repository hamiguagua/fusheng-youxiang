from 骨架校片 import *
def trajectories():
 q=json.loads((base/'记录/步点.json').read_text('utf-8'))
 return {k:{role:([p[0] for p in z],[p[1] for p in z],max(abs(p[1]-r[1])/(p[0]-r[0]) for p,r in zip(z[1:],z))) for role,z in item.items()} for k,item in q.items()}
class Walking(Body):
 def bind(self,d):
  super().bind(d)
  if self.ns.get('walkingV2'):return
  ns=self.ns
  ns.update(motionTable=trajectories(),walkingV2=True)
  file=base/'步态.py'
  exec(compile(file.read_text('utf-8'),str(file),'exec'),ns)
  file=base/'体态.py'
  text=file.read_text('utf-8')
  code=text[text.index('def starPlayer'):text.index('def doubleX')]
  code=code.replace("if person=='s':return _savedPlayer","if person=='s' and (not step or Y>2):return _savedPlayer")
  code=code.replace("if age is None:age=1 if person in 'gb' else Y","if age is None:age=1 if person in 'gb' else Y")
  code=code.replace("if person=='g' and N not in (62,92):stage=11","if person in 'gs' and N not in (62,92):stage=11")
  code=code.replace(" dance=pose=='waltz'"," footX,ph,travel,direction=stride(t,person,x,y,k,ph,travel,adult,boy)\n dance=pose=='waltz'")
  code=code.replace(' footX=None',' if dance:footX=None')
  code=code.replace('ex=n*((109 if adult else 89)+6.1*travel)+4.1*sin(t*1.8+n)','ex=n*((109 if adult else 89)+6.1*travel)+4.1*sin(t*1.8+n)+swing*direction*(48 if adult else 31)')
  code=code.replace('rot=180+n*6+swing*7','rot=180+n*6+swing*7+direction*swing*9')
  code=code.replace('lean=(.73','lean=-2.95*direction*travel+(.73')
  code=code.replace('hSilk(t,boy,stage,turn,max','hSilk(t,boy,stage,turn+.34*direction,max')
  code=code.replace('c.scale(1.0-(.064 if adult and not boy else .015)*far,1)','c.scale(1.0-(.064 if adult and not boy else .015)*far-.12*abs(direction),1)')
  code=code.replace('  sx=n*(82 if adult else 62)','  sx=n*(82 if adult else 62)+9*direction')
  code=code.replace('  swing=-n*travel*sin(ph+.23)','  swing=-n*travel*sin(ph+.23)')
  code=code.replace('  ey=sy+(217 if adult else 145)+12*swing','  ey=sy+(217 if adult else 145)+12*swing-23*abs(swing*direction)')
  code=code.replace('pitch=(tilt-lean)*.81','pitch=(tilt-lean)*.81-direction*1.45')
  code=code.replace('  narrow=.57+.43*a','  narrow=.57+.43*a-.072*abs(direction)')
  code=code.replace('  if dance:narrow=.69','  if dance:narrow=.69')
  exec(compile(code,'脚步与重心','exec'),ns)
if __name__=='__main__':
 f=Walking(540)
 log0=json.loads((base/'记录/步点.json').read_text('utf-8'))
 for i,key in enumerate((280,392,402,151,722)):
  f.bind(SHOW[key]);f.ns['variableSilk']=set()
  if key==402:tt=32.
  else:
   seg=list(log0[str(key)].values())[0]
   tt=seg[9][0]
  wall=Image.new('RGB',(1000,355))
  for j in range(5):
   p=f.draw(tt+j*.152).resize((200,355),Image.Resampling.LANCZOS)
   wall.paste(p,(200*j,0))
  wall.save(base/'校样'/('迈步'+str(i)+'.jpg'),quality=96,subsampling=0)
