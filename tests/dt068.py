from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'),args=['--no-sandbox'])
    p=browser.new_page(has_touch=True)
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.goto((Path(__file__).resolve().parents[1]/'index.html').as_uri())
    ev=p.evaluate
    ev('closeBox();stop();x=3000;y=3000')
    for width,height in [(390,844),(844,390),(1280,720)]:
        p.set_viewport_size(dict(width=width,height=height))
        ev('map()')
        q=p.locator('main canvas').bounding_box()
        point=[q['x']+q['width']*.85,q['y']+q['height']*.85]
        (p.touchscreen.tap if width<1000 else p.mouse.click)(*point)
        assert ev('!box.open && trip && trip.path.at(-1).every(n=>Math.abs(n-3940)<35)')
        p.keyboard.press('ArrowLeft')
        assert ev('!trip')
    ev('x=3000;y=3000')
    p.mouse.click(710,330)
    p.wait_for_function('x>3010')
    p.wait_for_function('!trip')
    assert ev('Math.abs(x-3101)<2')
    p.mouse.click(800,330)
    assert ev('!!trip')
    p.locator('#stick').tap()
    assert ev('!trip')
    print("fase 0")
    # Verify all 25 destination handlers before the next animation frame.
    p.set_viewport_size(dict(width=390,height=844))
    assert ev("""()=>{
        traffic.length=0;map()
        for(let i=0;i<25;i++){
            x=180;y=310;r=-1
            const buttons=[...main.querySelectorAll('button')]
            if(buttons.length!==25)throw Error(buttons.length)
            buttons[i].click()
            if(!trip||box.open||x!==180||y!==310)throw Error(buttons[i].innerText)
        }
        stop();map();return true
    }""")
    print("fase 1")
    p.get_by_role('button',name='🏫 Scuola').tap()
    assert ev('!!trip&&x<600')
    p.wait_for_function('!trip&&Math.abs(x-650)<1&&Math.abs(y-310)<1')
    print("fase 2")
    ev("enterBuilding(1);map()")
    p.get_by_role('button',name='🏖️ Spiaggia').tap()
    assert ev('r===1&&trip.destination[1]===2170')
    p.wait_for_function('r===-1&&trip?.path.at(-1)[1]===2170')
    p.keyboard.press('ArrowLeft')
    assert ev('!trip')
    print("fase 3")
    ev("x=2530;y=885;car='🚗';rider=1;map()")
    p.get_by_text('Bosco · J2',exact=False).tap()
    assert ev("car==='🚗'&&rider===1&&trip&&x<4000")
    p.wait_for_function('!trip&&Math.abs(x-4520)<1',timeout=60000)
    assert ev("rider===1&&car==='🚗'")
    print('PASS 25 destinazioni, scuola, uscita verso spiaggia, auto con passeggero')
    assert not errors,errors
    browser.close()
