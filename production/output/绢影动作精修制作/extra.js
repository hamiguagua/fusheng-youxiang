let cue=null,clipLoop=false
function matchEntry(item,query){
 if(!query)return true
 const scene=item.scene[1]
 if([item.title,item.series,item.name,item.section,item.unit,scene].some(s=>s.includes(query)))return true
 return ['转脸','回头','转头'].includes(query)&&/转脸|回头|侧头|转头|回眸|回望|转身|侧脸/.test(scene)
}
function actionButton(item,index,query){
 if(!query)return ''
 return '<button class="jump" data-id="'+index+'" data-cue="1" aria-label="回看'+esc(item.title)+'的'+esc(item.scene[1])+'"><span>↻ '+esc(item.scene[1])+'</span> <small>'+item.scene[0].toFixed(1)+' 秒</small></button>'
}
function repeatLabel(){
 const b=$('#repeat')
 b.textContent=(clipLoop||v.loop)?'退出循环':(cue?'循环这段':'循环')
 b.setAttribute('aria-pressed',String(v.loop||clipLoop))
 b.title=cue?'循环回看这段动作':'循环播放整部影片'
}
function resetCue(){cue=null;clipLoop=false;v.loop=false;repeatLabel()}
function replay(t){
 if(!clipLoop||!cue||v.paused||v.seeking)return
 if(t>=cue[2]-.006){v.currentTime=cue[0];v.play().catch(()=>{})}
}
if(v.requestVideoFrameCallback){
 const frame=(_,info)=>{replay(info.mediaTime);v.requestVideoFrameCallback(frame)}
 v.requestVideoFrameCallback(frame)
}else{v.addEventListener('timeupdate',()=>replay(v.currentTime))}
v.addEventListener('seeked',()=>{
 if(cue&&(v.currentTime<cue[0]-.09||v.currentTime>cue[2]+.2))resetCue()
})
function show(n,atScene=false){
 const q=n===-2?demo:n===-1?trailer:list[n]
 if(!q)return
 at=n
 $('#id').textContent=n<0?'浮生有相　·　动作精修版':q.series+'　·　'+q.name+'　'+pad(q.ep)
 $('.info h2').textContent=q.title
 $('#chapter').textContent=q.unit
 $('.info details').open=false
 $('.info details p').textContent=q.note
 $('#download').href=q.video
 $('#download').textContent=n<0?'保存影片':'保存正片'
 $('#poster').href=q.poster
 $('#poster').textContent=n===-2?'保存主海报':'保存封面'
 $('#prev').disabled=n<=0
 $('#next').disabled=n>=list.length-1
 $('#next').textContent=n<0?'从第一集看起':'下一集'
 $('#focus').hidden=!q.scene
 if(q.scene){
  $('#focus').textContent='↻　'+q.scene[1]+'　'+q.scene[0].toFixed(1)+' 秒'
  $('#focus').title='跳到这段动作。暂停后，用英文逗号和句号逐帧查看'
 }
 resetCue()
 $('#rate').setAttribute('aria-pressed','false')
 $('#rate').textContent='0.5 倍速'
 $('#repeat').setAttribute('aria-pressed','false')
 v.pause()
 v.loop=false
 v.defaultPlaybackRate=1
 v.playbackRate=1
 v.poster=q.poster
 v.src=q.video
 if(atScene&&q.scene){cue=q.scene;v.currentTime=cue[0];repeatLabel()}
 if(!d.open)d.showModal()
 d.scrollTop=0
 v.play().catch(()=>{})
}
$('#content').onclick=e=>{let b=e.target.closest('[data-id]');if(b)show(+b.dataset.id,b.dataset.cue==='1')}
$('#season').onchange=$('#query').oninput=draw
$('#close').onclick=()=>d.close()
d.onclose=()=>{v.pause();resetCue();v.removeAttribute('src');v.load()}
d.addEventListener('click',e=>{if(e.target===d){let rect=d.getBoundingClientRect();if(e.clientX<rect.x||e.clientX>rect.right||e.clientY<rect.y||e.clientY>rect.bottom)d.close()}})
$('#prev').onclick=()=>{if(at>0)show(at-1)}
$('#next').onclick=()=>show(at<0?0:at+1)
$('#focus').onclick=()=>{
 const q=list[at]
 if(q&&q.scene){
  cue=q.scene
  if(v.loop){v.loop=false;clipLoop=true}
  repeatLabel()
  v.currentTime=cue[0]
  v.play().catch(()=>{})
 }
}
$('#rate').onclick=()=>{v.playbackRate=v.playbackRate===.5?1:.5}
v.onratechange=()=>{
 $('#rate').setAttribute('aria-pressed',String(v.playbackRate===.5))
 $('#rate').textContent=v.playbackRate===.5?'恢复原速':'0.5 倍速'
}
$('#repeat').onclick=()=>{
 if(cue){
  clipLoop=!clipLoop
  if(clipLoop){
   if(v.currentTime>=cue[2]||v.currentTime<cue[0])v.currentTime=cue[0]
   v.play().catch(()=>{})
  }
 }else{
  v.loop=!v.loop
  if(v.ended&&v.loop)v.play().catch(()=>{})
 }
 repeatLabel()
}
document.addEventListener('keydown',e=>{
 if(!d.open||e.ctrlKey||e.metaKey||e.altKey)return
 if(e.key==='.'||e.key===','||e.key==='。'||e.key==='，'){
  if(!Number.isFinite(v.duration))return
  e.preventDefault()
  v.pause()
  const pos=Math.floor(v.currentTime*60+.0001)+(['.','。'].includes(e.key)?1:-1)
  v.currentTime=Math.max(0,Math.min(v.duration-1/120,(pos+.24)/60))
  return
 }
 if(e.target===v)return
 if(e.key==='ArrowLeft'&&at>0)show(at-1)
 if(e.key==='ArrowRight')show(at<0?0:at+1)

})
function topButton(q,n,caption){
 if(!q)return
 const b=document.createElement('button')
 b.innerHTML='<svg aria-hidden="true" viewBox="0 0 20 20"><path d="'+(n===-1?'M4 2L18 10L4 18Z':'M2 2H18V9H2ZM2 11H18V18H2Z')+'"/></svg>'
 b.appendChild(document.createTextNode(caption))
 b.onclick=()=>show(n)
 $('#tease').append(b)
}
topButton(trailer,-1,'播放先导片')
topButton(demo,-2,'原速对照')
draw()
if(location.hash.length>1){
 const id=Number(location.hash.slice(1))
 const pos=list.findIndex(i=>i.key===id)
 if(pos>=0)show(pos)
}
