from 掌相校片 import *
class Body(Gestures):
 def bind(self,d):
  super().bind(d)
  if not self.ns.get('bodyV2'):
   ns=self.ns
   p=base/'portraits.py'
   src=p.read_text('utf-8')
   src=src.replace('11:11}.get(int(age)','11:11,12:12}.get(int(age)')
   exec(compile(src,str(p),'exec'),ns)
   ns['modelsSilk'][12]=[(423,483,88,47,16,424,670,62,788,117),(1159,466,87,46,15,1161,661,70,789,113)]
   f=base/'体态.py'
   exec(compile(f.read_text('utf-8'),str(f),'exec'),ns)
   ns['bodyV2']=1
if __name__=='__main__':
 f=Body(540)
 setA=[(400,21),(402,34),(402,35.7),(390,8),(321,12),(470,6),(401,32),(442,39),(160,21),(90,19),(421,15),(71,23),(351,27),(710,24),(641,23),(610,18)]
 if len(sys.argv)==1:seq=setA;name='正身'
 else:
  import ast
  seq=ast.literal_eval(sys.argv[1]);name=sys.argv[2]
 for h in range(0,len(seq),8):
  wall=Image.new('RGB',(1044,928))
  for j,(k,t) in enumerate(seq[h:h+8]):
   f.bind(SHOW[k]);pic=f.draw(t).resize((261,464),Image.Resampling.LANCZOS)
   wall.paste(pic,(261*(j%4),464*(j//4)))
  wall.save(base/'校样'/(name+str(h//8)+'.jpg'),quality=97,subsampling=0)
