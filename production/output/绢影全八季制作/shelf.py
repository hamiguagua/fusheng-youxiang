from library import *
def library_item(d,thumb):
 return dict(key=d['key'],series=d['series'],name=d['cat'],season=d['season'],section=d['section'],unit=d['unit'],ep=d['ep'],title=d['title'],note=d['note'],time=d['length'],thumb=thumb.relative_to(folder).as_posix(),poster=d['jacket'].relative_to(folder).as_posix(),video=d['dest'].relative_to(folder).as_posix())
def make_page():
 path=folder/'图录'
 path.mkdir(exist_ok=True)
 rows=[];items=[]
 for key in sorted(SHOW):
  d=SHOW[key];vid=d['dest'];cover=d['jacket'];thumb=path/(str(key)+'.jpg')
  if not (vid.is_file() and cover.is_file()):continue
  rec=base/'记录'/(str(key)+'-出片.json')
  if key!=310 and (not rec.exists() or 'checked' not in json.loads(rec.read_text('utf8'))):continue
  if not thumb.is_file() or thumb.stat().st_mtime<cover.stat().st_mtime:
   with Image.open(cover) as im:
    im.thumbnail((360,640),Image.Resampling.LANCZOS)
    im.save(thumb,quality=92,subsampling=0)
  item=library_item(d,thumb);items.append(item)
  row=dict(d['row']);row['视频']=item['video'];row['封面']=item['poster'];row['帧率']='60 fps'
  rows.append(row)
 if not rows:return 0
 p=folder/'浮生有相·分集索引.csv'
 temp=base/'记录'/('索引临时-'+str(os.getpid())+'.csv')
 with temp.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 os.replace(temp,p)
 flag=folder/'先导片/浮生有相·先导片.mp4'
 trailer=None
 if flag.exists() and len(rows)==216:
  trailer=dict(video=flag.relative_to(folder).as_posix(),poster=('先导片/浮生有相·先导片-封面.png' if (flag.parent/'浮生有相·先导片-封面.png').is_file() else '主海报/手机竖版/01-浮生有相-1080.png'),title='浮生有相',unit='先导片',note='门外的人听见了第一声。那张写着愿望的纸，在风里走了多远？')
 src=(base/'图录.html').read_text(encoding='utf8')
 html=src.replace('__LIB__',json.dumps(items,ensure_ascii=False)).replace('__TEASER__',json.dumps(trailer,ensure_ascii=False))
 draft=base/'记录'/('更新图录-'+str(os.getpid())+'.html')
 draft.write_text(html,encoding='utf8')
 os.replace(draft,folder/'浮生有相·打开分集.html')
 assert len(set(x['poster'] for x in items))==len(items)
 return len(items)
if __name__=='__main__':print(make_page())
