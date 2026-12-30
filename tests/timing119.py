"""Measure actual Web Audio starts, then all eleven name and throw sequences."""
exec(open('webqa.py').read())
tap('nav button:nth-child(2)')
wait("actx10.state==='running'&&musicOK")
ev("""()=>{
 guest.avatar=2;guest.training=true;guest.wins=1
 window.heard=[]
 addEventListener('lbw:voice',({detail:key})=>{
  const n=voice17.node,t=actx10.currentTime
  const r={key,t,ms:performance.now()-window.requestAt,d:n.buffer.duration}
  heard.push(r);n.addEventListener('ended',()=>r.end=actx10.currentTime)
 })
 beginFP('cross')
}""")
wait('game?.active&&game.clock>2.8&&!voice17')
ev("""()=>{game.next=game.senNext119=999;game.check=null;game.random=()=>.99}""")
for key in ['veer119-3','sen119-names-21','sen119-suspicion-3','sen119-turning-9']:
 ev("""key=>{window.requestAt=performance.now();speak17(key)}""",key)
 wait(f"heard.at(-1)?.key==='{key}'&&heard.at(-1).end")
 row=ev('heard.at(-1)')
 log(key,round(row['ms'],2))
 assert row['ms']<1000 and row['end']>=row['t']+row['d']-.035
assert not errors and not failed
ev("""()=>{
 window.impacts=[]
 const record=log5
 log5=(g,k)=>{if(k==='dust')impacts.push(actx10.currentTime);record(g,k)}
}""")
for i in range(11):
 ev("""i=>{game.next=game.senNext119=999;rotation119.catch0=i;punish(game,2)}""",i)
 wait(f"impacts.length==={i+1}&&heard.at(-1).end")
 a,b=ev("heard.slice(-2)")
 delta=round(1000*(ev('impacts.at(-1)')-b['end']))
 log(i,a['key'],b['key'],delta)
 assert a['key'].startswith('sen119-names-') and a['end']<=b['t']+.03
 assert b['key']==('sen119-names-36' if i==10 else f'sen119-duster-{i}')
 assert abs(delta)<=100 and b['end']>=b['t']+b['d']-.035
 ev('game.duster.t=1.96;true')
 wait('!game.duster')
assert not errors and not failed
log('PASS')
br.close()
