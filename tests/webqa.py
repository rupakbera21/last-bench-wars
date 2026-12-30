import os,sys,time
from playwright.sync_api import sync_playwright
online='live' in sys.argv
url=os.getenv('TEST_URL','https://lastbenchwars.vercel.app/') if online else 'http://127.0.0.1:8152/'
touch='touch' in sys.argv
pw=sync_playwright().start()
br=pw.chromium.launch(proxy={'server':os.environ['HTTPS_PROXY']} if online else None,executable_path=os.getenv('CHROME_PATH'),args=(['--autoplay-policy='+os.environ['AUTOPLAY']] if 'AUTOPLAY' in os.environ else [])+['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--disable-accelerated-2d-canvas'])
p=br.new_page(ignore_https_errors=False,viewport=dict(width=844 if touch else 1280,height=390 if touch else 720),has_touch=touch,is_mobile=touch)
p.set_default_timeout(25000)
errors=[];failed=[]
def issue(e): print('ERROR',e,flush=True);errors.append(str(e))
p.on('pageerror',issue)
p.on("requestfailed",lambda r:print('requestfailed',r.url[:94],r.failure,flush=True))
def record(r):
 if not online and "/_vercel/insights/" in r.url:return
 if r.status>=400:failed.append(r.url);print('HTTP',r.status,r.url[:99],flush=True)
 if 'insights/' in r.url or r.request.method=='POST':print('Analytics',r.url,r.status,flush=True)
p.on('response',record)
ev=p.evaluate
start=time.time()
def log(*a):print(round(time.time()-start,1),*a,flush=True)
def wait(k):p.wait_for_function('typeof ready5!=="undefined"&&ready5&&!webBusy&&('+k+')',timeout=95000)
def tap(x):
 b=p.locator(x);b.tap() if touch else b.click()
def snap(s):p.screenshot(path=('live' if online else 'local')+('M' if touch else 'D')+s+'.jpg',quality=90)
def check(k):
 if not ev(k): raise Exception(k,ev('[mode,game?.phase,game?.result,game?.aim,game?.events?.slice(-5)]'))
r=p.goto(url,wait_until='domcontentloaded',timeout=60000)
assert r.status==200
if not globals().get('defer_ready',False):
 log(url.split('?')[0],r.status,p.title())
 wait('painted');log('Ready',ev("[mode,guest.avatar,document.documentElement.lang,Object.keys(pool).length]"))
