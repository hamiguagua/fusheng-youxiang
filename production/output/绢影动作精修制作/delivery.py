from take import *
from shelfplus import PG,SHORT,shelf,shortcompare,fullcompare
import zipfile,re,csv
def confirm(done=False):
 info=[];seen=set();covers=set();signals=[]
 for k,record in sorted(SHOW.items()):
  if not complete(k):
   if done:raise ValueError(('Incomplete',k))
   continue
  p=LOG/f'{k}-成片.json';m=json.loads(p.read_text('utf8'))
  src=srcmovie(k);mp4=movie(k)
  assert mp4.stat().st_size==m['size'] and mp4.stat().st_mtime_ns==m['stamp']
  assert m['src_stamp']==src.stat().st_mtime_ns and m['audio_exact']
  assert m['decoded']==m['frames']==record['length']*60==m['kept']+m['revised']
  assert m['width']==1080 and m['height']==1920 and m['fps']==60
  assert m['dark']==0 and m['pts']
  if m['repeat_count'] or m['single_frame_changes']:
   signals.append((k,'重复、突变',m['repeat_count'],m['single_frame_changes']))
  extra=[(round(i/60,3),s)for i,s in m['peak_changes'] if s>=5.0 and all(abs(i/60.-a)>.025 for a in m['cuts'])]
  if extra and k!=310:signals.append((k,'镜内跳变',extra))
  assert m['revised']>0
  img=cover(k);thumb=ROOT/'图录'/f'{k}.jpg'
  assert img.read_bytes()==record['jacket'].read_bytes()
  assert thumb.is_file()
  h=hashlib.sha256(img.read_bytes()).hexdigest();covers.add(h)
  with Image.open(img) as im:
   assert im.size==(1080,1920)
   im.verify()
  assert mp4.relative_to(ROOT).as_posix() not in seen
  seen.add(mp4.relative_to(ROOT).as_posix())
  info.append(dict(key=k,season=record['season'],chapter=record['series'],title=record['title'],size=m['size'],frames=m['frames'],changed=m['revised'],kept=m['kept'],samples=m['audio_packets'],audio=m['audio'],original=record['dest'].name,new=mp4.name))
 if done:
  assert len(info)==len(covers)==216
  assert all(complete(k)for k in SHOW)
  assert len(list(ROOT.glob('第*季/*/*.mp4')))==216
  assert len(list(ROOT.glob('第*季/*/*-封面.jpg')))==216
  assert {k:sum(c['season']==k for c in info)for k in range(1,9)}=={k:27 for k in range(1,9)}
  assert all(sum(c['chapter']==name for c in info)==72 for name in ('纸上身','一身轻重','恰逢春'))
  assert hashlib.sha256(movie(310).read_bytes()).digest()==hashlib.sha256(LIGHT.read_bytes()).digest()
  assert (LOG/'先导片校验.json').exists()
  meta=json.loads((LOG/'先导片校验.json').read_text('utf8'))
  assert meta['stamp']==SHORT.stat().st_mtime_ns and meta['decoded']==3600 and meta['audio_exact']
  for film in [fullcompare,shortcompare,SHORT]:
   with av.open(str(film)) as con:
    v=con.streams.video[0];a=con.streams.audio[0]
    assert v.average_rate==60 and (v.cctx.width,v.cctx.height)==(1080,1920)
    assert abs(float(a.duration*a.time_base)-v.frames/60)<.045
  with zipfile.ZipFile(ROOT/'浮生有相·全套海报与封面.zip') as z:
   assert len(z.namelist())==len(set(z.namelist()))==225
   for e in z.namelist():assert z.read(e)==(ROOT/e).read_bytes()
  items=shelf(True)
  html=PG.read_text('utf8')
  assert '__LIB__' not in html and '__TEASER__' not in html and '__DEMO__' not in html and all(q['video'] in html and q['poster'] in html and q['thumb'] in html for q in items)
  with (ROOT/'浮生有相·分集索引.csv').open(encoding='utf-8-sig',newline='') as fd:csvrows=list(csv.DictReader(fd))
  assert len(csvrows)==216 and set(x['视频']for x in csvrows)==seen
  for line in csvrows:
   assert (ROOT/line['封面']).is_file() and (ROOT/line['视频']).is_file()
  assert len(list(ROOT.rglob('*.mp4')))==219
 stats={'episodes':len(info),'covers':len(covers),'frames':sum(m['frames'] for m in info),'seconds':sum(m['frames'] for m in info)/60,'retaken':sum(m['changed'] for m in info),'preserved':sum(m['kept'] for m in info),'audio_packets':sum(m['samples'] for m in info),'bytes':sum(m['size'] for m in info),'flags':len(signals)}
 storejson(LOG/'成片复核统计.json',dict(summary=stats,movies=info,flags=signals))
 if done:
  with (LOG/'交付校验.csv').open('w',encoding='utf-8-sig',newline='') as fd:
   writer=csv.DictWriter(fd,fieldnames=info[0].keys());writer.writeheader();writer.writerows(info)
 print(stats)
 print('复查点',signals[:22])
 return stats
if __name__=='__main__':confirm('final' in sys.argv)
