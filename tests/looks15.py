from pathlib import Path
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'),args=['--no-sandbox'])
    p=browser.new_page(viewport={'width':320,'height':568},has_touch=True)
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.goto((Path(__file__).resolve().parents[1]/'index.html').as_uri())
    p.wait_for_function("guests.length===8")
    ev=p.evaluate
    assert ev("""()=>{
        const copy=JSON.stringify(profile.shape)
        const shapes=guests.map(g=>JSON.stringify(g.shape))
        if(new Set(shapes).size!==8)return false
        avatar()
        for(let i=0;i<4;i++){
            document.querySelectorAll('.steps button')[i].click()
            if(box.scrollWidth>box.clientWidth+1)return false
        }
        const changes=new Set()
        for(let i=0;i<36;i++){
            $('#shuffle').click()
            changes.add($('#av').toDataURL())
        }
        closeBox()
        return changes.size>30&&copy===JSON.stringify(profile.shape)&&guests.every((g,i)=>JSON.stringify(g.shape)===shapes[i])
    }""")
    print("PASS 320px, anteprime, annullamento, otto identità visitatori")
    ev("x=816;y=1100;cycling=true;saveGame()")
    p.reload()
    assert ev("cycling&&x===816&&y===1100")
    ev("cycling=false;enterBuilding(10);x=145;y=450;cart.push('🥛');checkout()")
    p.get_by_role('button',name='Paga 5 💵').tap()
    ev('finishLesson();saveGame()')
    p.reload()
    assert ev("coins===200&&r===10&&!cart.length&&!bagItems.length")
    ev("cart.push('🥛');checkout()")
    p.get_by_role('button',name='Paga 5 💵').tap()
    p.wait_for_function("coins===195")
    p.reload()
    assert ev("coins===195&&bagItems.join('')==='🥛'&&!cart.length&&!lesson")
    ev("let bad=JSON.parse(gameSnapshot);bad.x=-1;bad.y=-1;localStorage.setItem(gameKey,JSON.stringify(bad))")
    p.reload()
    assert ev("r===10&&!roomBlock(r,x,y)&&coins===195")
    assert not errors,errors
    print("PASS ripresa bici, pagamento interrotto e completato, recupero posizione")
    browser.close()
