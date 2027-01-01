"""Ingresso automatico, visita in cucina e invito separato."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'),args=['--no-sandbox'])
    p=browser.new_page(viewport={'width':320,'height':568},has_touch=True)
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.goto((Path(__file__).resolve().parents[1]/'index.html').as_uri())
    ev=p.evaluate
    def tap(name,exact=True):
        p.get_by_role('button',name=name,exact=exact).first.tap()
    def wait(expr):
        p.wait_for_function(expr)
    ev("""profile.name='Blu';following=0;closeBox();enterBuilding(0)
    Object.assign(guestAt(7),{room:0,follow:true,animal:null,arrived:false})
    Object.assign(guestAt(8),{room:0,follow:false})
    x=450;y=110""")
    tap('🍳 Entra in cucina')
    wait('kitchenFriends.size===2')
    assert ev('kitchenFriends.has(0)&&kitchenFriends.has(7)&&!diners.length')
    ev("x=242;y=347")
    wait("""[0,7].every(i=>{const p=kitchenFriends.get(i)
        return Math.hypot(p.x-x,p.y-y)<90&&!roomBlock(0,p.x,p.y)})""")
    assert ev('canTalk(0)&&!canTalk(8)')
    ev("x=430;y=317")
    wait("canTalk(0)&&Math.hypot(kitchenFriends.get(0).x-x,kitchenFriends.get(0).y-y)<60")
    assert ev("""()=>{const p=kitchenFriends.get(0);inviteDiner(0)
        return diners[0].u===p.x&&diners[0].z===p.y}""")
    wait('!diners[0].route.length')
    ev('tableMenu()')
    tap('Saluta gli ospiti')
    ev('closeBox();x=270;y=500')
    tap('🚪 Salotto')
    assert ev('!kitchen&&!kitchenFriends.size&&following===0&&guestAt(7).follow')
    assert not errors,errors[:1]
    print('PASS cucina, Sofia, visitatore, attesa, tavolo, salotto')
    browser.close()
