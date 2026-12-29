from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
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
    assert not errors,errors
    browser.close()
