"""Check Meera by character ID, including rearranged seating and mute."""
exec(open('webqa.py').read())
tap('nav button:nth-child(2)')
wait("actx10.state==='running'&&musicOK")
ev("""()=>{
 window.hits=[];window.drawn=[];const realTag=tag;tag=(...a)=>{drawn.push(a[0]);return realTag(...a)}
 window.seatTest=id=>{
 const g=Object.assign(makeRound(true,50),{school:true,seats:[6,9,1,11],path:{precision:.9},clock:4})
 touch17(g,id);detail17(g)
 return [voice17?.key,g.chat17?.line,g.chatEnd-g.clock]
 }
 addEventListener('lbw:voice',e=>hits.push(e.detail))
}""")
check('!seatTest(0)[0]')
check("seatTest(2)[0]==='meera119-2'")
wait("hits.includes('meera119-2')")
check("drawn.includes('अरे! मेरी चोटी बच गई!')")
tap('#sound')
check("silent&&!voice17&&!seatTest(2)[0]")
tap('#sound')
check('!silent')
check("seatTest(2)[2]>2.16")
wait("hits.length>=2&&!voice17")
assert not errors and not failed
log('Seat and mute checks passed')
br.close()
