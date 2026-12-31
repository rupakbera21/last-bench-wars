"""Verify the policy from Settings in both UI languages, including offline use."""
exec(open('webqa.py').read())
import hashlib
from pathlib import Path
from urllib.parse import urlsplit
p.wait_for_function("navigator.serviceWorker.controller !== null",timeout=45000)
wait("caches.keys().then(keys=>keys.some(k=>k.endsWith('privacy1')))")
digest=hashlib.sha256(Path('../public/privacy.html').read_bytes()).hexdigest()
def check_policy(page,lang):
 page.wait_for_selector('#'+lang+' h1',state='visible')
 logo=page.locator("article:visible img.brand")
 logo.evaluate("img => img.decode()")
 assert logo.get_attribute("alt")==("Last Bench Wars" if lang=="en" else "लास्ट बेंच वॉर्स")
 assert logo.evaluate("img=>img.naturalWidth>0 && img.width>=120")
 assert page.locator('article:visible').count()==1
 assert page.locator('article:visible a[href="mailto:workwithrupak@gmail.com"]').count()==1
 assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
 assert not page.locator('script').count()
 assert urlsplit(page.url).path=='/privacy.html'
for lang in ['en','hi']:
 tap('nav button:nth-child('+('1' if lang=='hi' else '2')+')')
 tap('.stack button:last-child')
 button=p.locator('#privacyLink')
 assert button.inner_text()==('Privacy Policy' if lang=='en' else 'गोपनीयता नीति')
 assert button.evaluate('b=>b.getBoundingClientRect().bottom<=innerHeight')
 snap('Settings'+lang)
 with p.context.expect_page(timeout=10000) as popup:tap('#privacyLink')
 page=popup.value
 check_policy(page,lang)
 page.set_viewport_size(dict(width=360,height=760))
 check_policy(page,lang)
 page.locator('article:visible header a').click()
 check_policy(page,'hi' if lang=='en' else 'en')
 page.close()
 tap('.sheet .x')
 log(lang,'Settings and language switch passed')
q=p
for offline in [False,True]:
 p.context.set_offline(offline)
 r=q.goto(url.split('?')[0].rstrip('/')+'/privacy.html',wait_until='load')
 assert r.status==200 and hashlib.sha256(r.body()).hexdigest()==digest
 check_policy(q,'en')
 log('offline' if offline else 'online','policy bytes passed')
p.context.set_offline(False)
assert not errors and not failed
br.close()
