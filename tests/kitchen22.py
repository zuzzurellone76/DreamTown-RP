"""Cucina e spesa in Villa moderna su telefono."""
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
    ev("profile.name='Blu';enterBuilding(0);x=450;y=122;closeBox()")
    tap('🍳 Entra in cucina')
    wait('inKitchen()')
    q=ev('c.getBoundingClientRect().toJSON()')
    p.touchscreen.tap(q['x']+.46*q['width']-28*320/460,q['y']+.46*q['height']-182*320/460)
    wait("box.open&&main.innerText.includes('Frullato')")
    assert ev('!trip&&Math.hypot(x-242,y-347)<1&&box.scrollWidth<=box.clientWidth+1')
    tap('Vellutata',False)
    assert ev("main.innerText.includes('Pomodoro')")
    tap('📖 Al ricettario')
    tap('Frullato',False)
    tap('🥕')
    assert ev("main.innerText.includes('altra ricetta')")
    tap('🍏')
    wait("trip?.carry==='🍏'")
    assert ev('Math.hypot(x-85,y-197)<35')
    wait("lesson?.mode==='addFood'")
    assert ev('Math.hypot(x-242,y-347)<1')
    tap('🥛')
    tap('Frulla a destra')
    assert ev("main.innerText.includes('Prova ancora')")
    for s in ['a sinistra','a destra','al centro']:
        tap('Frulla '+s)
    tap('Ferma')
    assert ev("!lesson&&fridge.length===3&&!bagItems.length&&!profile.recipes")
    ev("use(4)")

    tap('Frullato',False)
    for s in ['🥛','🍏','Frulla a sinistra','Frulla a destra','Frulla al centro']:
        tap(s)
    tap('Conserva in frigo')
    wait("box.open&&main.innerText.includes('Prendi 🧋')")
    assert ev("fridge.join('')==='🥕🧋'&&!bagItems.length&&profile.recipes.length===1")
    p.reload()
    wait("profile.recipes?.length===1")
    ev("use(7)")

    tap('Prendi 🧋',False)
    wait("bagItems.includes('🧋')&&box.open")
    ev("closeBox();inventory()")
    tap('🧋')
    tap('Mangia')
    wait("!lesson&&!bagItems.length")
    assert ev('profile.energy>90&&fridge.length===1')
    ev("exitBuilding();enterBuilding(10);x=90;y=186;use(0)")
    tap('Aggiungi 🥕 Carota · 5 💵')
    wait('cart.length===1')
    ev("use(0)")
    tap('Alla cassa')
    tap('Paga 5 💵')
    wait("!lesson&&bagItems.includes('🥕')")
    assert ev("coins===195")
    ev("exitBuilding();enterBuilding(0);kitchenDoor(true);use(7)")

    tap('Riponi 🥕',False)
    wait('!lesson&&fridge.length===2')
    assert ev("""()=>{
        closeBox()
        for(const d of cookbook){
            fridge.length=bagItems.length=0
            pantry().push(...d.items.filter(dry))
            fridge.push(...d.items.filter(a=>!dry(a)).map(a=>a==='🍏'?'🍎':a))
            prepareDish(d,[])
            if(!box.open||main.innerText.includes('supermercato'))return false
            closeBox()
            completeDish(d)
            if(fridge.length||bagItems.length!==1||bagItems[0]!==d.icon)return false
            closeBox()
            completeDish(d)
            if(bagItems.length!==1)return false
        }
        const data=snapshot()
        for(const patch of [{fridge:['🛏️']},{profile:{...profile,recipes:['🍲','🍲']}}]){
            try{verifyGame({...data,...patch});return false}catch{}
        }
        bagItems.length=0;fridge.push('🍏','🥛')
        suspended=true
        completeDish(cookbook[0])
        return fridge.join('')==='🍏🥛'&&!bagItems.length&&profile.recipes.length===cookbook.length
    }""")
    assert not errors,errors[:1]
    print('PASS cucina, interruzione, ricette, inventario, spesa, ripresa e annullamento')
    browser.close()
