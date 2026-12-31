"""Guardaroba e cassa boutique su telefono."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'),args=['--no-sandbox'])
    p=b.new_page(viewport={'width':320,'height':568},has_touch=True)
    p.set_default_timeout(30000)
    errors=[]
    p.on('pageerror',lambda e: (errors.append(str(e)),print(str(e))) if not errors else None)
    p.goto((Path(__file__).resolve().parents[1]/'index.html').as_uri())
    ev=p.evaluate
    def tap(name):
        p.get_by_role('button',name=name,exact=True).tap()
    def fits():
        assert ev('box.scrollWidth<=box.clientWidth+1')
    ev("profile.name='Blu';enterBuilding(5);coins=5;use(0)")
    tap('🛍️ Collezione')
    fits()
    assert ev("!profile.purchases&&!profile.favorites&&verifyGame(snapshot()).coins===5")
    p.locator('#rack button').nth(0).tap()
    p.wait_for_function("cart.length===1")
    ev('boutiqueRack()')
    p.locator('#rack button').nth(1).tap()
    p.wait_for_function("cart.length===2")
    ev('exitBuilding()')
    assert ev("r===5&&main.innerText.includes('commesso')&&!profile.purchases")
    tap('Alla cassa')
    p.wait_for_function("box.open&&!!document.querySelector('.items')")
    assert p.get_by_role('button',name='Paga 10 💵').is_disabled()
    p.locator('.items button').nth(1).tap()
    tap('Paga 5 💵')
    p.wait_for_function("!lesson&&coins===0")
    assert ev("owns('⭐')&&!owns('🍒')&&!cart.length&&!bagItems.length")
    ev("boutiqueRack()")
    assert p.locator('#rack button').first.is_disabled()
    ev("closeBox();exitBuilding();enterBuilding(0);bedroomDoor(true);use(6)")
    tap('👕 Apri armadio')
    p.wait_for_function('!!document.querySelector("#model")&&box.open')
    assert ev("!trip&&Math.hypot(x-90,y-506)<1")
    fits()
    original=ev('shirt')
    tap('Boutique')
    tap('⭐ Maglia Stellina')
    tap('Sotto')
    tap('Gonna')
    tap('⭐ Salva')
    tap('⭐ Salva')
    assert ev('profile.favorites.length===1&&profile.favorites[0].bottom===1')
    assert ev('shirt')==original
    fits()
    tap('Annulla')
    ev("cut=3;hair='#123456';saveGame()")
    p.reload()
    p.wait_for_function("bedroom&&profile.favorites.length===1")
    ev('approachCloset()')
    tap('⭐ Preferiti')
    tap('Completo 1')
    tap('Indossa')
    ev('v=1')
    p.wait_for_function('!lesson')
    assert ev('shirt')==original
    ev('v=0;approachCloset()')
    tap('⭐ Preferiti')
    tap('Completo 1')
    tap('Indossa')
    p.wait_for_function("!lesson&&shirt==='#41358b'")
    assert ev("profile.shape.bottom===1&&hair==='#123456'&&cut===3&&coins===0&&saveGame()")
    assert ev("""()=>{
        for(const patch of [{purchases:[]},{purchases:['⭐','⭐']},{favorites:[{hat:'invalid'}]}]){
            const d=snapshot()
            try{verifyGame({...d,profile:{...profile,...patch}});return false}catch{}
        }
        return true
    }""")
    ev('approachCloset()')
    tap('⭐ Preferiti')
    tap('Rimuovi')
    tap('Confermi?')
    assert ev("!profile.favorites.length&&owns('⭐')&&shirt==='#41358b'")
    assert not errors,errors
    print('PASS cassa, acquisto unico, salvataggi, preferiti, interruzione e rimozione')
    b.close()
