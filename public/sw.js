const version='lbw-11.9-571e1b3e30-logo2-privacy1';
self.addEventListener('install',e=>e.waitUntil((async()=>{
 const cache=await caches.open(version)
 await cache.addAll(['/','/privacy.html','/Last-Bench-Wars.svg','/phase17.js?v=119-e1f5b927e0','/icon192.png','/icon512.png','/app.webmanifest',
  '/assets/media4-a9bdddb17.webp','/assets/media3-295fbf479.webp',
  '/assets/boot-5d93151c3e.bin','/assets/actors0-1904536ae.bin','/assets/actors1-3c74c87af.bin',
  '/assets/media1-875cf0cec.ttf','/assets/media2-be39042bf.ttf'])
 await self.skipWaiting()
})()))
self.addEventListener('activate',e=>e.waitUntil((async()=>{
 await Promise.all((await caches.keys()).filter(k=>k.startsWith('lbw-')&&k!==version).map(k=>caches.delete(k)))
 await self.clients.claim()
})()))
self.addEventListener('fetch',e=>{
 const r=e.request,u=new URL(r.url)
 if(u.origin!==location.origin||r.method!=='GET'||r.headers.has('range'))return
 const policy=u.pathname==='/privacy.html'
 const nav=r.mode==='navigate'&&['/','/index.html'].includes(u.pathname)
 if(nav)e.waitUntil(caches.delete('lbw-11.9-chintu-monty-meera1'))
 if(!policy&&!nav&&!/^\/(assets\/|phase17.js|icon\d+.png|Last-Bench-Wars[.]svg|app.webmanifest)/.test(u.pathname))return
 e.respondWith((async()=>{
  const cache=await caches.open(version),key=nav?'/':policy?'/privacy.html':r
  const saved=await cache.match(key)
  if(!nav&&!policy&&saved)return saved
  try{
   const response=await fetch(r)
   if(response.status===200)await cache.put(key,response.clone()).catch(()=>{})
   return response
  }catch(error){if(saved)return saved;throw error}
 })())
})
