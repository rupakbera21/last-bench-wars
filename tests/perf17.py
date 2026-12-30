"""Simulate delayed HD delivery during a pull. Sample real frame intervals in software Chromium."""
exec(open('webqa.py').read())
p.mouse.click(8,8)
ev('manual=true;guest.avatar=0;guest.training=true;beginFP("mission")')
wait('game?.active&&!!reel10.fine')
ev("""game.next=999;game.phase='pull';window.keep=reel10.fine;reel10.ready=reel10.fine=null;paint5();action5(game,'pull');pump5(game,.17);reel10.fine=keep;paint5()""")
check('game.reelChoice===false')
ev("pump5(game,1.6);paint5()")
check('game.phase==="aim"&&!game.reelChoice')
ev("beginFP('mission');game.next=999;game.phase='pull';paint5();true")
check('game.reelChoice===keep')
tap('#doit')
ev("""window.frames=[];window.samples=new Set;last5=performance.now();manual=false;
requestAnimationFrame(function frame(t){
 if(!game||game.phase!=='drawing')return
 frames.push(t);samples.add(Math.round(position10(game,'drawing',game.phaseT)));requestAnimationFrame(frame)
});true""")
wait("game.phase==='aim'")
log('pull frames, visible poses, ms',ev('[frames.length,samples.size,frames.at(-1)-frames[0]]'))
ev("manual=true;game.aim=[599,312];game.phaseT=3.97;pump5(game,.02)")
check('game.phase==="aim"')
ev("pump5(game,.03)");check('game.phase==="flight"')
p.emulate_media(reduced_motion="reduce")
ev('beginFP("mission");game.next=999;retaliate(game,0);while(game.counter.stage!=="air")tick5(game);while(game.counter.flight.duration-game.counter.t>.16)tick5(game);dodge5(game);while(game.counter)tick5(game);paint5()')
check("game.speed===1&&game.perfect17>0&&calm15.matches")
log('Timing PASS',errors,failed)
assert not errors and not failed
br.close()
