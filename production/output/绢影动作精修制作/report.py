from analyze import tracks,SHOW,WORK,Counter,defaultdict,json,gzip,math,storejson,np
def track(k):
 with gzip.open(tracks/f'{k}.json.gz','rt') as f:return json.load(f)
def extract(k,data):
 seq=defaultdict(list)
 last={};buf={}
 for i,(j,items,calls) in enumerate(data['rows']):
  for name,*params in items:
   if k<60:j=0
   tag=(j,name)
   if last.get(tag,-5)<i-1:seq[tag].append([])
   seq[tag][-1].append([i,*params])
   last[tag]=i
 for (j,tag),pieces in seq.items():
  for v in pieces:
   if len(v)>2:yield j,tag,np.array(v,dtype=np.float64)
def run():
 allr=defaultdict(list);miss=[];actors=Counter();jumps=[];movies={};active=Counter()
 for p in sorted(tracks.glob('*.json.gz')):
  k=int(p.name.split('.')[0]);data=track(k);count=data['counts']
  if not count.get('h') and not count.get('b'):miss.append((k,count))
  scenes=defaultdict(set)
  for i,(j,items,calls) in enumerate(data['rows']):
   scenes[j].update([q[0][0] for q in items]);scenes[j].update(calls)
  movies[k]={'name':SHOW[k]['title'],'frames':SHOW[k]['length']*60,'count':count,'scenes':{j:sorted(v) for j,v in scenes.items()},'cuts':data['cuts']}
  for typ in ('h','p','s','b','palmMeet','childHand','foreX','holdAtRim'):
   if count.get(typ):active[typ]+=1
  for j,name,u in extract(k,data):
   if name.startswith('s'):
    actors[name.split('_')[0].split('.')[1]]+=1
    if np.any(u[:,14]):active['walks']+=1
   if not name.startswith('h'):continue
   da=abs(np.diff(u[:,5]))
   dx=abs(np.diff(u[:,1]));dy=abs(np.diff(u[:,2]));ds=abs(np.diff(u[:,3]))
   for typ,var in [('turn',da),('space',np.hypot(dx,dy)),('scale',ds),('tilt',abs(np.diff(u[:,9]+u[:,4]))),('look',abs(np.diff(u[:,7]))),('talk',abs(np.diff(u[:,11]))),('blink',abs(np.diff(u[:,10]))),('emotion',abs(np.diff(u[:,6])))]:
    idx=np.argmax(var)
    allr[typ].append((round(float(var[idx]),3),k,j,name,round(float(u[idx,0]/15),3),round(float(u[idx,3]),2)))
   for i in np.where((da>.21)|(np.hypot(dx,dy)>34)|(ds>.16))[0]:
    jumps.append([k,j,name,round(float(u[i,0]/15),3),[round(float(v),2) for v in u[i,1:10]],[round(float(v),2) for v in u[i+1,1:10]]])
   z=(u[:,5]*.924+u[:,8]*.026)
   allr['range'].append((round(float(np.ptp(z)*np.mean(u[:,3])),3),k,j,name,round(float(u[len(u)//2,0]/15),3),round(float(u[len(u)//2,3]),2)))
 for typ in allr:allr[typ].sort(reverse=True)
 storejson(WORK/'动作普查.json',dict(movies=movies,events=allr,jumps=jumps,actors=actors,active=active))
 print('done',len(movies),'without head',miss,'total',active,'pose',actors)
 for typ,item in allr.items():print(typ,[i for i in item if i[1]>=60][:5])
 print('jumps',len(jumps),'late',len([i for i in jumps if i[0]>=60]),Counter(z[0] for z in jumps if z[0]>=60).most_common(20))
if __name__=='__main__':run()
