"""Check chapter and seating triggers with decoded, timed voice events."""
exec(open('webqa.py').read())
import csv
name=sys.argv[1]
key=name+'119-'
rows=list(csv.DictReader(open('../docs/'+name+'119.csv')))
tap('nav button:nth-child(2)')
wait("actx10.state==='running'&&musicOK")
ev("""()=>{
 guest.avatar=0;guest.training=true;guest.wins=guest.wins2=guest.wins3=1
 window.rec=[];window.drawn=[];const tagger=tag;tag=(...a)=>{drawn.push(a[0]);return tagger(...a)}
 addEventListener('lbw:voice',({detail:key})=>{
  const v=voice17,n=v.node,start=actx10.currentTime,el=document.querySelector('dialog[open] .said17:last-of-type')||[...document.querySelectorAll('dialog[open] .said17')].at(-1)
  const row={key,d:n.buffer.duration,caption:el?el.querySelector('strong').textContent:v.chat?.bubble.line||document.querySelector('.sheet .note11 b')?.textContent,visible:el?+getComputedStyle(el).opacity:v.chat?drawn.includes(v.chat.bubble.line):!!document.querySelector('.sheet .note11 b')?.offsetWidth,overlap:rec.some(r=>!r.end)}
  rec.push(row);n.addEventListener('ended',()=>row.end=actx10.currentTime-start)
 })
 window.fireTest=(who,combo)=>{
  const g=Object.assign(makeRound(true,50),{school:true,seats:[who,8,9,11],path:{precision:.8},clock:6,combo})
  touch17(g,0);detail17(g)
  return g.chatEnd-g.clock
 }
}""")
def verify(i):
 k=key+str(i)
 wait(f"rec.find(r=>r.key==='{k}')?.end>0")
 r=ev(f"rec.find(r=>r.key==='{k}')")
 log(r)
 assert r['visible'] and r['caption']==rows[i]['Hindi'] and not r['overlap']
 assert abs(r['d']-float(rows[i]['Seconds']))<.01 and r['end']>r['d']-.035
for i,fn in enumerate({'kabir':['brief7(2)','prep11(1)'],'veer':['brief7(2)','prep11(2)'],'zoya':['brief7(3)','prep11(3)']}[name]):
 if i:ev('home();hub11();true');wait("haveWeb.has('school')")
 ev(fn);verify(i);wait("!document.querySelector('dialog[open]')")
if name=='zoya':
 ev('hub11(2)');verify(2)
 check("rec.at(-2).key==='c30'&&document.querySelector('.note11 img').src===pool.Zoya.src")
else:
 for i in [2,3]:
  assert ev(f"fireTest({2 if name=='kabir' else 3},{i-2})")>=float(rows[i]['Seconds'])
  verify(i)
check("!rec.some(r=>r.overlap)")
assert not errors and not failed
log('PASS',name,touch)
br.close()
