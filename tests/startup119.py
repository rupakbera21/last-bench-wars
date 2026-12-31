"""Regression for early voice17/clip18 access when the dialogue script arrives late."""
import re
from urllib.parse import urlsplit

exec(open("webqa.py").read())
# Carry over only the session cookies. Bypass the service worker in this test so
# a cached script cannot hide the race. release119.py covers a real offline replay.
origin = urlsplit(p.url)._replace(path="/", query="", fragment="").geturl()
context = br.new_context(viewport=p.viewport_size, has_touch=touch,
                         is_mobile=touch, service_workers="block")
context.add_cookies(p.context.cookies(origin))
p.close()
p = context.new_page()
p.on("pageerror", issue)
p.on("response", record)
ev = p.evaluate
script = re.compile(r"/phase17\.js(?:\?|$)")
pending = []
p.route(script, lambda route: pending.append(route))

def hold_dialogue(seconds):
    p.goto(origin, wait_until="commit", timeout=60000)
    p.wait_for_function("typeof fullReady !== 'undefined' && webBusy", timeout=30000)
    # Parsing can reach fullReady before Playwright dispatches the route.
    deadline = time.monotonic() + 15
    while not pending and time.monotonic() < deadline:
        p.wait_for_timeout(25)
    assert len(pending) == 1, len(pending)
    # Let the other assets finish, then simulate a gesture and visibility change.
    p.wait_for_function("!!el('classroom').querySelector('img').naturalWidth && !!document.querySelector('.logo').naturalWidth")
    p.keyboard.press("m")
    ev("document.dispatchEvent(new Event('visibilitychange'))")
    p.wait_for_timeout(seconds * 1000)
    assert ev("webBusy && !painted && !el('loadingWeb').hidden && typeof clip18==='undefined'")
    assert not errors, errors
    return pending.pop()

for delay in (1.25, 3):
    hold_dialogue(delay).continue_()
    p.wait_for_load_state("domcontentloaded")
    wait("painted && typeof clip18==='function' && typeof voice17!=='undefined'")
    if delay == 1.25:
        ev("guest.training=true;guest.avatar=5;guest.wins=3;guest.stars9=10;save5();true")
    check("guest.training && guest.avatar===5 && guest.wins===3 && guest.stars9===10")
    tap(".stack button:nth-child(2)")
    wait("musicOK && actx10.state==='running' && voice17?.key==='c12' && !!voice17.node")
    log("Delayed script, saved state and practice voice passed", delay)

# A failed script must show the existing retry action, not a broken menu.
hold_dialogue(0.3).abort()
p.locator("#retryWeb").wait_for(state="visible")
assert ev("!painted && !el('loadingWeb').hidden")
p.unroute(script)
tap("#retryWeb")
wait("painted && guest.wins===3 && guest.avatar===5")
tap(".stack button:nth-child(2)")
wait("musicOK && voice17?.key==='c12' && !!voice17.node")
assert not errors and not failed, (errors, failed)
log("PASS failed script, retry and restored sound")
br.close()
