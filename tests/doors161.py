"""Accesso laterale e navigazione su due stanze."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'),args=['--no-sandbox'])
    p=b.new_page(viewport={'width':390,'height':844},has_touch=True)
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.goto((Path(__file__).resolve().parents[1]/'index.html').as_uri())
    ev=p.evaluate
    ev("enterBuilding(0);x=480;y=230")
    p.wait_for_function("near?.[0]==='🚪 Entra in cameretta'")
    p.screenshot(path='/tmp/lounge.png')
    for key,condition in [('ArrowRight','bedroom'),('ArrowLeft','!bedroom')]:
        p.keyboard.down(key)
        p.wait_for_function(condition)
        p.keyboard.up(key)
        assert ev('r===0&&!roomBlock(0,x,y)')
    ev('x=510;y=188')
    p.keyboard.down('ArrowRight')
    p.wait_for_timeout(250)
    p.keyboard.up('ArrowRight')
    assert ev('!bedroom')
    ev('x=485;y=230')
    p.get_by_role('button',name='🚪 Entra in cameretta').tap()
    assert ev('bedroom')
    ev('navigateTo(...pos(1))')
    assert ev('trip.path.at(-1).join()==="30,230"')
    p.wait_for_function('!bedroom&&r===0&&trip?.destination')
    p.wait_for_function('r===-1',timeout=60000)
    for room in [3,7]:
        ev(f"enterBuilding({room});x=270;y=500")
        p.get_by_role('button',name='🚪 Esci').tap()
        assert ev("r===-1")
    assert not errors,errors
    print('PASS porta, muro, ritorno, percorso verso strada e uscite case')
    b.close()
