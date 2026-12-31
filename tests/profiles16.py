"""Partite separate, primo slot compatibile con 1.15.1."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'),args=['--no-sandbox'])
    p=browser.new_page(viewport={'width':320,'height':568},has_touch=True)
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.goto((Path(__file__).resolve().parents[1]/'index.html').as_uri())
    ev=p.evaluate
    def tap(name):
        p.get_by_role('button',name=name,exact=True).tap()
    def profiles():
        ev('avatar()')
        tap('👥 I miei personaggi')
        assert ev('box.scrollWidth<=box.clientWidth+1')
    def switch(name):
        with p.expect_navigation(wait_until='load'):
            tap(name)
        p.wait_for_function("location.hash!=='#crea' && (box.open||guests.length===8)")
    ev("profile.name='Sole';decor=[1,2,3,1];coins=125;ties[1]=2;bagItems.push('🍏');keepPets([{id:petId(0,0),kind:0,name:'Milo',variant:0}],null)")
    first=ev('profile.id')
    profiles()
    switch('＋ Nuovo personaggio')
    assert ev("profile.id")!=first
    assert ev("!profile.name&&decor[2]===0&&coins===200&&!family.length&&!bagItems.length&&!ties[1]&&slot!==''")
    p.get_by_label('Nome di fantasia').fill('Luna')
    for _ in range(3):tap('Avanti →')
    tap('Salva personaggio')
    ev("coins=95;ties[2]=1")
    profiles()
    switch('Gioca con Sole · 125 💵')
    assert ev("profile.id")==first
    assert ev("!slot&&decor[2]===3&&coins===125&&family[0].name==='Milo'&&ties[1]===2&&bagItems[0]==='🍏'")
    profiles()
    switch('Gioca con Luna · 95 💵')
    p.reload()
    assert ev("profile.name==='Luna'&&coins===95&&ties[2]===1&&!family.length")
    ev("saveMenu()")
    tap('Ricomincia da zero')
    tap('Continua con il reset')
    switch('Cancella e ricomincia')
    assert ev("!profile.name&&coins===200&&JSON.parse(localStorage.getItem('dreamtown.game')).coins===125")
    tap('👥 I miei personaggi')
    switch('Gioca con Sole · 125 💵')
    assert ev("family[0].name==='Milo'")
    assert not errors,errors
    print('PASS due profili, inventario, animali, relazioni, saldo, ripresa e reset isolato')
    browser.close()
