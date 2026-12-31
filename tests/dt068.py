from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'),args=['--no-sandbox'])
    p=browser.new_page(has_touch=True)
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.goto((Path(__file__).resolve().parents[1]/'index.html').as_uri())
    ev=p.evaluate
    ev('closeBox();stop();x=3000;y=3200')
    for width,height in [(390,844),(844,390),(1280,720)]:
        p.set_viewport_size(dict(width=width,height=height))
        ev('map()')
        q=p.locator('main canvas').bounding_box()
        point=[q['x']+q['width']*.85,q['y']+q['height']*.89]
        (p.touchscreen.tap if width<1000 else p.mouse.click)(*point)
        assert ev('!box.open && trip && trip.path.at(-1).every((n,i)=>Math.abs(n-[3940,4128][i])<35)')
        p.keyboard.press('ArrowLeft')
        assert ev('!trip')
    ev('x=3000;y=3200')
    p.mouse.click(710,330)
    p.wait_for_function('x>3010')
    p.wait_for_function('!trip')
    assert ev('Math.abs(x-3101)<2')
    p.mouse.click(800,330)
    assert ev('!!trip')
    p.locator('#stick').tap()
    assert ev('!trip')
    print("fase 0")
    # Verify all 31 destination handlers before the next animation frame.
    p.set_viewport_size(dict(width=390,height=844))
    assert ev("""()=>{
        traffic.length=0;map()
        for(let i=0;i<31;i++){
            x=180;y=310;r=-1
            const buttons=[...main.querySelectorAll('button')].filter(b=>!b.innerText.includes('Case e residenti'))
            if(buttons.length!==31)throw Error(buttons.length)
            buttons[i].click()
            if(!trip||box.open||x!==180||y!==310)throw Error(buttons[i].innerText)
        }
        stop();map();return true
    }""")
    print("fase 1")
    p.get_by_role('button',name='🏫 Scuola').tap()
    assert ev('!!trip&&x<600')
    p.wait_for_function('!trip&&Math.abs(x-650)<1&&Math.abs(y-310)<1')
    print("fase 2")
    ev("enterBuilding(1);map()")
    p.get_by_role('button',name='🏖️ Spiaggia').tap()
    assert ev('r===1&&trip.destination[1]===2170')
    p.wait_for_function('r===-1&&trip?.path.at(-1)[1]===2170')
    p.keyboard.press('ArrowLeft')
    assert ev('!trip')
    print("fase 3")
    ev("x=2530;y=885;car='🚗';rider=1;map()")
    p.get_by_text('Bosco · J2',exact=False).tap()
    assert ev("car==='🚗'&&rider===1&&trip&&x<4000")
    p.wait_for_function('!trip&&Math.abs(x-4520)<1',timeout=60000)
    assert ev("rider===1&&car==='🚗'")
    print('PASS 31 destinazioni, scuola, uscita verso spiaggia, auto con passeggero')
    # B3: test dei punti di passaggio con simulazione del tempo e taxi controllato.
    assert ev("""()=>{
        stop();car='';rider=-1;following=0;x=816;y=1100
        const friend=people[0]
        Object.assign(friend,{x:816,y:1140,room:-1})
        navigateTo(954,1100)
        if(!trip)return false
        let paused=0,walked=0,escorted=0
        const taxi={x:911,y:1040,speed:80}
        traffic.push(taxi)
        for(let i=0;i<800&&trip;i++){
            const q=autoStep(5,.04)
            if(q)[x,y]=normPoint(...q)
            followStep(.04)
            if(trip?.pause>0){
              paused++
              if(paused===25)traffic.pop()
            }
            if(x>831&&x<939){
              if(paused<25||Math.abs(y-954)>1||!yieldToWalkers(911,954))return false
              walked++
            }
            if(friend.x>831&&friend.x<939){
              if(Math.abs(friend.y-954)>1)return false
              escorted++
            }
        }
        following=-1
        return !trip&&walked>15&&escorted>10&&Math.hypot(x-954,y-1100)<1
    }""")
    assert ev("""()=>{
        car='🚗';x=911;y=1190
        const taxi={x:859,y:1100,speed:70}
        traffic.push(taxi)
        navigateTo(650,885)
        let fast=0,slow=Infinity,curve=0
        for(let i=0;i<450&&trip;i++){
          const q=autoStep(11.4,.04)
          if(!q)continue
          const d=Math.hypot(q[0]-x,q[1]-y)
          if(d>11.41||gap(...q,taxi)<52)return false
          drive(...q)
          if(y>950&&Math.abs(x-911)>1)return false
          if(y>990)fast=Math.max(fast,d)
          if(x<910&&x>855&&y<915&&y>859){curve++;slow=Math.min(slow,d)}
          if(x<810&&Math.abs(y-859)>1)return false
        }
        traffic.pop()
        return !trip&&fast>slow&&curve>=4&&Math.hypot(x-650,y-859)<1
    }""")
    print('PASS B3, taxi, corsia destra, svolta, attesa, strisce e accompagnatore')
    assert not errors,errors
    browser.close()
