from take import *
from types import SimpleNamespace
from passage import collate,LOCAL
from links import MATCH
from shelfplus import PG,SHORT,fullcompare,shortcompare
import collections,csv
def inspect_cuts(done=False):
 errors=[];maps=json.loads((WORK/'动作时间点.json').read_text('utf-8'))
 if len(maps)!=216:raise RuntimeError('需检查回看位置')
 meta=[];skipped=[];miss=[];points=[];inspected=0;counts=collections.Counter()
 for k,d in sorted(SHOW.items()):
  if not complete(k):
   if done:raise ValueError((k,'not ready'))
   continue
  m=json.loads((LOG/f'{k}-成片.json').read_text(encoding='utf8'))
  n=m['frames'];cuts=m['cuts'];v=movie(k);src=srcmovie(k);inspected+=1
  if k!=310:
   if k>=60:
    timeline=Performance(k)
    gops,acts=plan(k,SimpleNamespace(plan=timeline,len=d['length'],cuts=timeline.cuts))
    if set(gops)!=set(m['gops']):errors.append((k,list(sorted(set(gops)^set(m['gops'])))))
   elif n!=m['revised']:errors.append((k,n-m['revised']))
  a,b,c=maps[str(k)]
  if k!=310 and not any(g*2<c and (g+1)*2>a for g in m['gops']):points.append([k,maps[str(k)],m['gops']])
  if not 0<=a<c<=n/60:raise ValueError((k,a,c))
  p=LOCAL/f'{k}.json'
  if not p.exists() or json.loads(p.read_text('utf8'))['stamp']!=m['stamp']:skipped.append(k)
  else:
   sub=json.loads(p.read_text('utf8'));counts[k]=len(sub['events'])+len(sub['seams'])
   assert sub['frames']==n
  sample=PROOF/'发布实帧'/f'{k}.json'
  if not sample.is_file() or json.loads(sample.read_text('utf8'))['stamp']!=m['stamp']:miss.append(k)
  assert not m['single_frame_changes'] and not m['repeat_count'] and not m['dark']
  assert m['audio_exact'] and m['pts'] and m['decoded']==n
  meta.append({'编号':k,'季':d['season'],'篇':d['series'],'片名':d['title'],'片长秒':n//60,'总帧':n,'处理说明':'沿用已确认转脸版' if k==310 else '按分镜精修','精修及重编范围帧数':m['revised'],'保留帧':m['kept'],'逐帧解码':m['decoded'],'编码':m['video'],'音频包':m['audio_packets'],'音频及时间标记与原片一致':'是','回看动作':b,'回看起点':a,'回看终点':c,'画面抽查位置':json.loads(sample.read_text('utf8'))['t'] if sample.exists() else '','原声与时间戳SHA256':m['audio'],'大小字节':m['size'],'正片位置':v.relative_to(ROOT).as_posix()})
 print('检查',inspected,'分镜覆盖差值',errors,'回看片段',points[:8],'待局部',len(skipped),'待抽看',len(miss))
 if done:
  assert len(meta)==216 and not errors and not points and not skipped and not miss,(errors,points,skipped,miss)
  assert all((ROOT/r['正片位置']).is_file() for r in meta)
  assert all((PROOF/'发布实帧'/f'{k}.jpg').exists() for k in SHOW)
  assert len(counts)==216
  edges=json.loads((LOG/'编码边界.json').read_text(encoding='utf8'))
  assert not edges['alerts']
  from choices import review
  review()
  assert len(json.loads((LOG/'画面抽查.json').read_text(encoding='utf8')))==216
  cues=json.loads((LOG/'先导片分镜.json').read_text(encoding='utf8'))
  assert all(a['end']==b['begin'] for a,b in zip(cues,cues[1:])) and cues[-1]['end']==3600
  # 先导片中实拍采用最新通过校验的片段。两条专用回看也来自最终成片。
  assert all(SHORT.stat().st_mtime_ns>movie(i['key']).stat().st_mtime_ns for i in cues if i['key'])
  for v in (shortcompare,fullcompare):
   rec=json.loads((LOG/f'{v.stem}.json').read_text(encoding='utf8'))
   assert v.stat().st_size>700000 and rec['decoded']==sum(i['count']for i in rec['segments'])
   assert v.stat().st_mtime_ns>max(movie(i['key']).stat().st_mtime_ns for i in rec['segments'])
   assert not rec['repeat_count'] and not rec['single_frame_changes']
  with (LOG/'全季逐集复核表.csv').open('w',encoding='utf-8-sig',newline='') as f:
   w=csv.DictWriter(f,fieldnames=list(meta[0]));w.writeheader();w.writerows(meta)
  summary=dict(分集=len(meta),时长秒=sum(q['片长秒']for q in meta),总帧=sum(q['总帧'] for q in meta),重拍及重编=sum(q['精修及重编范围帧数']for q in meta),原样保留=sum(q['保留帧']for q in meta),音频核对通过=216,局部检查通过=len(counts),抽看记录=len(meta),回看点=len(maps),连续镜头接点=sum(map(len,MATCH.values())),文件字节=sum(q['大小字节']for q in meta),先导画格=3600,动作对照画格=[414,1152],与原片接回处=sum(map(len,edges['candidates'].values())),保留节奏和切换=sum(counts.values()))
  storejson(LOG/'最终汇总.json',summary);print(summary)
if __name__=='__main__':
 reduced()
 inspect_cuts('final' in sys.argv)
