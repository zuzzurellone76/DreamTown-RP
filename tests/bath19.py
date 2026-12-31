"""Villa moderna, accesso al bagno, doccia e riservatezza."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'),args=['--no-sandbox'])
    p=b.new_page(viewport={'width':320,'height':568},has_touch=True)
    p.set_default_timeout(25000)
    errors=[]
    p.on('pageerror',lambda e: (errors.append(str(e)),print(str(e))) if not errors else None)
    p.goto((Path(__file__).resolve().parents[1]/'index.html').as_uri())
    ev=p.evaluate
    def tap(name):
        p.get_by_role('button',name=name,exact=True).tap()
    ev("profile.name='Blu';profile.blush=2;following=0;enterBuilding(0);x=60;y=230")
    tap('🚿 Entra in bagno')
    assert ev('bathroom&&!bedroom&&!canTalk(0)&&following===0&&x===472')
    assert ev("""()=>{
        const d=snapshot()
        try{verifyGame({...d,bedroom:true});return false}catch{}
        delete d.bathroom
        verifyGame(d)
        return bathTools.every((_,i)=>{const [u,z]=item(i);return block(u,z)&&roomRoute(0,x,y,u,z+62)})
    }""")
    p.keyboard.down('ArrowRight')
    p.wait_for_function('!bathroom')
    p.keyboard.up('ArrowRight')
    assert ev('r===0&&following===0')
    ev("use(6)")
    tap('🚿 Vai a fare la doccia')
    p.wait_for_function('bathroom&&box.open')
    assert ev('Math.hypot(x-270,y-202)<.1&&!trip&&box.scrollWidth<=box.clientWidth+1')
    tap('🔥 Calda')
    assert 'Troppo calda' in p.locator('#washHint').inner_text()
    tap('❄️ Fredda')
    tap('💧 Tiepida')
    tap('🚰 Chiudi l’acqua')
    for _ in range(3):tap('🧽 Insapona')
    tap('🚿 Risciacqua')
    tap('🚰 Chiudi l’acqua')
    tap('🧺 Asciugati')
    p.wait_for_function('!lesson&&profile.blush===0')
    assert ev('coins===200&&saveGame()')
    print('PASS accesso, privacy, percorso, temperatura e sequenza')
    p.reload()
    p.wait_for_function('bathroom&&r===0&&!bedroom')
    ev('profile.blush=3')
    tap('🚿 Fai la doccia')
    tap('Annulla')
    assert ev('!box.open&&!lesson&&profile.blush===3')
    tap('🚿 Fai la doccia')
    tap('⚡ Doccia rapida')
    ev('v=1')
    p.wait_for_function('!lesson')
    assert ev('profile.blush===3')
    ev('v=0;use(1)')
    tap('⚡ Doccia rapida')
    p.wait_for_function('!lesson&&profile.blush===0')
    assert ev('''()=>{
      for(const i of [0,2,3,4,5,6,7,7]){
        bathRoute(i)
        for(let j=0;j<500&&trip;j++){
          const q=autoStep(5,.04)
          if(q)[x,y]=q
          if(block(x,y))return false
        }
        if(trip)return false
        if(i!==7){
          if(!lesson||lesson.mode!==bathTools[i][2])return false
          drawActivity(lesson.start+500)
          lessonTick(lesson.start+lesson.duration+1,false)
        }
      }
      return !lesson&&!dimRooms.has(0)&&coins===200
    }''')
    ev('navigateTo(...pos(1))')
    assert ev('trip.path.at(-1).join()==="510,230"')
    p.wait_for_function('!bathroom&&r===0&&trip?.destination')
    p.wait_for_function('r===-1',timeout=60000)
    assert not errors,errors
    print('PASS ripresa, annulla, interruzione, rapido e uscita automatica')
    b.close()
