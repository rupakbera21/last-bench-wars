"""Do not let Playwright evaluation confer user activation before the first real input."""
import os
defer_ready=True
os.environ.setdefault('AUTOPLAY','document-user-activation-required')
exec(open('webqa.py').read())
cdp=p.context.new_cdp_session(p)
def observe(js):
 return cdp.send('Runtime.evaluate',{'expression':js,'returnByValue':True,'userGesture':False})['result'].get('value')
for i in range(300):
 if observe("typeof ambience18!=='undefined'&&!!ambience18"):break
 p.wait_for_timeout(150)
state="([actx10.state,navigator.userActivation.hasBeenActive,musicOK,silent,el('hint18').textContent])"
log('No gesture',observe(state))
assert observe('!!ambience18&&!silent&&!navigator.userActivation.hasBeenActive')
if not observe("musicOK"):
 assert observe("el('hint18').textContent.length>0")
 snap("Locked18")
tap('.stack button:nth-child(2)')
wait("game?.active&&voice17?.key==='c12'&&!!voice17.node&&musicOK")
log('Practice gesture',ev(state))
assert not errors and not failed
br.close()
