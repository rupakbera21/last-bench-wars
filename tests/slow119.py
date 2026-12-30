"""Exercise classroom speech collisions and delayed menu frames."""
exec(open('webqa.py').read())
tap('nav button:nth-child(2)')
wait("actx10.state==='running'&&musicOK")
ev("""()=>{
 guest.avatar=2;guest.training=true;guest.wins=1;window.queueLog=[]
 addEventListener('lbw:voice',e=>{
 const line=voice17,n=line.node,t=actx10.currentTime,r={key:e.detail,t,d:n.buffer.duration}
 queueLog.push(r);n.addEventListener('ended',()=>r.end=actx10.currentTime-t)
 })
 beginFP('cross')
}""")
wait("game?.active&&game.clock>2.8&&!voice17")
ev("""()=>{
 const g=game;g.next=99;g.senNext119=99;g.check=null;g.random=()=>.99
 const load=clip18;clip18=k=>k==='sen119-turning-0'?new Promise(resolve=>setTimeout(()=>resolve(load(k)),2900)):load(k)
 senSay119(g,'turning',0)
 g.path={hit:2,precision:.85,end:[609,200]}
 impact5(g)
}""")
wait("voice17?.key==='sen119-turning-0'&&voice17.started")
snap('Sen119')
wait("queueLog.some(x=>x.key==='kabir119-2'&&x.end)")
rows=ev('queueLog.slice(-2)')
log(rows)
assert rows[0]['key']=='sen119-turning-0' and rows[1]['t']>=rows[0]['t']+rows[0]['d']-.03
assert all(r['end']>=r['d']-.035 for r in rows)
ev('home();queueLog.length=0;true')
wait("menuEpoch14!==null&&(v.currentTime-menuEpoch14)%15>5.18&&(v.currentTime-menuEpoch14)%15<5.38")
ev('()=>{let t=performance.now();while(performance.now()-t<550){}}')
wait("queueLog.some(e=>e.key.startsWith('meera119')&&e.end)")
log('PASS queued reaction and stalled frame')
assert not errors and not failed
br.close()
