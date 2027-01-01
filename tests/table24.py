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
        const legacy=JSON.parse(JSON.stringify(snapshot()))
        legacy.profile.tableDish='🍲'
        delete legacy.profile.covers
        resumeGame(legacy)
        if(covers()[0]!=='🍲'||profile.tableDish)return false
        const bad=snapshot()
        try{verifyGame({...bad,profile:{...profile,covers:['sink']}});return false}catch{}
        tableMenu();click('Riponi nello zaino');done()
        click('Apparecchia');walk(13);click('Apparecchia per 3');done()
        walk(11,'🍽️');done()
        if(countState('set')!==4)return false
        bagItems.push('🫓','🥘','🥗')
        for(const a of ['🍲','🫓','🥘','🥗']){
            click('Servi '+foodName(a));walk(11,a);done()
        }
        if(bagItems.length||covers().join('')!=='🍲🫓🥘🥗')return false
        for(let i=0;i<3;i++){
            moveFriendThroughDoor(people[i],0,450,120)
            tableMenu();click('Invita '+friends[i])
            for(let j=0;j<180;j++)drawDiners(j*40,.04)
        }
        if(diners.length!==3||diners.some(g=>g.route.length))return false
        tableMenu();click('Mangiamo insieme')
        lessonTick(lesson.start+100,true)
        if(covers().filter(mealFor).length!==4)return false
        tableMenu();click('Mangiamo insieme');done()
        if(countState('dirty')!==4||diners.length!==3)return false
        click('Saluta gli ospiti');click('Sparecchia');done();walk(12,'🍽️');done()
        click('Lava le stoviglie');finishLesson()
        if(countState('sink')!==4)return false
        sinkMenu();click('Lava le stoviglie');done()
        return countState('wet')===4
    }""")
    p.reload()
    wait("inKitchen()&&countState('wet')===4")
    ev("visitStation(12)")
    tap('Asciuga con il canovaccio')
    tap('Riponi in credenza')
    wait("countState('stored')===4&&box.open")
    assert ev("!bagItems.length&&Math.hypot(x-429,y-473)<1")
    assert not errors,errors[:1]
    print('PASS migrazione, 4 coperti, 3 invitati, pasto, interruzione, lavaggio, ripresa e riordino')
    browser.close()
