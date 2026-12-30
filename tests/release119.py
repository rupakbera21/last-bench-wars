"""On the served site, exercise the real tutorial, save, comic playback and duster."""
exec(open('webqa.py').read())
import json,hashlib
assert 'V11.9 |' in p.title()
check("Object.keys(cast119).length===97")
p.wait_for_function("navigator.serviceWorker.controller !== null",timeout=55000)
wait("!!navigator.serviceWorker.controller")
log('cache',ev('caches.keys()'))
check("!!document.querySelector('script[src*=\"phase17.js?v=119-\"]')")
ev("""()=>{
 window.eventsR=[]
 addEventListener('lbw:voice',({detail:key})=>{
  let v=voice17,t=performance.now(),n=v.node
  let r={key,ms:n?.buffer.duration*1000}
  eventsR.push(r)
  if(n)n.addEventListener('ended',()=>r.elapsed=performance.now()-t)
 })
}""")
exec('if touch:'+open('first_run.py').read().split('if touch:',1)[1].split('br.close()')[0])
check("musicOK&&actx10.state==='running'&&eventsR.some(r=>r.key==='c12')")
ev("manual=true;game.next=999;game.check=null;game.random=()=>.998;game.cover=0;true")
for x in [599,736]:
 ev(f'game.phase="aim";game.aim=[{x},312];game.phaseT=3.97;pump5(game,11);paint5()')
check("game.result==='win'&&guest.wins===1")
p.reload(wait_until='domcontentloaded',timeout=60000);wait('painted')
check("guest.wins===1&&guest.training")
tap("nav button:nth-child(2)")
ev("""()=>{
 window.heard=[];window.volume119=0
 const probe=actx10.createAnalyser(),buf=new Float32Array(2048)
 lineGain18.connect(probe)
 setInterval(()=>{probe.getFloatTimeDomainData(buf);for(const x of buf)volume119=Math.max(volume119,Math.abs(x))},20)
 addEventListener('lbw:voice',({detail:key})=>{
 const n=voice17.node,t=actx10.currentTime
 const panel=[...document.querySelectorAll('dialog[open] .said17')].at(-1)
 const row={key,d:n?.buffer.duration,caption:panel?.querySelector('strong').textContent||voice17.sen?.sen119.caption,visible:!panel||+getComputedStyle(panel).opacity===1}
 heard.push(row);if(n)n.addEventListener('ended',()=>row.end=actx10.currentTime-t)
 })
 brief7(2)
}""")
wait("heard.some(a=>a.key==='veer119-0'&&a.end)&&!document.querySelector('dialog[open]')")
check("heard.slice(-2).map(a=>a.key).join()==='kabir119-0,veer119-0'&&heard.slice(-2).every(a=>a.end>=a.d-.04&&a.visible&&a.caption)&&volume119>.03")
log('M2',ev("heard.slice(-2)"))
ev("home();hub11(2);true")
wait("heard.some(a=>a.key==='zoya119-2'&&a.end)")
check("heard.slice(-2).map(r=>r.key).join()==='c30,zoya119-2'")
ev("home();guest.avatar=2;beginFP('mission');true")
wait("game?.active&&reel10.fine&&game.clock>3&&!voice17")
ev("game.next=999;game.check=null;rotation119.catch0=1;punish(game,-1);true")
wait("game.result==='caught'")
log('Duster',ev("heard.slice(-2)"))
check("heard.slice(-2).map(r=>r.key).join()==='sen119-names-31,sen119-duster-1'&&heard.slice(-2).every(a=>a.end>=a.d-.04)")
ev("manual=true;home();beginFP('practice');true");wait("game?.active&&!!reel10.fine")
p.context.set_offline(True)
p.reload(wait_until='domcontentloaded',timeout=60000);wait("painted")
ev("manual=true;beginFP('practice');true");wait("game?.active")
check("guest.wins===1&&game.type==='practice'")
p.context.set_offline(False)
log("Offline replay and progress passed",errors,failed)
assert not errors and not [u for u in failed if '/_vercel/insights/' not in u]
br.close()
