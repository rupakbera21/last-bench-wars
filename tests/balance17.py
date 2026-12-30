exec(open('webqa.py').read())
ev('guest.avatar=0;save5()')
bot="""manual=true;window.bot17=(novice,misses)=>{
 const g=game;let warnings=0,check=null,stages=[],fired=0,delay=0
 for(let j=0;g.active&&j<5200;j++){
  if(g.check&&g.check!==check){warnings++;check=g.check}
  if(g.live&&!g.free&&!g.final){
   if(g.turn>.24||g.watch)delay+=.05;else delay=0
   if(!g.hidden&&delay>(novice?.94:.23))cover5(g)
   if(g.hidden&&g.turn<.14&&!g.watch)cover5(g)
  }
  if(!novice&&g.counter?.stage==='air'&&g.counter.flight.duration-g.counter.t<.185)dodge5(g)
  if(g.live&&ready8(g)&&!novice)use8(g)
  if(['fold1','fold2','tuck','pull','load'].includes(g.phase))action5(g,g.phase)
  if(g.phase==='aim'){
   let id=[0,1,2,3,'sir'].find(i=>eligible6(g,i)&&!g.got[i])
   let aim=!g.live?[641,254]:id==='sir'?[770,199]:pupilPos(id,g.clock)
   if(id>=2){aim[0]+=id===2?2:-5;aim[1]-=g.period===2?29:16}
   g.aim=(g.events11||0)<misses?[946,139]:aim
  }
  pump5(g,.05)
  if(g.events11>fired){stages.push(g.path.hit);fired++}
 }
 paint5()
 return [g.result,g.sheets,warnings,Math.round(g.peak||0),g.slips,stages,g.spent8||false,g.mult]
};true"""
ev(bot)
def run(i,novice=False,misses=0):
 ev(f"home();slot11={max(0,i-5)};beginFP({repr(['tutorial','mission','cross','relay','bell'][i] if i<5 else 'school')})")
 wait('game?.active')
 result=ev(f'bot17({int(novice)},{misses})')
 log(i,ev('[game.avatar,game.item,game.band]'),novice,result)
 return result
for i in range(11):
 r=run(i)
 if r[0] not in ('win','pass'):break
 if i:
  before=ev('JSON.stringify(guest)')
  ev("el('five17')?.click();paint5();results5(game);true")
  assert before==ev('JSON.stringify(guest)')
check('guest.training&&open7()===4&&guest.wins4>0&&school11.won.every(Boolean)')
stats=ev('[guest.stars9,school11.points,guest.wins4,guest.stock]')
p.reload(wait_until='domcontentloaded');wait('painted')
assert stats==ev('[guest.stars9,school11.points,guest.wins4,guest.stock]')
ev(bot)
for i in range(1,11):
 ev('guest.avatar=1;guest.kit9=[0,6]')
 run(i,True,2)
for avatar in range(6):
 ev(f'guest.avatar={avatar};guest.kit9=[{avatar},{6+avatar%4}]')
 for i in range(1,11):
  run(i,False,int(avatar==5))
assert not errors and not failed,(errors,failed)
br.close()
