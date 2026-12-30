"""Run both natural menu cycles and inject Meera's hit and the Mission 4 victory."""
exec(open('webqa.py').read())
tap('nav button:nth-child(2)')
wait("actx10.state==='running'&&musicOK")
ev("""()=>{
 window.eventsM=[];window.pairsM=[];guest.avatar=0;guest.training=true;guest.wins3=1
 const meter=actx10.createAnalyser(),buf=new Float32Array(2048)
 lineGain18.connect(meter)
 setInterval(()=>{let r=eventsM.at(-1);if(r&&!r.done&&voice17?.key===r.key){
 meter.getFloatTimeDomainData(buf);for(const x of buf)r.peak=Math.max(r.peak,Math.abs(x))}},15)
 addEventListener('lbw:voice',({detail:key})=>{
 if(mode==='home')pairsM.push(key)
 if(!meera119[key])return
 const n=voice17.node,start=actx10.currentTime,ending=document.querySelector('#card .ending7')
 const r={key,d:n.buffer.duration,peak:0,at:mode==='home'?(v.currentTime-menuEpoch14)%30:null,
 caption:ending?ending.textContent:game?.chat17?.line||el('chat').textContent,
 shown:ending?!!ending.offsetWidth&&!el('five17'):game?game.chatEnd-game.clock>=n.buffer.duration:!el('chat').hidden&&el('chat').dataset.speaker==='2'}
 eventsM.push(r)
 n.addEventListener('ended',()=>r.done=actx10.currentTime-start)
 })
}""")
lines=['आधी छुट्टी में!','श्श्श…','अरे! मेरी चोटी बच गई!','“चिंटू, डिब्बा तो तेरे बैग में ही था!”']
def hear(i):
 p.wait_for_function(f"eventsM[{i}]?.done>0",timeout=26000)
 r=ev(f'eventsM[{i}]')
 log(i,r)
 assert r['key']=='meera119-'+str(i) and r['caption']==lines[i] and r['shown']
 assert r['peak']>.04 and r['done']>=r['d']-.035
 if i<2:assert 5.39<=r['at']-15*i<5.65 and r['at']-15*i+r['d']<7.20
hear(0);hear(1)
check("pairsM.join()==='monty119-0,meera119-0,monty119-1,meera119-1'")
ev("beginFP('bell');true")
wait("game?.active&&game.level===4&&game.clock>3&&!voice17")
ev("""()=>{let g=game;g.path={hit:1,precision:.7,end:[641,254]};g.next=100;g.random=()=>.99;impact5(g)}""")
hear(2)
wait("prize17.naturalWidth>0")
ev("game.hits=3;end5(game,'win');paint5();true")
check("!!el('five17')&&!voice17")
if touch:tap('#five17')
hear(3)
check('eventsM.length===4')
assert not errors and not failed
log('Meera 4/4 passed')
br.close()
