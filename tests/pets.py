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
    def tap(label):
        p.get_by_role('button',name=label,exact=True).tap(timeout=12000)
    def visit(i):
        ev(f"stop();r=9;[x,y]=item({i});y+=46;use({i})")
    def adopt(i,name,cancel=False):
        visit(i)
        tap('💕 Adotta')
        field=p.get_by_label('Nome del cucciolo')
        field.fill(name)
        tap('💕 Conferma adozione')
        if cancel:
            ev('lessonTick(performance.now(),true)')
        else:
            p.wait_for_function('!lesson')
    tap('🐶 Animali')
    tap('📍 Vai a Cuccioli')
    assert ev('!!trip&&!pet&&r<0')
    visit(0)
    tap('💕 Adotta')
    p.get_by_label('Nome del cucciolo').fill('<img>')
    tap('💕 Conferma adozione')
    assert ev('box.open&&!family.length')
    ev('closeBox()')
    adopt(0,'Pongo',True)
    assert ev('!family.length&&!pet')
    for i,name in enumerate(['Pongo','Lulù','Fiocco']):
        adopt(i,name)
        assert ev('family.length')==i+1
    assert ev("pet==='🐰'&&coins===200&&!bagItems.length")
    visit(3)
    tap('💕 Adotta')
    assert ev('family.length===3&&!box.open')
    visit(0)
    tap('🐾 Porta con te Pongo')
    tap('🐾 Porta con te')
    p.wait_for_function('!lesson')
    p.reload()
    assert ev("family.length===3&&pet==='🐶'&&family[1].name==='Lulù'")
    tap('🐶 Animali')
    assert ev("main.innerText.includes('Pongo')&&!main.innerText.includes('Porta con te')&&box.scrollWidth<=box.clientWidth")
    tap('🏡 Lascia a casa')
    p.reload()
    assert ev("!pet&&family.length===3")
    ev("localStorage.setItem(petKey,'broken')")
    p.reload()
    assert ev("!!petWarning&&!family.length&&localStorage.getItem(petKey)==='broken'")
    assert not errors,errors
    print('PASS PET adozioni, interruzione, capacità, duplicati, saldo, cambio, riapertura, dati protetti')
    b.close()
