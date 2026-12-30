const version='lbw-11.3';
self.addEventListener('install',e=>e.waitUntil((async()=>{
 const cache=await caches.open(version)
 await cache.addAll(['/','/icon192.png','/icon512.png','/app.webmanifest'])
 await self.skipWaiting()
})()))
self.addEventListener('activate',e=>e.waitUntil((async()=>{
 await Promise.all((await caches.keys()).filter(k=>k.startsWith('lbw-')&&k!==version).map(k=>caches.delete(k)))
 await self.clients.claim()
})()))
self.addEventListener('fetch',e=>{
 const r=e.request,u=new URL(r.url)
 if(u.origin!==location.origin||r.method!=='GET'||r.headers.has('range'))return
 const nav=r.mode==='navigate'&&['/','/index.html'].includes(u.pathname)
 if(!nav&&!/^\/(assets\/|icon\d+.png|app.webmanifest)/.test(u.pathname))return
 e.respondWith((async()=>{
  const cache=await caches.open(version),key=nav?'/':r
  const saved=await cache.match(key)
  if(!nav&&saved)return saved
  try{
   const response=await fetch(r)
   if(response.status===200)await cache.put(key,response.clone()).catch(()=>{})
   return response
  }catch(error){if(saved)return saved;throw error}
 })())
})
