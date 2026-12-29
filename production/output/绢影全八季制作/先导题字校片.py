from stage import *
def titleFrame(W=1080):
 f=Frame(W);f.bind(SHOW[10])
 file=base/'先导片尾.py'
 exec(compile(file.read_text('utf8'),str(file),'exec'),f.ns)
 f.visit=f.ns['titleEnd'];f.len=6
 return f
if __name__=='__main__':
 f=titleFrame(540)
 wall=Image.new('RGB',(960,569))
 for i,v in enumerate([.9,2.38,4.6]):
  wall.paste(f.draw(v).resize((320,569),Image.Resampling.LANCZOS),(320*i,0))
 wall.save(base/'校样/片名.jpg',quality=98,subsampling=0)
