exec(open("webqa.py").read())
ev('manual=true;guest.avatar=0;guest.training=true;guest.wins=guest.wins2=guest.wins3=1;brief7(1)')
p.wait_for_timeout(2550);snap('Comic')
tap('#sequence13 button')
for i in [2,3,4]:
 ev(f"brief7({i})");tap('#sequence13 button')
ev('home();hub11()');wait("!!document.querySelector('.period11')")
for i in range(6):
 ev(f"prep11({i})");log(i,ev("document.querySelector('dialog[open]').textContent"));tap('dialog[open] button')
ev("home();beginFP('mission')");wait("game?.active")
def step(n):ev(f"pump5(game,{n});paint5()")
def shoot():
 ev("game.next=999;game.phase='aim';game.aim=[770,203];fire5(game)");step(.95)
 log(ev('[game.path.hit,game.phase,game.sus,game.clock]'))
shoot()
check("game.sus===70");ev("cover5(game)");step(3);check("game.sus===70");step(3);check("game.sus>60&&game.sus<70");ev("cover5(game)");step(.4)
shoot();check("game.duster?.id===-1");ev("cover5(game)");step(.97);snap('Duster');step(.6);check("game.result==='caught'&&game.rep===game.startRep-10");snap('Over')
ev("beginFP('mission')");wait("game?.active");check("game.sus===0");log('OK',errors);br.close()
assert not errors and not failed, (errors,failed)
