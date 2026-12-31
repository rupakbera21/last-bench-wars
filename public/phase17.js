// Round effects use the simulation clock. Artwork and dialogue use a separate clock.
let voice17=null, bus17, noise17, fan17, beat17, intro17, bookReady17=false
const clips18=new Map()
const warm119=new Set(["veer119-3","sen119-names-21","sen119-suspicion-3","sen119-turning-9"])
const chintu119={"c0": 3.045, "c1": 2.225, "c2": 1.605, "c3": 2.545, "c4": 1.505, "c5": 1.745, "c6": 2.065, "c7": 2.005, "c8": 1.165, "c9": 0.945, "c10": 1.145, "c11": 2.125, "c12": 2.445, "c13": 1.445, "c14": 0.825, "c15": 2.165, "c16": 3.085, "c17": 2.585, "c18": 2.545, "c19": 2.485, "c20": 1.785, "c21": 1.845, "c22": 2.605, "c23": 2.785, "c24": 2.765, "c25": 3.125, "c26": 2.585, "c27": 2.185, "c28": 2.465, "c29": 2.445, "c30": 1.545, "c31": 1.925}
const monty119={"monty119-0": 0.895, "monty119-1": 1.205, "monty119-2": 1.905, "monty119-3": 2.285, "monty119-4": 2.666, "monty119-5": 2.201}
const meera119={"meera119-0": 1.52, "meera119-1": 0.965, "meera119-2": 2.165, "meera119-3": 3.194}
const cast119={"kabir119-0": 2.97, "kabir119-1": 2.385, "kabir119-2": 2.07, "kabir119-3": 2.006, "veer119-0": 1.99, "veer119-1": 2.83, "veer119-2": 2.095, "veer119-3": 2.324, "zoya119-0": 2.61, "zoya119-1": 2.81, "zoya119-2": 2.321}
// Keep the teacher on the existing single dialogue channel. A pupil ID is
// independent of desk position, and the player's portrait uses its own index.
const sirClips119={"full": [[2.495, "घंटी से पहले कोई नहीं उठेगा!"], [3.1, "एक आवाज़ और… सबकी कॉपी चेक!"], [1.504, "किसकी पर्ची है ये?!"]], "names": [[1.21, "मोंटीऽऽऽ!"], [1.165, "मीराऽऽऽ!"], [1.12, "कबीरऽऽऽ!"], [0.925, "वीरऽऽऽ!"], [0.905, "यश!"], [0.915, "परीऽऽऽ!"], [0.875, "देव!"], [0.99, "रियाऽऽऽ!"], [0.995, "जूही!"], [1.17, "अंश!"], [0.885, "दियाऽऽऽ!"], [1.015, "सिड!"], [0.905, "अवि!"], [1.046, "नूर!"], [1.155, "अर्जुनऽऽऽ!"], [0.96, "पियाऽऽऽ!"], [1.195, "माही!"], [1.075, "विक्कीऽऽऽ!"], [1.125, "ईशा!"], [0.895, "जय!"], [1.0, "ओम!"], [0.995, "सियाऽऽऽ!"], [1.115, "कुणालऽऽऽ!"], [1.16, "कियाराऽऽऽ!"], [1.085, "नैना!"], [1.175, "बिट्टूऽऽऽ!"], [1.155, "आशा!"], [1.055, "समर!"], [1.095, "आदि!"], [1.015, "ताराऽऽऽ!"], [1.01, "नील!"], [1.17, "ज़ोयाऽऽऽ!"], [1.155, "ऋषि!"], [1.0, "इरा!"], [1.015, "अमनऽऽऽ!"], [1.525, "चिंटूऽऽऽ!"], [3.432, "रंगे हाथों पकड़ लिया! अब ये लो!"]], "duster": [[2.955, "बहुत शौक है पर्ची उड़ाने का?! ये लो!"], [2.465, "सब देख लिया मैंने! ये लो!"], [3.29, "बहुत बढ़िया निशाना है! अब मेरा देखो!"], [3.045, "मेरी क्लास में बदमाशी?! ये लो!"], [1.82, "बहुत उड़ रहे हो आजकल!"], [2.575, "क्रिकेट खेलना है ना? कैच करो!"], [1.621, "अब आया ना मज़ा?!"], [2.695, "तुम्हारी शरारतें आज ख़त्म!"], [2.845, "न्यूटन का तीसरा नियम समझाता हूँ!"], [2.384, "ये लो! स्पेशल डिलीवरी!"]], "turning": [[3.095, "हम्म्म्म… पीछे क्या हो रहा है?"], [1.245, "कौन है वहाँ?!"], [2.24, "मुझे सब सुनाई दे रहा है!"], [1.655, "आख़िरी बेंच वाले!"], [2.04, "ये खुसुर-पुसुर कैसी है?!"], [1.975, "कुछ तो गड़बड़ है…"], [2.635, "सबकी नज़र बोर्ड पर होनी चाहिए!"], [2.06, "पढ़ने आए हो या खेलने?!"], [1.53, "ये आवाज़ कहाँ से आई?"], [2.025, "किसकी हँसी निकल रही है?!"], [2.666, "हम भी कभी स्टूडेंट थे, बेटा!"], [1.973, "मेरे पीछे भी आँखें हैं!"]], "suspicion": [[1.435, "हम्म्म्म…"], [1.805, "अजीब बच्चे हैं…"], [2.015, "मेरा वहम था शायद…"], [1.815, "आजकल के बच्चे भी ना…"], [1.965, "एक दिन भी चैन नहीं है…"], [1.505, "देख रहा हूँ मैं…"], [1.755, "आख़िरी चेतावनी है!"], [2.029, "अबकी बार कोई नहीं बचेगा!"]], "teaching": [[2.23, "तो बच्चों, ध्यान से समझो।"], [3.18, "मान लीजिए एक्स बराबर पाँच है।"], [2.305, "ये सवाल परीक्षा में आएगा!"], [2.87, "ए प्लस बी का होल स्क्वायर…"], [2.145, "अरे भाई, लिख भी लो!"], [2.695, "अब दोनों तरफ़ दो से भाग देंगे।"], [2.485, "कल सबकी होमवर्क कॉपी चाहिए!"], [3.193, "समझ में आ रहा है या मैं अकेले ही पढ़ रहा हूँ?"]], "directhit": [[1.035, "अरेऽऽऽ!!!"], [2.025, "किसकी हिम्मत हुई?!"], [1.8, "मेरे ऊपर पर्ची?!"], [1.775, "अब तो हद हो गई!"], [2.225, "पूरी क्लास खड़ी हो जाओ!"], [2.28, "प्रिंसिपल को बुलाता हूँ अभी!"], [3.39, "अच्छा! अब मास्टरजी भी निशाना बनेंगे?!"], [1.603, "कौन था वोऽऽऽ?!"]]}
const sirKey119=(group,i)=>'sen119-'+group+'-'+i
for(const [group,rows] of Object.entries(sirClips119))
 rows.forEach(([duration],i)=>cast119[sirKey119(group,i)]=duration)
const senPresent119=g=>g.live&&!g.free&&g.period!==1
const caught119=(g,id)=>id<0?(Number.isInteger(g.avatar)&&g.avatar>=0&&g.avatar<6?29+g.avatar:35):(g.seats?.[id]??id)
const rotation119={teaching0:0}
function pick119(group,start=0,end=sirClips119[group].length){
 const k=group+start
 const i=rotation119[k]??(start+Math.floor(Math.random()*(end-start)))
 rotation119[k]=i+1>=end?start:i+1
 return i
}
function senSay119(g,group,i){
 if(!senPresent119(g)||voice17||g.paused||g.result)return false
 const [duration,caption]=sirClips119[group][i],key=sirKey119(group,i)
 const sound=speak17(key)
 g.sen119={key,caption,until:g.clock+duration,sound}
 g.senNext119=g.clock+duration+3
 if(sound)sound.sen=g
 return true
}
function senCaption119(g){
 const cue=g.sen119
 if(!cue)return
 const speaking=cue.sound&&voice17===cue.sound
 if(speaking?!cue.sound.started:cue.sound||g.clock>=cue.until)return
 tag(cue.caption,640,g.final?115:g.duster?154:561,21,navy,cream)
}
function senHit119(g){
 if(!senPresent119(g))return
 const group=g.victory?'full':'directhit'
 g.hitLine119=[group,g.victory?2:pick119(group)]
 if(!silent&&!manual)clip18(sirKey119(...g.hitLine119))
}
function handleHit119(g){
 if(!g.hitLine119)return
 if(senSay119(g,...g.hitLine119))g.hitLine119=null
}
function senTick119(g){
 if(!senPresent119(g))return
 if(g.hitLine119)return handleHit119(g)
 if(voice17||g.final||g.alert13&&g.clock<g.hold13||g.counter||g.warning>g.clock||g.clock<(g.chatEnd||0)||g.clock<(g.senNext119||3))return
 const q=g.check
 if(q&&g.clock>=q.start&&!q.spoke119&&(g.teacher==='turn'||g.teacher==='watch'||g.teacher==='feint')){
  q.spoke119=true
  if(g.sus>=58)senSay119(g,'suspicion',pick119('suspicion',5))
  else if(g.sus>=24||g.teacher==='feint')senSay119(g,'suspicion',pick119('suspicion',0,5))
  else senSay119(g,'turning',pick119('turning'))
 }else if(!q&&!g.period&&g.teacher==='writing'&&!g.hidden&&g.clock>=(g.lesson119||3)&&!['aim','drawing','flight'].includes(g.phase)){
  const i=rotation119.teaching0??0
  if(g.next-g.clock>sirClips119.teaching[i][0]+.6){
   senSay119(g,'teaching',pick119('teaching'))
   g.lesson119=g.clock+17
  }
 }
}
function prepareCatch119(g,d){
 if(!senPresent119(g)||manual)return
 const name=caught119(g,d.id),i=pick119('catch',0,11)
 d.call119=['names',name]
 d.response119=i===10?['names',36]:['duster',i]
 if(!silent)for(const args of [d.call119,d.response119])clip18(sirKey119(...args))
}
// Wait for the name, then let the throw land on the end of the reaction.
// Use audio time on slow devices and a bounded fallback if decoding stalls.
function waitCatch119(g,d,dt){
 if(!d.call119&&!d.response119&&!d.reply119)return false
 d.age119=(d.age119||0)+dt
 if(d.age119>13)return false
 if(g.hitLine119){handleHit119(g);return true}
 if(d.reply119){
  const cue=d.reply119
  if(cue.sound&&voice17===cue.sound){
   if(!cue.sound.started)return true
   const played=cue.sound.node?actx10.currentTime-cue.sound.at119:say.currentTime
   // Keep the final 1.02 seconds of flight on the playback clock.
   const duration=cue.sound.node?.buffer.duration||(Number.isFinite(say.duration)?say.duration:cast119[cue.key])
   d.t=Math.max(0,1.02+played-duration)
   return d.t<1.02
  }
  if(!d.hit&&cue.sound?.started)d.t=1.02-dt
  return !cue.sound&&g.clock<cue.until-1.02
 }
 if(voice17||(!g.sen119?.sound&&g.clock<g.sen119?.until))return true
 if(d.call119){
  if(senSay119(g,...d.call119))d.call119=null
 }else if(senSay119(g,...d.response119)){
  d.reply119=g.sen119;d.response119=null
 }
 return true
}

const src18=key=>chintu119[key]?'/assets/chintu119-'+key.slice(1)+'.mp3':'/assets/'+(key.startsWith('monty')||meera119[key]||cast119[key]?key:'v17-'+key)+'.mp3'
function clip18(key){
 if(!lineGain18)return Promise.resolve(null)
 if(!clips18.has(key)){
  const job=fetch(src18(key),{signal:AbortSignal.timeout?.(6000)}).then(r=>{
   if(!r.ok)throw Error('Dialogue '+r.status)
   return r.arrayBuffer()
  }).then(b=>actx10.decodeAudioData(b)).catch(()=>{clips18.delete(key);return null})
  clips18.set(key,job)
  if(clips18.size>18+warm119.size)for(const k of clips18.keys())if(!warm119.has(k)){clips18.delete(k);break}
 }
 return clips18.get(key)
}
function stop17(){
 const line=voice17;voice17=null
 if(line?.node){line.node.onended=null;line.node.stop();line.node.disconnect()}
 if(line?.fallback){say.onended=say.onerror=null;say.pause()}
 if(line)levels18()
}
function speak17(key,replace=false){
 if(!key||manual||silent||document.hidden||voice17&&!replace)return
 stop17()
 const line=voice17={key,src:src18(key)}
 levels18()
 const done=()=>{if(voice17===line){stop17();line.after?.()}}
 const started=()=>{
  if(voice17!==line)return
  line.started=performance.now();line.at119=actx10?.currentTime
  if(line.chat&&line.chat.g.chat17===line.chat.bubble){
   const g=line.chat.g
   g.chatEnd=g.clock+Math.max(2.15,(line.node?.buffer.duration||cast119[key]||0)+.1)
  }
  window.dispatchEvent(new CustomEvent('lbw:voice',{detail:key}))
 }
 const fallback=()=>{
  if(voice17!==line)return
  line.fallback=true;say.src=line.src;say.onended=say.onerror=done
  const run=()=>{
   line.retry=null
   say.play().then(started).catch(e=>{
    if(voice17!==line)return
    if(e.name==='NotAllowedError')line.retry=run
    else done()
   })
  }
  run()
 }
 clip18(key).then(buffer=>{
  if(voice17!==line)return
  if(!buffer)return fallback()
  if(actx10.state!=='running'){
   actx10.resume().catch(()=>{})
   if(actx10.state!=='running')return fallback()
  }
  const node=line.node=actx10.createBufferSource()
  node.buffer=buffer;node.connect(lineGain18);node.onended=done
  node.start();started()
 })
 return line
}
function resumeLine18(){
 if(mode==='story'&&intro17?.idx){
  const n=({1:8,2:9,3:10,7:11})[intro17.idx]
  if(n&&intro17.u<intro17.block)speak17('c'+n,true)
 }else if(game?.active&&!game.live&&!game.paused){
  const n=({pick:0,fold1:0,fold2:0,tuck:1,pull:2,aim:3})[game.phase]
  if(n!=null&&(game.item<2||n>0))speakCue(n)
 }
}
function mix17(){
 if(!actx10||manual||silent)return
 const ac=actx10
 if(ac.state==='suspended')ac.resume().catch(()=>{})
 if(bus17)return
 bus17=ac.createGain();bus17.gain.value=0;bus17.connect(ac.destination)
 beat17=ac.createGain();beat17.connect(bus17)
 noise17=ac.createBuffer(1,ac.sampleRate*2,ac.sampleRate)
 let data=noise17.getChannelData(0)
 for(let i=0;i<data.length;i++)data[i]=Math.random()*2-1
 const n=ac.createBufferSource(),filter=ac.createBiquadFilter()
 n.buffer=noise17;n.loop=true;filter.frequency.value=245
 fan17=ac.createGain();fan17.gain.value=.052;n.connect(filter).connect(fan17).connect(bus17);n.start()
}
function sound17(freq,len,amp,delay=0,noisy=false,heart=false){
 if(!bus17||silent||manual)return
 const a=actx10,t=a.currentTime+delay,v=a.createGain(),s=noisy?a.createBufferSource():a.createOscillator()
 if(noisy){
  s.buffer=noise17;let filter=a.createBiquadFilter()
  filter.type='bandpass';filter.frequency.value=freq;filter.Q.value=1.8
  s.connect(filter).connect(v)
 }else{
  s.frequency.setValueAtTime(freq,t);s.frequency.exponentialRampToValueAtTime(freq*.58,t+len);s.connect(v)
 }
 v.gain.setValueAtTime(.0001,t);v.gain.linearRampToValueAtTime(amp,t+(len>.3?.09:.009));v.gain.exponentialRampToValueAtTime(.0001,t+len)
 v.connect(heart?beat17:bus17);s.start(t);s.stop(t+len)
}
function hush17(){
 stop17()
 if(bus17)bus17.gain.value=beat17.gain.value=0
}
function room17(g){
 if(!bus17||manual)return
 const on=!silent&&!document.hidden&&!g.paused&&g.active
 bus17.gain.setTargetAtTime(on?(voice17?.22:1):0,actx10.currentTime,.04)
 let last=on&&g.live&&g.sheets===1&&!g.final&&!g.duster&&!voice17
 beat17.gain.value=+last
 if(!on)return
 fan17.gain.value=.047+.008*Math.sin(g.clock*4)
 if(last&&g.clock>=(g.beatAt??0)){
  g.beatAt=g.clock+.86
  sound17(89,.19,.102,0,false,true);sound17(74,.15,.065,.18,false,true)
 }
 if(!g.live||g.final||voice17||g.clock<(g.ambientAt??2))return
 g.ambientAt=g.clock+2.6+Math.random()*4
 let s=(g.texture??0)%3;g.texture=s+1
 if(!s&&!g.free&&g.teacher==='writing')for(let j=0;j<3;j++)sound17(2500+Math.random()*1400,.18,.018,j*.16,true)
 else if(s===1){sound17(190,.19,.026);sound17(460,.28,.042,.04,true)}
 else for(let j=0;j<4;j++)sound17(900+Math.random()*800,.48,.021,j*.19,true)
}
document.addEventListener('visibilitychange',()=>{
 if(document.hidden){if(bus17)bus17.gain.value=0;actx10?.suspend().catch(()=>{});if(voice17?.fallback)say.pause()}
 else if(!silent&&voice17?.fallback)play(say)
})
function studentReply119(g){
 const r=g.reply119
 if(!r)return
 if(g.duster||g.final||g.result||!g.live){g.reply119=null;return}
 if(voice17||g.hitLine119||g.clock<g.sen119?.until||g.clock<g.chatEnd)return
 g.reply119=null
 talk17(g,...r.args)
}
function talk17(g,key,line,x=378,y=182,priority=false){
 if(priority&&key?.includes('119-')&&g.live&&!g.final&&!g.duster&&
   (voice17||g.clock<g.sen119?.until||g.clock<g.chatEnd)){
  g.reply119={args:[key,line,x,y,true]}
  if(!silent)clip18(key)
  return
 }
 if(!g.live||g.final||g.duster||voice17||g.hitLine119||g.clock<g.sen119?.until||g.clock<(g.chatEnd??0)||!priority&&g.clock<(g.cool17??0))return
 g.chat17={line,x,y};g.chatEnd=g.clock+Math.max(2.15,(chintu119[key]||monty119[key]||meera119[key]||cast119[key]||0)+.1)
 g.cool17=g.clock+7
 const sound=speak17(key)
 if(sound)sound.chat={g,bubble:g.chat17}
 return sound
}
function mood17(g){return g.alert13||g.sus>=58?2:g.sus>=24||g.check?1:0}
function glance17(g,i){
 const a=g.glances?.[i]
 if(!a||calm15.matches)return 0
 const u=g.clock-a.at
 return a.side*(sm(u/.19)-sm((u-.37)/.31))*(a.near?1:.68)
}
function accent17(g,i,x,y){
 let a=glance17(g,i)
 if(!a)return
 c.translate(x,y);c.rotate(.094*a);c.transform(1,0,.065*a,1,0,0);c.translate(-x,-y)
}
// Find the closest clearance in a moving ellipsoid's local coordinates.
// Only test segments actually traversed, including the truncated last segment.
function near17(g){
 if(Number.isInteger(g.path.hit)||['friend','other','sir'].includes(g.path.hit))return
 let best=1.32,near
 const path=g.path.path
 for(const body of roomBodies(g.clock+.375,g.avatar,g)){
  if(!Number.isInteger(body.id)||!body.at)continue
  const rel=q=>{let at=body.at(q.t);return q.p.map((v,j)=>(v-at[j])/body.r[j])}
  let p=rel(path[0])
  for(let i=1;i<path.length;i++){
   let q=rel(path[i]),d=q.map((v,j)=>v-p[j])
   let f=cap(-p.reduce((sum,v,j)=>sum+v*d[j],0)/(d.reduce((sum,v)=>sum+v*v,0)||1))
   let point=p.map((v,j)=>v+d[j]*f),distance=Math.hypot(...point)
   if(distance>1&&distance<best){
    best=distance;near={id:body.id,side:point[0]>0?-1:1,at:g.clock+.375+path[i-1].t+f*(path[i].t-path[i-1].t)}
   }
   p=q
  }
 }
 if(near){g.glances={[near.id]:{...near,near:true}};log5(g,'near:'+near.id)}
}
function touch17(g,id){
 let valid=eligible6(g,id)&&!g.got[id]
 g.combo=valid?(g.combo||0)+1:0
 g.mult=1+Math.min(3,Math.max(0,g.combo-1))*.2
 if(!valid&&g.chain17>1)g.reset17=g.clock
 if(valid)g.extra17=(g.extra17||0)+g.mult-1
 g.chain17=g.combo
 if(!Number.isInteger(id)){
  if(!valid&&id!=='sir'){
   const desk=id==='desk'
   talk17(g,desk?'c23':'c17',desk?'थोड़ा ऊपर, भाई। बेंच को तो छोड़ दे!':'अरे पायलट, पर्ची को कहाँ घुमा लाया?')
  }
  return
 }
 const n=g.seats?.[id]??id
 g.glances={}
 const [x,y]=pupilPos(id,g.clock)
 let peers=[0,1,2,3].filter(i=>i!==id).map(i=>[i,pupilPos(i,g.clock)[0]-x]).sort((a,b)=>Math.abs(a[1])-Math.abs(b[1]))
 for(let [i,dx] of peers.slice(0,g.events11%3===0?2:1)){
  if(Math.abs(dx)<500)g.glances[i]={side:-Math.sign(dx),at:g.clock+.17+.0008*Math.abs(dx)}
 }
 const lines=['अरे! मेरे बाल, यार!','अरे! मेरी चोटी बच गई!','अरे! मेरा चश्मा!','अच्छा! अब मेरी बारी!','किसने मारा रे?','मेरी कॉपी!','ओहो, कप्तान!','बच के रहना!','हद है यार!','सीधा सिर पे!','पढ़ने भी दो!','फिर तू?','गज़ब निशाना!','अरे धीरे!','अब देखना!','उफ़, मेरी पेन!','धप्पा!','बहुत तेज़ हो!','बैठ जा भाई!','अरे उस्ताद!','क्या टाइमिंग है!','ये क्या था?','एक और नहीं!','तू रुक ज़रा!','कागज़ संभाल!','लंच में मिल!','ओए चैंपियन!','पर्ची मिली!','चल, बराबर!']
 const key=['monty119-3','meera119-2','kabir119-2','veer119-2'][n]
 if(n===2&&g.combo>=2){
  talk17(g,'kabir119-3','अरे कप्तान, फिर से!',cap(x,147,1113),y-114,true)
 }else if(n===3&&g.combo>=2){
  talk17(g,'veer119-3','वाह, पर्ची किंग!',cap(x,147,1113),y-114,true)
 }else if(g.combo>=2&&g.clock>=(g.cool17??0)&&(!key||g.combo%2===0)){
  if(g.path.precision>.48||g.combo>2)talk17(g,'c31','क्या निशाना, उस्ताद!')
  else talk17(g,'c22','वाह कप्तान! क्या जोड़ी है!')
 }else talk17(g,key,lines[n],cap(x,147,1113),y-114,true)
}
function detail17(g){
 if(!g.live||g.final||g.duster)return
 if(g.combo>1)label(g.combo+' '+t('लगातार','in a row')+'  ×'+g.mult.toFixed(1),541,57,16,mint)
 else if(g.clock-g.reset17<1.25)tag(t('क्रम टूटा','Reset'),550,103,17,cream)
 if(voice17?.chat?.g===g&&g.chat17?.line&&(g.hidden||g.watch||g.phase==='aim'||g.warning>g.clock)){
  tag(g.chat17.line,640,561,21,navy,cream)
 }else if(g.chat17?.line&&g.chatEnd>g.clock&&!g.hidden&&!g.watch&&g.phase!=='aim'&&g.warning<=g.clock){
  let {line,x,y}=g.chat17;tag(line,x,y,19,navy,cream)
 }
}
function secret17(g,e){
 if(!g.live||g.paused||g.hidden||g.counter||g.duster||g.final||!['fold1','fold2','load','pull','tuck'].includes(g.phase))return
 const [x,y]=xy5(e)
 let fan=paths.some(([a,b],j)=>[1,2,4,5].includes(j)&&Math.hypot(x-(a[0]+b[0])/3.6,y-(a[1]+b[1])/3.6)<55)
 let board=!g.period&&x>532&&x<704&&y>185&&y<285
 if(!fan&&!board)return
 if(g.clock>=(g.eggEnd??0)){
  g.eggEnd=g.clock+2;g.egg={x,y:Math.max(137,y),fan}
  sound17(fan?725:500,.16,.045);sound17(fan?1110:730,.26,.036,.12)
  log5(g,fan?'fan':'board')
 }
}
function egg17(g){
 if(g.clock>=g.eggEnd||!g.egg||g.final||g.phase==='aim')return
 let {x,y,fan}=g.egg,u=2+g.clock-g.eggEnd
 tag(fan?'हवा हवाई!':'2 + 2 = समोसा',cap(x,125,1155),y,21,navy,gold)
 if(fan&&!calm15.matches)paper(x+78*Math.sin(u*5),y+48,1.7,u*6)
}
const strips17=new Map()
function warmPoses16(prefix,mid=false){
 const k=prefix+(mid?'m':'')
 if(!strips17.has(k))strips17.set(k,(async()=>{
  const response=await fetch('/assets/'+(mid?'tween17-':'pull17-')+prefix+'.bin',{priority:'low'})
  if(!response.ok)throw Error('pull')
  let b=await response.arrayBuffer(),view=new DataView(b),off=0,frames={}
  await Promise.all(Array.from({length:mid?19:20},async(_,i)=>{
   const x=view.getUint16(off,true),y=view.getUint16(off+2,true),size=view.getUint32(off+4,true)
   off+=8
   const blob=new Blob([b.slice(off,off+=size)],{type:'image/webp'})
   const img=new Image();img.src=URL.createObjectURL(blob)
   try{await img.decode()}finally{URL.revokeObjectURL(img.src)}
   frames[135+Number(mid)+2*i]={x,y,img}
  }))
  return frames
 })().catch(()=>{strips17.delete(k);return null}))
 return strips17.get(k)
}
// Fingertip tracks projected from the Blender hand meshes (135–173).
// Register both passes at the fractional simulation time between rendered poses.
const tips18=[[644.75, 461.58, 737.25, 468.04], [645.01, 462.08, 736.93, 469.91], [645.24, 462.56, 736.61, 471.92], [645.45, 462.99, 736.37, 473.62], [645.65, 463.37, 736.24, 474.53], [645.81, 463.69, 736.66, 475.06], [645.93, 463.93, 738.1, 475.97], [646.0, 464.08, 740.45, 477.12], [646.02, 464.14, 743.59, 478.7], [645.14, 464.17, 747.38, 480.72], [642.63, 464.24, 751.94, 483.19], [638.69, 464.37, 756.99, 486.01], [633.53, 464.53, 762.7, 489.21], [627.35, 464.72, 768.97, 492.76], [620.35, 464.94, 775.63, 496.61], [612.74, 465.17, 782.21, 501.01], [604.72, 465.42, 788.81, 505.79], [596.5, 465.68, 795.57, 510.83], [588.28, 465.93, 802.44, 516.04], [580.27, 466.18, 809.36, 521.36], [572.67, 466.41, 816.7, 526.29], [565.67, 466.63, 823.51, 531.02], [559.49, 466.82, 829.78, 535.32], [554.33, 466.98, 835.14, 539.02], [550.39, 467.1, 839.13, 541.93], [547.87, 467.18, 841.5, 543.89], [546.99, 467.21, 842.38, 544.59], [546.99, 467.21, 842.38, 544.59], [546.99, 467.21, 842.38, 544.59], [546.99, 467.21, 841.97, 544.86], [546.99, 467.21, 840.82, 545.57], [546.99, 467.21, 841.21, 544.52], [552.72, 464.95, 845.1, 540.0], [568.1, 458.86, 851.76, 532.69], [590.31, 450.06, 860.37, 523.18], [616.68, 439.6, 870.28, 512.28], [644.41, 428.61, 880.68, 500.78], [670.76, 418.18, 890.66, 489.71], [693.0, 409.41, 899.24, 480.2]]
// Interpolate the fingertip anchors with monotone cubics. The fingers hold
// still at a reversal and arrive at the aiming pose with zero velocity.
function poseShift18(f,n){
 const t=cap(f-135,0,38),i=Math.floor(t),u=t-i
 const a=tips18[i],b=tips18[Math.min(38,i+1)]
 const slope=(i,j)=>{
  if(i<=0||i>=38)return 0
  const l=tips18[i][j]-tips18[i-1][j],r=tips18[i+1][j]-tips18[i][j]
  return l*r>0?2*l*r/(l+r):0
 }
 return a.map((v,j)=>v+(b[j]-v)*u*u*(3-2*u)
  +u*(1-u)*((1-u)*slope(i,j)-u*slope(i+1,j))-tips18[n-135][j])
}
// Composite each original Blender layer independently in premultiplied
// alpha. Align the grip before blending so it never splits into two tips.
const pullLayer119=document.createElement('canvas')
function drawPull17(reel,f){
 const step=reel.hd[0][136]?1:2
 const lo=135+step*Math.floor((f-135)/step),hi=Math.min(173,lo+step)
 const w=(f-lo)/step,shifts=[poseShift18(f,lo),poseShift18(f,hi)]
 for(let i=0;i<2;i++){
  const pair=[lo,hi].map((n,k)=>{
   const {img,x,y}=reel.hd[i][n],d=shifts[k]
   return [img,x+(i?540:0)+1.5*d[2*i],y+(i?210:202)+1.5*d[2*i+1]]
  })
  if(w<.015||w>.985){
   const [img,x,y]=pair[+(w>.5)]
   c.drawImage(img,x/1.5,y/1.5,img.width/1.5,img.height/1.5)
   continue
  }
  const x=Math.floor(Math.min(pair[0][1],pair[1][1])),y=Math.floor(Math.min(pair[0][2],pair[1][2]))
  const width=Math.ceil(Math.max(...pair.map(([a,b])=>a.width+b))-x)+1
  const height=Math.ceil(Math.max(...pair.map(([a,b,d])=>a.height+d))-y)+1
  // Composite at the output pixel density on slower devices. Keep both
  // source poses aligned and blend with the same fractional animation time.
  const scale=typeof adaptive119!=='undefined'&&adaptive119.tier?cv.width/1920:1
  const bw=Math.ceil(width*scale),bh=Math.ceil(height*scale)
  const buf=pullLayer119
  if(buf.width<bw)buf.width=Math.ceil(bw/256)*256
  if(buf.height<bh)buf.height=Math.ceil(bh/256)*256
  const ctx=buf.getContext('2d')
  ctx.setTransform(bw/width,0,0,bh/height,0,0)
  ctx.clearRect(0,0,width,height);ctx.globalCompositeOperation='lighter'
  pair.forEach(([img,u,v],k)=>{ctx.globalAlpha=k?w:1-w;ctx.drawImage(img,u-x,v-y)})
  c.drawImage(buf,0,0,bw,bh,x/1.5,y/1.5,width/1.5,height/1.5)
 }
}
const keys17=[null,['c0','monty119-2'],['kabir119-0','veer119-0'],['c1','zoya119-0'],['c2','sen119-full-0']]
function comicRoll17(d,chapter,lines){
 const keys=keys17[chapter]||['c'+(24+chapter-5),['monty119-4','kabir119-1','veer119-1','zoya119-1','sen119-full-1','monty119-5'][chapter-5]]
 let timer,audio,currentLine=-1
 const later=(fn,ms)=>{timer=setTimeout(()=>{if(d.open)fn()},ms)}
 const panels=[...d.querySelectorAll('article')]
 const close=()=>{clearTimeout(timer);if(audio&&voice17===audio)stop17();d.remove()}
 d.onclose=close
 d.querySelector('button').onclick=()=>{d.close();close()}
 const toggle=document.createElement('button')
 toggle.className='volume17'
 const update=()=>toggle.textContent=silent?t('आवाज़ बंद','Muted'):t('आवाज़ चालू','Sound on')
 toggle.onclick=()=>{
  unmute();update()
  if(!silent&&currentLine>=0)audio=speak17(keys[currentLine],true)
 }
 update();d.append(toggle)
 d.onkeydown=e=>{if(e.code==='KeyM'&&!e.repeat)toggle.click();e.stopPropagation()}
 for(const key of keys)clip18(key)
 function reveal(i){
  const panel=panels[i]
  if(!d.open)return
  if(document.hidden)return later(()=>reveal(i),150)
  panel.classList.add('shown17')
  d.querySelector('footer').style.setProperty('--pct',(i+1)*100/3+'%')
  // The animation may start late when decoding and layout compete for a frame.
  // A wall-clock timeout alone can fire before Chromium paints the article.
  const show=()=>{
   if(!d.open)return
   if(document.hidden||Number(getComputedStyle(panel).opacity)<.999)return later(show,40)
   if(i===1)return later(()=>reveal(2),390)
   panel.classList.add('said17')
   later(beginLine,150)
  }
  requestAnimationFrame(()=>requestAnimationFrame(show))
  function beginLine(){
   if(document.hidden)return later(beginLine,150)
   currentLine=i/2;audio=speak17(keys[currentLine],true)
   let start=performance.now()
   function next(){
    if(document.hidden){start=performance.now();return later(next,120)}
    let age=performance.now()-start
    if(age<(manual?1600:2150)||audio&&audio===voice17&&age<8500)return later(next,70)
    if(audio&&audio===voice17)stop17()
    currentLine=-1
    if(i===2)d.close();else reveal(1)
   }
   later(next,500)
  }
 }
 Promise.all([...d.querySelectorAll('img')].map(async(img,i)=>{
  try{await img.decode()}catch{
   const name=lines[i/2]?.[0]
   if(name&&pool[name]){img.src=pool[name].src;await img.decode().catch(()=>{});img.parentElement.className='backup15'}
   else img.parentElement.outerHTML='<b class="beat15">!</b>'
  }
 })).then(()=>requestAnimationFrame(()=>{
  if(!d.open)return
  d.classList.add('rolling');leaf.currentTime=0;play(leaf);reveal(0)
 }))
}
function story17(now){
 if(!bookReady17||document.hidden)return
 let a=intro17
 let dt=Math.min(.1,(now-a.last)/1000);a.last=now
 if(!voice17||a.u<a.block||now-a.vo>7000)a.u+=dt
 book(a.u)
 const time=(a.u-1.15)*20.45/22.28
 let i=a.idx
 if(i<art.length&&time>=art[i][11]+.08){
  if([0,1,2,6].includes(i)){
   speak17('c'+({0:8,1:9,2:10,6:11})[i],true)
   a.block=1.15+(art[i+1]?.[10]??19)*22.28/20.45-.06;a.vo=now
  }else if(i===3||i===4)sound17(1700,.22,.12,0,true)
  a.idx++
 }
 if(a.u>=23.43)beginFP()
}
const prize17=new Image()
function celebrate17(g){
 if(g.result!=='win')return
 const card=el('card')
 card.classList.add('won17')
 card.insertAdjacentHTML('beforeend','<span class="stamp17">'+t('पास','PASS')+'</span>')
 const award=card.querySelector('.award9')
 if(award)award.innerHTML=award.innerHTML.replace('★','<span>★</span>')
 const revealMeera=()=>{
  if(g.school||g.level!==4||g.meeraReveal)return
  g.meeraReveal=true
  requestAnimationFrame(()=>{
   if(game===g&&mode==='fp'&&!report.hidden&&card.querySelector('.ending7')&&!el('five17'))speak17('meera119-3')
  })
 }
 if(!prize17.naturalWidth)return revealMeera()
 const b=document.createElement('button')
 b.id='five17';b.innerHTML='<img alt="" src="'+prize17.src+'"><span>'+t('आगे','Skip')+' ›</span>'
 b.onclick=()=>{b.remove();revealMeera();for(let a of card.getAnimations({subtree:true}))if(a.effect.getTiming().iterations===1)a.finish()}
 document.body.append(b)
 if(bus17&&!silent){bus17.gain.value=.85;sound17(1700,.22,.24,.18,true);sound17(280,.15,.11,.18)}
 setTimeout(()=>{b.remove();revealMeera();if(game===g&&bus17)bus17.gain.value=0},calm15.matches?650:1300)
}
