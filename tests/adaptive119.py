"""Exercise frame pacing, quality bounds, rendered poses and pointer mapping."""
exec(open('webqa.py').read())
tap('nav button:nth-child(2)')
ev('manual=true;guest.avatar=0;guest.training=true;beginFP("mission");true')
wait('game?.active && !!reel10.fine')
result=ev("""()=>{
 const q=adaptive119, g=game
 q.tier=0;q.reset()
 let now=1000
 function feed(n,dt){for(let i=0;i<n;i++)q.sample(now+=dt)}
 function expect(ok,msg){if(!ok)throw Error(msg)}
 feed(60,16.7);feed(1,240);feed(40,16.7)
 expect(q.tier===0,'single event dropped quality')
 feed(10,50);expect(q.tier===1,'moderate pressure')
 feed(12,83);expect(q.tier===3,'severe pressure')
 feed(120,16.7);feed(1,2000);feed(240,16.7)
 expect(q.tier===3,'resumed too early')
 feed(170,16.7);expect(q.tier===2,'no gradual recovery')
 feed(800,16.7);expect(q.tier===0,'full quality not restored')
 const before=[g.clock,g.phaseT,g.sheets,g.aim.join(),g.phase]
 const widths=[]
 for(const tier of [0,1,2,3,0]){
  q.tier=tier;paint5()
  const b=cv.getBoundingClientRect()
  const point=xy5({clientX:b.x+b.width*.25,clientY:b.y+b.height*.75})
  expect(Math.abs(point[0]-320)<.01&&Math.abs(point[1]-540)<.01,'pointer moved')
  expect(cv.width*9===cv.height*16 && scenery18.w===cv.width,'scene cache mismatch')
  widths.push(cv.width)
 }
 expect(before.join()===[g.clock,g.phaseT,g.sheets,g.aim.join(),g.phase].join(),'game state changed')
 expect(widths[0]===widths[4]&&widths[0]>=1024&&widths[0]<=1600&&widths.slice(1,4).join()==='1024,800,672','bounds')
 return widths
}""")
log('Canvas widths',result)
ev("game.phase='pull';game.next=999;game.check=null;paint5();action5(game,'pull');pump5(game,.92);true")
for tier in (0,3):
 ev(f"adaptive119.tier={tier};paint5();true")
 check("game.phase==='drawing'&&game.reelChoice===reel10.fine")
 snap('Quality'+str(tier))
ev("pump5(game,1.5);paint5();true")
check("game.phase==='aim'")
ev("game.aim=[599,312];game.phaseT=3.97;pump5(game,.04);paint5();true")
check("game.phase==='flight'")
assert not errors and not failed,(errors,failed)
log('PASS adaptive renderer and shot timing')
br.close()
