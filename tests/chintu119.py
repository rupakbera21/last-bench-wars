"""Real-time playback. Inject deterministic round states to exercise rare events."""
exec(open('webqa.py').read())
tap('nav button:nth-child(2)')
wait("actx10.state==='running'")
ev("""()=>{
 guest.avatar=0;guest.training=true
 window.rec={};window.testRound=()=>Object.assign(makeRound(true,50,()=>0),{item:0,path:{precision:.2},clock:10,next:100})
 const meter=actx10.createAnalyser(),buf=new Float32Array(2048)
 lineGain18.connect(meter)
 setInterval(()=>{let r=rec[voice17?.key];if(r){meter.getFloatTimeDomainData(buf);for(let x of buf)r.peak=Math.max(r.peak,Math.abs(x))}},16)
 addEventListener('lbw:voice',({detail:k})=>{
  if(!chintu119[k])return
  let n=voice17.node,at=actx10.currentTime
  let r=rec[k]={peak:0,d:n.buffer.duration,phase:game?.phase,mode,opacity:document.querySelector('dialog[open] .said17')?.className}
  n.addEventListener('ended',()=>r.elapsed=actx10.currentTime-at)
 })
 warm14('school','acting');intro()
}""")
def cue(i,cmd=''):
 if cmd: ev('()=>{'+cmd+'}')
 k='c'+str(i)
 try:p.wait_for_function('rec.'+k+'?.elapsed>0',timeout=34000 if i in [11,12] else 11500)
 except:
  log(k,ev('[mode,voice17?.key,game?.phase,Object.keys(rec),webBusy]'),errors);raise
 r=ev('rec.'+k);log(k,r)
 assert r['peak']>.02 and abs(r['d']-ev('chintu119.'+k))<.05 and r['elapsed']>=r['d']-.04
for i in range(8,13):cue(i)
for i,phase in enumerate(['tuck','pull','aim'],13):cue(i,"state5(game,'"+phase+"');sound5(game)")
cue(16,"game.path={hit:'circle',end:[641,254]};end5(game,'pass');paint5()")
ev("home();true")
cue(30,'hub11(2)')
ev('closeMenu();true')
for i in [0,1,2,24,25,26,27,28,29]:
 ch=[1,3,4][i] if i<3 else i-19
 cue(i,f"comic13('test','test',tales7[{ch}]||[['Chintu',periods17[{ch}-5]],['Monty','']],{ch})")
 check(f"!!rec.c{i}.opacity")
 tap('dialog button:first-of-type')
for i in range(5):
 cue(i+3,f"slot11=1;school11.season={[4,0,2,1,3][i]};beginFP('school')")
 ev('home();true')
ev("hub11(1);stop17();true")
for i,cmd in [(17,"g.path={};touch17(g,'wall')"),(18,"g.dodgeTime=9.9;g.counter={stage:'air',late17:true,t:.99,flight:{duration:1,hit:'past',path:[{t:0,p:[9,9,9]},{t:1,p:[9,9,9]}]}};returnFire(g,.02)"),(19,"g.sheets=1;tick5(g)"),(20,"check5(g)"),(21,"g.period=1;check5(g)"),(31,"g.combo=1;g.path.precision=.8;touch17(g,0)"),(22,"g.combo=1;touch17(g,0)"),(23,"g.path={};touch17(g,'desk')")]:
 cue(i,'const g=testRound();'+cmd)
check('Object.keys(rec).length===32')
assert not errors and not failed
log('32 passed')
br.close()
