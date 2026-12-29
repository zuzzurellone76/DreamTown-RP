from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'),args=['--no-sandbox'])
    p=b.new_page(viewport={'width':390,'height':844},has_touch=True)
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.goto((Path(__file__).resolve().parents[1]/'index.html').as_uri())
    ev=p.evaluate
    for start in [816,954]:
        ev(f"stop();leaveCar();traffic.length=0;x={start};y=1100")
        p.get_by_role('button',name='🚗 Auto').tap()
        p.get_by_text('🚙',exact=True).tap()
        p.get_by_text('Solo io',exact=True).tap()
        p.wait_for_function("car==='🚙'",timeout=15000)
        assert abs(ev('x')-(858 if start==816 else 912))<1
        assert ev('!trip&&rider===-1')
    assert not errors,errors
    print('PASS salita da entrambi i marciapiedi via touch')
    b.close()
