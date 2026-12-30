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
    def setup(k):
        ev("""kind=>localStorage.setItem(petKey,JSON.stringify({version:3,active:petId(kind,0),toys:['ball'],animals:[0,1].map(variant=>({kind,variant,id:petId(kind,variant),name:variant?'Blu':'Luna',training:{xp:24,best:0,memory:0,stars:[3,0,0]}}))}))""",k)
        p.reload()
        ev("enterBuilding(0)")
        tap('🐶 Animali')
        tap('🪺 Un nuovo cucciolo')
    name=p.get_by_label('Nome del piccolo')
    for k in range(6):
        setup(k)
        label='🥚 Fai schiudere l’uovo' if k>=4 else '💕 Accogli il piccolo'
        if k==0:
            assert ev("box.scrollWidth<=box.clientWidth")
            for bad in ['123','Luna']:
                name.fill(bad)
                tap(label)
                assert name.is_enabled()
            name.fill('Milo')
            tap(label)
            tap('Torna al gioco')
            p.wait_for_timeout(2400)
            assert ev("family.length===2&&JSON.parse(petSnapshot).animals.length===2")
            tap('🐶 Animali')
            tap('🪺 Un nuovo cucciolo')
        name.fill('Milo')
        tap(label)
        tap('🐾 Conosci Milo')
        assert ev("atVilla(family[2])&&resident(family[2]).p.length===2")
        p.reload()
        assert ev("""family.length===3&&family[2].name==='Milo'&&family[2].variant===2&&family[2].parents.join()===family.slice(0,2).map(a=>a.id).join()&&petAge(family[2])==='Cucciolo'&&activePet()===family[0]&&ownedToys[0]==='ball'&&family[0].training.stars[0]===3""")
        ev("enterBuilding(0)")
        assert ev("nurseryReason().includes('piena')")
    setup(1)
    assert ev("""()=>{const a=family[0];a.training.xp=23;if(!nurseryReason())return false;a.training.xp=24;levels(a)[1]=10;if(!nurseryReason())return false;levels(a)[1]=90;a.kind=2;if(!nurseryReason())return false;a.kind=1;return !nurseryReason()}""")
    name.fill('Milo')
    ev("localStorage.setItem(petKey,petSnapshot+' ')")
    tap('💕 Accogli il piccolo')
    p.wait_for_function("main.innerText.includes('non salvata')")
    assert ev("family.length===2&&localStorage.getItem(petKey)===petSnapshot+' '")
    assert not errors,errors
    print('PASS nido, 6 specie, capienza, cure, nomi, interruzione, conflitto e riapertura')
    b.close()
