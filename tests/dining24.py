"""Pasto con Sofia e riordino tramite controlli touch."""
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
    ev("profile.name='Blu';following=0;enterBuilding(0);closeBox();kitchenDoor(true);bagItems.push('🍲','🥗');visitStation(11)")
    tap("Invita Sofia")
    ev("tableMenu()")
    wait("!diners[0].route.length")
    tap("🍴 Apparecchia")
    tap("Apparecchia per 2")
    tap("Servi Vellutata")
    tap("Servi Insalata croccante")
    tap("Mangiamo insieme")
    wait("lesson?.mode==='dine'&&performance.now()-lesson.start>1500")
    tap('Sparecchia')
    tap('🧽 Lava le stoviglie')
    tap('Asciuga con il canovaccio')
    tap('Riponi in credenza')
    wait("countState('stored')===4&&box.open")
    assert ev('!bagItems.length&&following===0')
    assert not errors,errors[:1]
    print('PASS touch con Sofia')
    browser.close()
