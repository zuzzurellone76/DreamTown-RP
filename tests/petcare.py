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
    ev("""localStorage.setItem(petKey,JSON.stringify({version:3,active:petId(0,0),toys:['disc'],animals:[0,5].map((kind,i)=>({kind,name:['Luna','Tito'][i],id:petId(kind,0),variant:0}))}))""")
    p.reload()
    assert ev('family.every(a=>a.care.length===6)&&ownedToys[0]==="disc"&&new Set(meals).size===6')
    ev("for(let i=0;i<32;i++)careTick(30)")
    assert ev("priority(activePet())===5&&family[1].care[5]===100")
    before=ev("family.map(a=>a.care)")
    p.reload()
    assert ev("family.map(a=>a.care)")==before
    tap('🐶 Animali')
    tap('Bisogni e cure di Tito')
    assert ev("main.innerText.includes('Villa moderna')&&!main.querySelector('section')")
    tap('🐾 Tutti gli animali')
    tap('Bisogni e cure di Luna')
    ev("careTick(30)")
    assert ev('activePet().care')==before[0]
    tap('💧 Dai acqua')
    tap('Interrompi')
    assert ev('activePet().care')==before[0]
    for j in [1,0,2,3,4,5]:
        p.locator('main section button').nth(j).tap()
        p.wait_for_function("!!main.querySelector('.careNote')")
        assert ev(f'activePet().care[{j}]===100&&box.scrollWidth<=box.clientWidth')
    assert ev("family[1].care")==before[1]
    ev('closeBox();enterBuilding(0)')
    tap('🐶 Animali')
    tap('Bisogni e cure di Tito')
    tap('🥬 Verdure per tartarughe')
    p.wait_for_function("family[1].care[0]===100")
    p.reload()
    assert ev("family[1].care[0]===100&&activePet().care.every(v=>v===100)&&ownedToys[0]==='disc'&&coins===250")
    ev("""Object.defineProperty(document,'hidden',{value:true});careTick(30)""")
    assert ev("activePet().care.every(v=>v===100)")
    ev("localStorage.setItem(petKey,petSnapshot.replace('[100,100','[-1,100'))")
    p.reload()
    assert ev("!!petWarning&&!family.length")
    assert not errors,errors
    print('PASS PET 2 migrazione v3, bisogni, malessere, interruzione, cure, villa, assenza, dati protetti')
    b.close()
