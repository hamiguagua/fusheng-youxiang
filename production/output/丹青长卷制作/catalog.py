from pathlib import Path
import sys,os,json
home=Path(__file__).resolve().parent
out=home.parent/'浮生有相·丹青全八季'
prior=home.parent/'第一季'
master=prior/'制作'
studio61=master/'丹青版'
basefile=home.parents[1]/'总纲源稿'/'分季故事.txt'
num='〇一二三四五六七八九十'
chap=['纸上身','一身轻重','恰逢春']
SHOW={}
b=-1
for line in basefile.read_text('utf-8-sig').splitlines():
 if line.startswith('@'):
  b+=1
  subtitle,theme,symbol,key=line[1:].split('|');sno=b//3+1;who=b%3;j=0
 elif line.startswith('#'):unit=line[1:]
 elif '|' in line:
  j+=1;title,note=line.split('|');a=(sno-1)*9+j
  cat='第'+num[sno]+'季'
  stem=f'{chap[who]}-S{sno:02}E{j:02}-{title}-丹青版'
  base=out/cat/chap[who]
  SHOW[a*10+who]=dict(key=a*10+who,season=sno,cat=cat,title=title,note=note,section=subtitle,unit=unit,theme=theme,ep=j,total=a,series=chap[who],who=who,stem=stem,path=base,mp4=base/(stem+'.mp4'),poster=base/(stem+'-封面.jpg'))
assert len(SHOW)==216 and max(SHOW)==722
def expand(x):
 a,b=map(int,x.split('-')) if '-' in x else (int(x),int(x))
 return [k for k in sorted(SHOW) if a<=k<=b]
def files(ids):return [q for ident in ids for q in expand(ident)]
if __name__=='__main__':
 import shutil
 for k,d in SHOW.items():
  if k>=60:continue
  d['path'].mkdir(parents=True,exist_ok=True)
  for typ in ('mp4','poster'):
   f=d[typ];other=prior/'丹青版·前五集'/d['series']/f.name
   if not f.exists():shutil.copy2(other,f)
   assert f.stat().st_size==other.stat().st_size and other.stat().st_size>20000
 print('Previous episodes copied to new volume:',len([i for i in SHOW if i<60]))
