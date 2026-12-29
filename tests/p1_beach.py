"""DT-065/055: prove touch, contesto, costruzione, gioco e inventario."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
    p=b.new_page(viewport={'width':390,'height':844},has_touch=True)
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.goto((Path(__file__).resolve().parents[1]/'index.html').as_uri())
    ev=p.evaluate
    p.wait_for_function("typeof beachDry==='function'")
    # Crossing recovery: stationary simulated vehicle, no teleport or collision.
    assert ev('''()=>{const q=people[0],old={...q},full=traffic.splice(0),tick=trafficTick
      try{
        trafficTick=()=>{};traffic.push({x:1285,y:1330})
        Object.assign(q,{x:1285,y:1288,home:1285,homeY:1440,wait:0,path:[[1285,1440]],curb:null,blockedWalk:0})
        for(let j=0;j<800&&!atStop(q);j++){
          const a=q.x,b=q.y;returnStep(.04)
          if(gap(q.x,q.y,traffic[0])<41||outdoorBlock(q.x,q.y)||Math.hypot(offset(q.x,a,WIDTH),offset(q.y,b,HEIGHT))>3.841)return false
        }
        return atStop(q)
      }finally{trafficTick=tick;traffic.splice(0,traffic.length,...full);Object.assign(q,old)}
    }''')
    p.locator('#jump').wait_for()
    assert p.locator('#jump').inner_text()=='⬆️ Salta'
    assert p.locator('#splash').is_hidden()
    ev('outing(1);x=beachX;y=beachY+120')
    p.wait_for_function("afloat()&&document.querySelector('#jump').textContent.includes('Nuota')")
    assert p.locator('#splash').is_visible()
    p.locator('#jump').tap()
    assert ev('strokeUntil>performance.now()&&hop===0')
    p.locator('#splash').tap()
    assert ev('performance.now()-splashStart<800')
    assert ev('()=>{const t=splashStart;splashWater();return t===splashStart}')
    ev("bagItems.push('🏄')")
    p.get_by_role('button',name='🏄 Surfa',exact=True).tap()
    p.wait_for_function("surf&&document.querySelector('#jump').textContent.includes('Cavalca')")
    assert p.locator('#splash').is_hidden()
    p.get_by_role('button',name='Nuota',exact=True).tap()
    p.wait_for_function('!surf')
    ev("x=beachX;y=beachY+235")
    p.wait_for_function("!afloat()&&document.querySelector('#jump').textContent.includes('Salta')")
    assert p.locator('#splash').is_hidden()
    # Real touch opens castle menu, movement cancels without progress.
    ev("[x,y]=castleSpot")
    p.get_by_role('button',name='🏰 Castello',exact=True).tap()
    p.get_by_role('button',name='Costruisci',exact=True).tap()
    p.wait_for_function("lesson?.mode==='sandcastle'")
    p.keyboard.press('ArrowDown',delay=120)
    assert ev("!lesson&&castleLevel===0")
    # Friend already on dry beach. Build one phase jointly; no NPC teleport.
    ev("""[x,y]=castleSpot; Object.assign(people[0],{x:x+45,y:y,home:x+45,homeY:y,visit:'beach',pause:90,wait:0,path:null,curb:null});castleMenu()""")
    p.get_by_role('button',name='Costruisci con Sofia',exact=True).tap()
    assert ev('lesson?.partner===0&&beachBusy(0)')
    assert ev("""()=>{const q=people[0],a=q.x,b=q.y;returnStep(.04);routines(.04);return q.x===a&&q.y===b}""")
    ev("drawActivity(lesson.start+lesson.duration/2);lessonTick(lesson.start+lesson.duration+1,false)")
    assert ev("castleLevel===1&&!lesson")
    for n in [2,3]:
        ev("castleMenu()")
        p.get_by_role('button',name='Costruisci',exact=True).tap()
        ev("lessonTick(lesson.start+lesson.duration+1,false)")
        assert ev(f'castleLevel==={n}')
    ev("castleMenu()")
    assert p.get_by_text('Castello completato!',exact=True).is_visible()
    p.get_by_role('button',name='Torna al gioco').tap()
    ev("[x,y]=ballSpot;beachBallMenu()")
    p.get_by_role('button',name='Gioca con Sofia',exact=True).tap()
    assert ev("lesson?.mode==='ball'&&beachBusy(0)")
    p.get_by_role('button',name='Ferma',exact=True).tap()
    assert ev("!lesson&&!beachBusy(0)&&castleLevel===3")
    # Items are transferred exactly once, only after animation completed.
    for spot,item in [('palmSpot','🥥'),('shellSpot','🐚')]:
        ev(f"[x,y]={spot}")
        p.get_by_role('button',name=f'{item} Raccogli',exact=True).tap()
        assert ev("lesson?.mode==='catch'")
        p.get_by_role('button',name='Ferma',exact=True).tap()
        assert not ev(f"bagItems.includes('{item}')")
        p.get_by_role('button',name=f'{item} Raccogli',exact=True).tap()
        ev("lessonTick(lesson.start+lesson.duration+1,false)")
        assert ev(f"bagItems.filter(a=>a==='{item}').length===1")
        ev(f"collectBeach('{item}')")
        assert ev(f"!lesson&&bagItems.filter(a=>a==='{item}').length===1")
    ev("r=3;x=270;y=420;use(4)")
    assert p.get_by_text('Annaffia la palma',exact=True).is_visible()
    assert p.get_by_text('Raccogli un cocco',exact=True).count()==0
    ev("closeBox();r=8;staff[0].clock=40;staff[0].away=false;x=180;y=222;chat(5)")
    p.get_by_role('button',name='Pattuglie e sicurezza').tap()
    assert 'strisce' in p.locator('.log').inner_text()
    ev("closeBox();r=10;x=360;y=222;staff[1].clock=40;staff[1].away=false;chat(6)")
    p.get_by_role('button',name='Prezzi e offerte').tap()
    assert '5 monete' in p.locator('.log').inner_text()
    assert not errors,errors
    print('PASS DT-065/055/053: spiaggia, comandi contestuali, attività condivise, raccolta e dialoghi',flush=True)
    b.close()
