from project import *
import csv,zipfile,hashlib
from take import complete
from shelf import library_item
PG=ROOT/'浮生有相·打开分集.html'
SHORT=ROOT/'先导片'/'浮生有相·先导片.mp4'
reels=ROOT/'动作对照'
fullcompare=reels/'六个镜头·原速对照.mp4'
shortcompare=reels/'转脸与衔接·原速对照.mp4'
shortposter='先导片/浮生有相·先导片-封面.png'
posters=['主海报/0%d-%s.png'%(j,s) for j,s in enumerate(['浮生有相','纸上身','一身轻重','恰逢春'],1)]
def copyOnce(src,dest):
 if not dest.exists() or src.stat().st_size!=dest.stat().st_size:
  dest.parent.mkdir(parents=True,exist_ok=True)
  shutil.copyfile(src,dest)
def assets():
 for image in (folder/'主海报').rglob('*.png'):copyOnce(image,ROOT/image.relative_to(folder))
 copyOnce(folder/shortposter,ROOT/shortposter)
 for key,d in SHOW.items():
  copyOnce(d['jacket'],cover(key))
  copyOnce(folder/'图录'/f'{key}.jpg',ROOT/'图录'/f'{key}.jpg')
def archive():
 files=sorted((ROOT/'主海报').rglob('*.png'))+[ROOT/shortposter]+[cover(k)for k in sorted(SHOW)]
 assert len(files)==225
 destination=ROOT/'浮生有相·全套海报与封面.zip'
 temp=TEMP/'剧照.zip'
 with zipfile.ZipFile(temp,'w',compression=zipfile.ZIP_STORED) as z:
  for p in files:z.write(p,p.relative_to(ROOT).as_posix())
 with zipfile.ZipFile(temp,'r') as z:
  assert len(z.namelist())==len(set(z.namelist()))==225 and z.testzip() is None
 os.replace(temp,destination)
def local(p):return p.relative_to(ROOT).as_posix()
def js(q):return json.dumps(q,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
def shelf(final=False):
 assets();items=[];rows=[]
 selected={int(k):v for k,v in json.loads((WORK/'动作时间点.json').read_text('utf8')).items()}
 for key in sorted(SHOW):
  if not complete(key) and not (key==310 and (LOG/'310-成片.json').is_file() and movie(key).is_file()):continue
  d=SHOW[key];img=cover(key);vid=movie(key);thumb=ROOT/'图录'/f'{key}.jpg'
  item=library_item(d,folder/'图录'/f'{key}.jpg')
  item.update(video=local(vid),poster=local(img),thumb=local(thumb))
  item['scene']=selected[key]
  items.append(item)
  record=dict(d['row']);record.update(视频=item['video'],封面=item['poster'],帧率='60 fps')
  first,note,last=selected[key]
  record.update(回看片段=note,起点秒=round(first,3),终点秒=round(last,3))
  rows.append(record)
 if final:
  assert len(rows)==216 and SHORT.is_file() and fullcompare.is_file()
 if not rows:raise ValueError('no movies')
 draft=TEMP/'分集清单.csv'
 with draft.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 os.replace(draft,ROOT/'浮生有相·分集索引.csv')
 trailer=None;demo=None
 if SHORT.is_file():
  trailer=dict(video=local(SHORT),poster=shortposter,title='浮生有相',unit='全八季先导片',note='门外的人听见了第一声。那张写着愿望的纸，在风里走了多远？')
 if fullcompare.exists() or shortcompare.exists():
  full=fullcompare.exists()
  demo=dict(video=local(fullcompare if full else shortcompare),poster=posters[0],title='原速对照',unit='上方为原版，下方为精修版',note='上下同步播放同一段表演，方便对照转头、手势和步伐。')
 html=(SRC/'图录.html').read_text('utf-8')
 html=html.replace('绢影精修版　·　竖屏影院','动作精修版　·　竖屏影院').replace('绢影｜分集影院','动作精修版｜分集影院')
 html=html.replace('搜索片名或单元','搜索片名、单元或动作')
 html=html.replace("[i.series,i.name,i.section,i.unit,i.title].join('').includes(filter)","matchEntry(i,filter)")
 html=html.replace("</aside></div>';","</aside>'+actionButton(q,n,filter)+'</div>';")
 html=html.replace('</style>',(WORK/'extra.css').read_text('utf-8')+'</style>')
 html=html.replace('<div class="controls">','<div id="tools"><button id="focus" hidden>从这里看起</button><button id="rate" aria-pressed="false">0.5 倍速</button><button id="repeat" aria-pressed="false">循环</button></div><div class="controls">')
 html=html.replace('<div id="content">','<div id="result" role="status" aria-live="polite" class="sub"></div><div id="content">')
 html=html.replace('没有找到这一集','没有匹配的片名、单元或动作')
 html=html.replace('const library=__LIB__,','const demo=__DEMO__, library=__LIB__,')
 html=html.replace(" $('#content').innerHTML=",''' $('#result').textContent=(filter||part||category)?('找到 '+list.length+' 集'):'';
 $('#content').innerHTML=''')
 html=html[:html.index('function show(n)')]+(WORK/'extra.js').read_text('utf8')+'\n</script></body></html>'
 html=html.replace('__LIB__',js(items)).replace('__TEASER__',js(trailer)).replace('__DEMO__',js(demo))
 temp=TEMP/'放映页.html'
 temp.write_text(html,'utf8');os.replace(temp,PG)
 print('放映页',len(rows),'集',len(set(i['thumb'] for i in items)),'张缩图',len(html),'字符',flush=True)
 return items
if __name__=='__main__':
 assets()
 if 'zip' in sys.argv:archive()
 if 'page' in sys.argv or 'final' in sys.argv:shelf('final' in sys.argv)
