"""Visitatore esterno, invito in chat, ingresso, pasto e uscita dalla Villa."""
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
    wait("guests.length===8")
    ev("""profile.name='Blu';travel(0);chatNames[7]='Mina'
    Object.assign(guestAt(7),{x:x+23,y,wait:60,path:[]});chat(7)""")
    tap('Seguimi')
    ev("chat(7)")
    for message in ['Vieni da me?', 'A mangiare']:
        p.locator('form input').fill(message)
        tap('Invia')
    assert ev("guestAt(7).follow&&main.innerText.includes('tocca il tavolo')")
    tap('Torna al gioco')
    tap('🚪 Entra')
    wait('r===0&&guestAt(7).room===0&&canTalk(7)')
    ev("x=450;y=120")
    tap('🍳 Entra in cucina')
    ev("profile.covers=['🍲','🥗','stored','stored'];visitStation(11)")
    tap('Invita Mina')
    wait('!diners[0].route.length')
    ev('visitStation(11)')
    tap('Mangiamo insieme')
    wait("countState('dirty')===2")
    ev("closeBox();kitchenDoor(false);x=270;y=510")
    tap('🚪 Esci')
    assert ev("r===-1&&guestAt(7).room===-1&&guestAt(7).follow&&chatNames[7]==='Mina'")
    ev("chat(7)")
    tap('Aspetta qui')
    tap('🚪 Entra')
    assert ev("guestAt(7).room===-1&&!guestAt(7).follow")
    ev("exitBuilding();traffic.length=0;chat(7)")
    tap("Seguimi")
    tap("🚪 Entra")
    wait("guestAt(7).room===0")
    assert ev("""()=>{
        exitBuilding()
        const v=guestAt(8)
        Object.assign(v,{x:pos(1)[0],y:pos(1)[1],room:-1,follow:true,wait:0,path:[],cross:null})
        enterBuilding(0)
        if(v.room===0)return false
        for(let n=0;n<3500&&v.room<0;n++)visitTick(v,.04)
        return v.room===0&&guestAt(7).room===0
    }""")
    assert not errors,errors[:1]
    print('PASS Mina, invito in chat, Villa, tavolo, pasto, uscita e attesa')
    browser.close()
