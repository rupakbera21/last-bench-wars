"""Fresh guest, real clock, no injected gameplay state or simulation shortcuts."""
exec(open("webqa.py").read())
if touch:
    tap("nav button:first-child")
tap(".stack button:first-child")
tap(".pupil7:nth-child(1)")
tap("#lock7")
wait("mode==='story'")
tap("#skip")
wait("game?.phase==='fold1'")
box = p.locator("#playfield").bounding_box()
def point(x,y):
    return (box['x']+x*box['width']/1280, box['y']+y*box['height']/720)
cdp = p.context.new_cdp_session(p)
for phase in ("fold2","tuck"):
    x,y = point(640,380)
    u,v = point(640,500)
    if touch:
        for kind,points in [('touchStart',[dict(x=x,y=y)]),('touchMove',[dict(x=u,y=v)]),('touchEnd',[])]:
            cdp.send("Input.dispatchTouchEvent", dict(type=kind,touchPoints=points))
    else:
        p.mouse.move(x,y)
        p.mouse.move(u,v,steps=5)
    wait(f"game.phase==='{phase}'")
for phase in ("pull","aim"):
    tap("#doit")
    wait(f"game.phase==='{phase}'")
if touch:
    p.touchscreen.tap(*point(641,254))
else:
    p.mouse.move(*point(641,254))
wait("game.done")
check("game.result==='pass' && guest.training")
tap("#card button.press:first-child")
tap("dialog[open] button:first-of-type")
tap("#card button.press:first-child")
wait("game?.level===1 && game.phase==='fold1'")
tap("#duck")
wait("game.hidden")
tap("#duck")
wait("!game.hidden")
log("First run passed", "touch" if touch else "mouse")
br.close()
assert not errors and not failed, (errors,failed)
