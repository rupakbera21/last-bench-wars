"""Render actual pull frames at 60 Hz and measure projected fingertips and pixel changes."""
exec(open('webqa.py').read())
p.mouse.click(8,8)
ev('manual=true;guest.avatar=0;guest.training=true;beginFP("mission")')
wait("game?.active&&!!reel10.fine")
data=ev("""()=>{
 const g=game,results=[]
 for(const aim of [[644,407],[15,45],[1270,700]]){
  g.aim=aim;g.phase='pull';hand5(g);g.phase='drawing'
  const d=tempo10(g,'drawing'),N=Math.ceil(d*60),seq=[],diff=[]
  let prev
  const actual=drawRig10
  drawRig10=(g,f,x,y)=>{
   const tip=poseShift18(f,135).map((v,i)=>v+tips18[0][i]+(i%2?y:x))
   seq.push(tip)
   actual(g,f,x,y)
  }
  for(let i=0;i<=N+4;i++){
   g.phaseT=i*d/N;if(i>=N)g.phase='aim'
   c.setTransform(.4,0,0,.4,0,0);c.clearRect(0,0,1280,720);hand5(g)
   let im=c.getImageData(0,0,512,288).data,v=0,m=0
   for(let k=0;k<im.length;k+=4){m+=im[k];if(prev)v+=Math.abs(im[k]-prev[k])}
   if(m<150000)throw Error('missing hand')
   if(prev)diff.push(v/m)
   prev=im
  }
  drawRig10=actual
  const speed=seq.slice(1).map((point,i)=>point.map((v,j)=>v-seq[i][j]))
  const acc=speed.slice(1).map((p,i)=>Math.max(...p.map((v,j)=>Math.abs(v-speed[i][j]))))
  results.push({aim,N,peak:Math.max(...speed.flat().map(Math.abs)),acceleration:Math.max(...acc),mask:Math.max(...diff),last:diff.slice(-6)})
 }
 return results
}""")
for r in data:
 log(r)
 assert not any(r['last'][-4:])
 if 'baseline' not in sys.argv:assert r['acceleration']<3 and r['peak']<16
assert not errors and not failed
br.close()
