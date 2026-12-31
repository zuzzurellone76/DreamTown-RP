"""Residenze, assegnazioni, compatibilità, accessi e mappa."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'),args=['--no-sandbox'])
    p=browser.new_page(viewport={'width':320,'height':568},has_touch=True)
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.goto((Path(__file__).resolve().parents[1]/'index.html').as_uri())
    p.wait_for_function('guests.length===8')
    ev=p.evaluate
    def tap(name):
        p.get_by_role('button',name=name,exact=True).tap()
    assert ev("""()=>{
      const d=snapshot(),rows=d.estate
      if(rows.length!==7||new Set(rows.map(v=>v.lot)).size!==7)return false
      if(new Set(rows.flatMap(e=>e.occupants)).size!==8)return false
      if(rows.some(v=>!v.occupants.includes(v.owner)))return false
      const old={...d};delete old.estate;verifyGame(old)
      rows[1].lot=rows[0].lot
      try{verifyGame(d);return false}catch{return true}
    }""")
    ev("profile.name='Blu';saveGame();avatar()")
    tap('🏡 La mia casa')
    assert 'A1' in p.locator('dialog').inner_text()
    tap('🏘️ Tutte le case')
    assert ev('box.scrollWidth<=box.clientWidth+1')
    p.get_by_role('button',name='🏡 Casa Felce',exact=False).tap()
    assert 'Nora e Lino' in p.locator('dialog').inner_text()
    # Registra la partenza nello stesso evento, prima che avanzi il primo frame.
    ev("document.addEventListener('click',()=>window.departureX=x,{once:true})")
    tap('🧭 Vai alla casa')
    assert ev('trip.path.at(-1).join()===pos(20).join()&&window.departureX===180')
    ev('stop();map()')
    tap('🏘️ Case e residenti')
    assert ev('main.querySelectorAll("button").length===8')
    ev('closeBox()')
    for n in range(18,22):
        ev(f"stop();[x,y]=pos({n})")
        tap('🚪 Entra')
        assert ev(f'r==={n}&&!roomBlock(r,x,y)')
        assert ev("""()=>{
          for(let i=0;i<6;i++){
            const [a,b]=item(i)
            if(!roomBlock(r,a,b))return false
            x=a;y=b+48;use(i)
            if(!box.open||!main.querySelector('button'))return false
            main.querySelector('button').click()
            if(!lesson)return false
            drawActivity(lesson.start+500)
            lessonTick(performance.now(),true)
            if(lesson)return false
          }
          return true
        }""")
        ev('closeBox();x=270;y=500')
        tap('🚪 Esci')
        assert ev(f'r===-1&&!outdoorBlock(x,y)&&[x,y].join()===pos({n}).join()')
    ev('saveGame()')
    p.reload()
    assert ev("profile.name==='Blu'&&JSON.parse(gameSnapshot).estate[0].owner==='player-'+profile.id&&coins===200")
    assert not errors,errors
    print('PASS 7 abitazioni, 8 residenti, vecchio formato, duplicato, percorso, accessi e ripresa')
    browser.close()
