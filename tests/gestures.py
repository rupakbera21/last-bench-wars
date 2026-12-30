exec(open("webqa.py").read())
ev("manual=true")
if touch:tap('nav button:first-child')
cdp=p.context.new_cdp_session(p)
def swipe(x,y,xx,yy):
 def xy(a,b):return (bb['x']+a*bb['width']/1280,bb['y']+b*bb['height']/720)
 x,y=xy(x,y);xx,yy=xy(xx,yy)
 if touch:
  for k,d in [('touchStart',[dict(x=x,y=y)]),('touchMove',[dict(x=xx,y=yy)]),('touchEnd',[])]:cdp.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':d})
 else:
  p.mouse.move(196,110)
  p.mouse.move(x,y);p.mouse.move(xx,yy,steps=4)
def step(n):ev(f"pump5(game,{n});paint5()")
def check(expr):
 if not ev(expr):raise Exception(expr,ev('[game.phase,game.events,game.item,game.band]'))
for i in range(6):
 for j in range(4 if 'full' in sys.argv else 1):
  ev(f"home();trial9=[{i},{6+j}];beginFP('practice')")
  wait("game?.type==='practice'&&!!reel10.fine");step(1.16)
  check("reel10.fine.every(strip=>Object.keys(strip).length===39&&Object.values(strip).every(f=>f.img.naturalWidth))")
  bb=p.locator('#playfield').bounding_box()
  if i<2:
   if j==0:snap('paper'+str(i))
   check("game.phase==='fold1'");swipe(641,485,640,358);check("game.phase==='fold1'")
   swipe(642,380,643,490);check("game.phase==='crease1'");step(1.2);check("game.phase==='fold2'")
   swipe(612,429,717,429);check("game.phase==='fold2'");swipe(648,416,647,505);check("game.phase==='crease2'");step(2.4)
   if j==0:snap('tuck'+str(i))
  else:
   swipe(690,558,575,558);check("game.phase==='load'")
   swipe(589,550,714,556);check("game.phase==='handling'");step(2.4)
   check("!game.events.some(e=>e[0].startsWith('crease'))")
  check("game.phase==='tuck'");tap('#doit');step(1.71);check("game.phase==='pull'&&game.reelChoice===reel10.fine");tap('#doit');step(1.9);check("game.phase==='aim'")
  x,y=bb['x']+641*bb['width']/1280,bb['y']+254*bb['height']/720
  if touch:p.touchscreen.tap(x,y)
  else:p.mouse.move(x,y)
  step(3.95-ev('game.phaseT'));check("game.phase==='aim'");step(.1);check("game.phase==='flight'");step(3.5);check("game.result==='pass'")
 log('pass',i,j+1)
log('errors',errors,failed);br.close()
assert not errors and not failed, (errors,failed)
