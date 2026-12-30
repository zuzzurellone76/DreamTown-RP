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
    def tap(name):
        p.get_by_role('button',name=name,exact=True).tap(timeout=10000)
    p.wait_for_function("guests.length===4")
    ev("x=guestAt(7).x;y=guestAt(7).y;chat(7)")
    p.locator('form input').fill('Ciao')
    tap('Invia')
    assert ev("!main.innerText.includes('undefined')&&main.innerText.includes(chatNames[7])")
    tap('Seguimi')
    assert ev('guestAt(7).follow')
    ev("chat(7)")
    tap("Aspetta qui")
    assert ev("!guestAt(7).follow")
    assert ev("""()=>{family=[{kind:1,id:petId(1,0),variant:0,name:'Luna'}];return keepPets(family,null)}""")
    ev("chat(7)")
    p.locator('form input').fill('Vuoi adottare? il mio telefono è 123456')
    tap('Invia')
    assert ev("main.innerText.includes('dati personali')&&!offers.has(7)")
    assert not errors,errors
    print('PASS chat visitatore, seguimi, attesa, protezione dati')
    b.close()
