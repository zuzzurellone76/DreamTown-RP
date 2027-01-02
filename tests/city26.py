"""Porte, ali laterali, cantieri e cassa su schermo touch."""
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
    p.set_default_timeout(20000)
    ev("profile.name='Blu';closeBox();enterBuilding(1);x=62;y=230")
    tap('🚪 Biblioteca')
    assert ev('wing===1&&saveGame()')
    p.reload()
    wait("r===1&&wing===1")
    ev("x=470;y=230")
    tap("🚪 Ingresso")
    assert ev('wing===0&&x===90')
    ev("exitBuilding()")
    for n in range(1,22):
        ev("""id=>{
          enterBuilding(id)
          for(const j of [1,2]){
            if(!roomRoute(r,270,420,j===1?30:510,230))throw Error('soglia '+id)
            changeWing(j);renderWing(()=>{});roomDoors()
            if(!roomRoute(r,x,y,270,193))throw Error('arredo '+id)
            x=270;y=193;roomTask()
            if(!box.open)throw Error('menu '+id)
            const label=interiors[id][j][2]
            const button=[...main.querySelectorAll('button')].find(el=>el.innerText===label)
            if(button){
             button.click()
             if(lesson?.mode)drawActivity(lesson.start+300)
             finishLesson()
            }
            closeBox()
            backToHall(()=>{})
            for(let k=0;trip&&k<500;k++){const q=autoStep(5,.04);if(q)[x,y]=q}
            if(wing)throw Error('ritorno '+id)
          }
          exitBuilding()
        }""",n)
    for n in range(23,25):
        ev("id=>travel(id)",n)
        tap('🔒 Apertura')
        assert ev("r===-1&&box.open&&main.innerText.includes('Versione prevista')")
        ev("closeBox()")
    ev("enterBuilding(10);changeWing(2);cart.push('🍎');cartMenu()")
    tap("Alla cassa",False)
    wait("wing===0&&box.open&&nearCounter()")
    assert ev("cart.length===1")
    ev("closeBox();cart.length=0;exitBuilding();following=0;people[0].room=-1;enterBuilding(1);x=475;y=230;people[0].x=420;people[0].y=230")
    p.keyboard.down("ArrowRight")
    wait("wing===2")
    p.keyboard.up("ArrowRight")
    assert ev("people[0].room===1&&following===0&&people[0].x<240")
    ev("navigateTo(...pos(2))")
    wait("r===-1&&!wing")
    assert not errors,errors[:1]
    print('PASS 42 stanze, 2 cantieri, salvataggio, cassa')
    browser.close()
