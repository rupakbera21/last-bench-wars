"""Chromium event/timing and roster checks. Run each part in its own browser."""
exec(open('webqa.py').read())
import csv,glob,re
part=sys.argv[1]
rows={r['Clip']:r for f in glob.glob('../docs/sen119*.csv') for r in csv.DictReader(open(f))}
assert len(rows)==86
tap('nav button:nth-child(2)')
wait("actx10.state==='running'&&musicOK")
ev("""()=>{
 guest.avatar=0;guest.training=true;guest.wins=guest.wins2=guest.wins3=1
 home();hub11()
 window.eventsS=[];window.drawS=[];const draw=tag
 tag=(...args)=>{drawS.push(args[0]);return draw(...args)}
 window.makeS=()=>Object.assign(makeRound(true,50,()=>.99),{item:0,clock:5,next:30,avatar:2})
 const meter=actx10.createAnalyser(),samples=new Float32Array(2048)
 lineGain18.connect(meter)
 setInterval(()=>{const r=eventsS.at(-1);if(r&&!r.end){
  meter.getFloatTimeDomainData(samples);for(let x of samples)r.peak=Math.max(r.peak,Math.abs(x))
 }},16)
 addEventListener('lbw:voice',({detail:key})=>{
  const n=voice17.node,t=actx10.currentTime,s=voice17.sen
  const panel=[...document.querySelectorAll('dialog[open] .said17')].at(-1)
  if(s){drawS.length=0;senCaption119(s)}
  const r={key,d:n.buffer.duration,t,peak:0,caption:s?s.sen119.caption:panel?.querySelector('strong').textContent,shown:s?drawS.includes(s.sen119.caption):panel&&+getComputedStyle(panel).opacity===1,overlap:eventsS.some(e=>!e.end)}
  eventsS.push(r);n.addEventListener('ended',()=>r.end=actx10.currentTime-t)
 })
}""")
wait("haveWeb.has('school')")
check("Array.from({length:29},(_,i)=>caught119({seats:[7,9,11,i]},3)===i&&sirClips119.names[i][1].replace(/[ऽ!]/g,'')===roll11[1][i]).every(Boolean)")
check("[-1,0,1,2,3,4,5].every((avatar,i)=>caught119({avatar},-1)===[35,29,30,31,32,33,34][i])")
check("[1,3,5].every(period=>!senPresent119({period,live:true,free:period!==1}))")
def hear(group,i,cmd):
 k='sen119-'+group+'-'+str(i)
 ev('()=>{'+cmd+'}')
 p.wait_for_function(f"eventsS.at(-1)?.key==='{k}'&&eventsS.at(-1).end>0",timeout=20000)
 r=ev("eventsS.at(-1)");log(r)
 assert r['shown'] and r['caption']==rows[k]['Hindi'] and not r['overlap']
 assert abs(r['d']-float(rows[k]['Seconds']))<.014 and r['end']>r['d']-.035 and r['peak']>.02
if part=='names':
 for i in range(36):
  cmd=f"let g=makeS();g.seats=[8,4,{i},13];g.avatar={i-29 if i<35 else -1};punish(g,{2 if i<29 else -1});tick5(g)"
  hear('names',i,cmd)
if part=='teacher':
 for i in range(8):
  hear('teaching',i,'tick5(makeS())')
 for i in range(8):
  hear('suspicion',i,f"let g=makeS();g.sus={36 if i<5 else 76};rotation119.suspicion{0 if i<5 else 5}={i};check5(g,'real');g.clock+=1;tick5(g)")
if part=='turns':
 for i in range(12):
  hear('turning',i,f"let g=makeS();rotation119.turning0={i};check5(g,'real');g.clock+=1;tick5(g)")
 for i in range(8):
  hear('directhit',i,f"let g=makeS();rotation119.directhit0={i};g.path={{hit:'sir'}};impact5(g);tick5(g)")
if part=='caught':
 for i in range(11):
  hear('duster' if i<10 else 'names',i if i<10 else 36,f"let g=makeS();rotation119.catch0={i};punish(g,-1);g.duster.call119=null;tick5(g)")
if part=='story':
 for i,cmd in enumerate(['brief7(4)','prep11(4)']):
  hear('full',i,cmd);wait("!document.querySelector('dialog[open]')")
 hear('full',2,"let g=makeS();g.level=4;g.hits=2;g.final=g.victory=true;g.path={hit:'sir'};impact5(g);tick5(g)")
 ev("guest.avatar=2;beginFP('mission');true");wait("game?.active&&!voice17&&game.clock>3")
 ev("rotation119.catch0=0;punish(game,-1);true")
 wait("game.result==='caught'")
 a,b=ev('eventsS.slice(-2)');log(a,b)
 assert [a['key'],b['key']]==['sen119-names-31','sen119-duster-0']
 assert all(r['end']>r['d']-.035 and r['shown'] and not r['overlap'] for r in [a,b])
assert not errors and not failed
log("PASS",part,touch)
br.close()
