from batch import *
import batch as run
class Inset(Frame):
 def bind(self,d):
  super().bind(d)
  if 'holdAtRim' not in self.ns:
   f=base/'杯盏.py'
   exec(compile(f.read_text('utf-8'),str(f),'exec'),self.ns)
if __name__=='__main__':
 keys=[321,352,350,342,460,471]
 if len(sys.argv)>1 and sys.argv[1]=='take':
  run.Frame=Inset;sys.argv=['杯盏校片.py','take']+sys.argv[2:]
  todo=list(map(int,sys.argv[2:]))
  assert todo and set(todo)<=set(keys)
  run.batch(todo)
 else:
  f=Inset(540)
  A=[(321,[17.95,36,46]),(352,[15,28,46]),(350,[10,12,28]),(471,[13,29,49]),(460,[35,47,52])]
  for n,(k,ts) in enumerate(A):
   f.bind(SHOW[k])
   book=Image.new('RGB',(1080,640))
   for j,sec in enumerate(ts):
    book.paste(f.draw(sec).resize((360,640),Image.Resampling.LANCZOS),(360*j,0))
   book.save(base/'校样'/('手杯'+str(n)+'.jpg'),quality=97,subsampling=0)
