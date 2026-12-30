"""No ending spoilers on failure, earlier wins or immediate exit."""
exec(open('webqa.py').read())
tap('nav button:nth-child(2)')
ev("guest.avatar=0;guest.training=true;guest.wins3=1;window.reveals=0;addEventListener('lbw:voice',e=>{if(e.detail==='meera119-3')reveals++});true")
for kind,result,leave in [('mission','win',False),('bell','caught',False),('bell','win',True)]:
 ev(f"beginFP('{kind}');true")
 wait("game?.active&&prize17.naturalWidth>0")
 ev(f"end5(game,'{result}');paint5();"+('home();' if leave else '')+"true")
 p.wait_for_timeout(1650)
 check('reveals===0')
 ev('home();true')
assert not errors and not failed
log('No premature reveal')
br.close()
