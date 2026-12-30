"""Check both natural menu cycles, Monty's hit and all three comic replies."""
exec(open('webqa.py').read())
tap('nav button:nth-child(2)')
wait("actx10.state==='running'&&musicOK")
ev("""()=>{
 window.mLog=[];guest.avatar=0;guest.training=true
 const probe=actx10.createAnalyser(),buf=new Float32Array(2048)
 lineGain18.connect(probe)
 setInterval(()=>{let r=mLog.at(-1);if(r&&!r.done&&voice17?.key===r.key){
 probe.getFloatTimeDomainData(buf);for(const x of buf)r.peak=Math.max(r.peak,Math.abs(x))}},15)
 addEventListener('lbw:voice',({detail:key})=>{
 if(!monty119[key])return
 const n=voice17.node,start=actx10.currentTime,q=document.querySelector('dialog[open] article:last-child')
 const r={key,d:n.buffer.duration,peak:0,at:mode==='home'?(v.currentTime-menuEpoch14)%30:null,
 caption:q?q.querySelector('strong').innerText:game?.chat17?.line||el('chat').textContent,
 shown:q?+getComputedStyle(q).opacity:!el('chat').hidden}
 mLog.push(r)
 n.addEventListener('ended',()=>{r.done=actx10.currentTime-start})
 })
}""")
lines=['टिफ़िन लाया?','होमवर्क किया?','अबे! पीछे से कौन था बे?','अरे! मेरे बाल, यार!','इस बार पीछे भी आँखें हैं मेरी!','छुट्टी की घंटी तक खेलेंगे!']
def hear(i):
 k='monty119-'+str(i)
 p.wait_for_function("mLog.some(r=>r.key==='"+k+"'&&r.done)",timeout=34000)
 r=ev("mLog.find(r=>r.key==='"+k+"')")
 log(i,r)
 assert r['caption']==lines[i] and r['peak']>.05 and r['done']>=r['d']-.035
 if i!=3:assert r['shown']
 if i<2:assert 3.62<=r['at']-15*i<3.96 and r['at']-15*i+r['d']<5.32
hear(0);hear(1)
ev("brief7(1);true")
hear(2)
wait("!document.querySelector('dialog[open]')")
tap('#card button.press:first-child')
wait("game?.active&&game.clock>3&&!voice17")
ev("""()=>{let g=game;g.path={hit:0,precision:.7,end:[641,254]};g.next=100;g.random=()=>.99;impact5(g)}""")
hear(3)
ev("home();hub11();true")
wait("!!document.querySelector('.period11')")
for period,i in [(0,4),(5,5)]:
 ev(f'prep11({period});true')
 hear(i)
 wait("!document.querySelector('dialog[open]')")
check('mLog.length===6')
assert not failed and not errors
log('Monty 6/6 passed')
br.close()
