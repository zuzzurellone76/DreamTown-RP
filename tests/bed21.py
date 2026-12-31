"""Villa moderna, riposo e letto su schermo touch."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'),args=['--no-sandbox'])
    p=b.new_page(viewport={'width':320,'height':568},has_touch=True)
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.goto((Path(__file__).resolve().parents[1]/'index.html').as_uri())
    ev=p.evaluate
    def tap(name):
        p.get_by_role('button',name=name,exact=True).tap()
    ev("profile.name='Blu';enterBuilding(0);bedroomDoor(true);x=350;y=230;closeBox()")
    assert ev("!profile.unmade&&energyLevel()===80&&verifyGame(snapshot()).r===0")
    q=ev('c.getBoundingClientRect().toJSON()')
    s=320/460
    p.touchscreen.tap(q['x']+.46*q['width']+100*s,q['y']+.46*q['height']-90*s)
    p.wait_for_function('box.open&&Math.hypot(x-450,y-205)<1')
    assert ev('profile.energy<80')
    tap('Dormi')
    p.wait_for_function("profile.unmade&&profile.energy>82")
    tap('Ferma')
    assert ev('!lesson&&profile.energy<100')
    ev('use(2)')
    tap('Dormi')
    p.wait_for_function("!lesson&&!trip&&profile.energy===100")
    assert ev('profile.unmade&&saveGame()')
    p.reload()
    p.wait_for_function('bedroom&&profile.unmade&&profile.energy===100')
    ev('use(2)')
    tap('Rifai il letto')
    p.locator('#linen').wait_for(state='visible')
    assert ev('document.querySelector("#linen").clientHeight<180')
    tap('Tira su la coperta')
    assert ev("box.scrollWidth<=box.clientWidth+1&&document.querySelector('#hint').innerText.includes('Prima')")
    for action in ['Sistema il cuscino','Stendi il lenzuolo','Tira su la coperta']:
        tap(action)
    p.wait_for_function('!lesson&&profile.unmade===false')
    p.reload()
    p.wait_for_function('bedroom&&profile.unmade===false')
    assert ev("""()=>{
        for(const patch of [{energy:120},{unmade:'no'}]){
            try{verifyGame({...snapshot(),profile:{...profile,...patch}});return false}catch{}
        }
        return true
    }""")
    assert not errors,errors[:1]
    print('PASS tocco, energia, interruzione, sonno, salvataggi e riordino')
    b.close()
