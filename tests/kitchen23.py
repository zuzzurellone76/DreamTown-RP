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
    ev("profile.name='Blu';enterBuilding(0);closeBox();kitchenDoor(true)")
    assert ev("""()=>{
        function click(name){
            const b=[...main.querySelectorAll('button')].find(e=>e.innerText.includes(name))
            if(!b)throw Error(name+' / '+main.innerText)
            b.click()
        }
        function walk(i,carry=''){
            if(trip?.carry!==carry)throw Error('Trasporto '+carry)
            for(let n=0;trip&&n<500;n++){
                const q=autoStep(5,.04)
                if(q)[x,y]=q
            }
            const [u,z]=kitchenPoint(i)
            if(Math.hypot(u-x,z-y)>1)throw Error('Percorso '+i)
        }
        function done(){
            drawActivity(lesson.start+300)
            lessonTick(lesson.start+lesson.duration+1,false)
        }
        bagItems.push('🌾','🥩')
        fridge.push('🧀','🍅')
        visitStation(8);walk(8);click('Riponi 🌾');done()
        if(!pantry().includes('🌾')||main.innerText.includes('🥩'))return false
        closeBox()
        visitStation(4);walk(4);click('Focaccia');click('🌾');walk(8);done()
        stop()
        if(!pantry().includes('🌾'))return false
        for(const [name,first,second,station] of [['Spezzatino','🥩','🍅',9],['Focaccia','🌾','🧀',10]]){
            visitStation(4);walk(4);click(name);click(first)
            if(first==='🌾')walk(8)
            done();walk(4,first);done()
            click(second);walk(7);done();walk(4,second);done()
            walk(station,'🥣')
            click('Accendi');click(station===10?'Inforna':'Mescola');click('Spegni');done()
            if(station===9){click('Lascia nello zaino');done()}
            else{click('Servi a tavola');walk(13);done();walk(11,'🍽️');done();walk(11,'🫓');done()}
        }
        return !pantry().length&&bagItems.join('')==='🥘'&&covers()[0]==='🫓'
    }""")
    p.reload()
    wait("inKitchen()&&covers()[0]==='🫓'")
    ev('visitStation(11)')
    tap('Mangia Focaccia',False)
    wait("covers()[0]==='dirty'&&!lesson")
    ev("navigateTo(...pos(1))")
    wait('r===-1')
    assert not errors,errors[:1]
    print('PASS dispensa, trasporto, interruzione, forno, fornelli, tavolo, uscita')
    browser.close()
