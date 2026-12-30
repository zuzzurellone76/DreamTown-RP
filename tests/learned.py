from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'),args=['--no-sandbox'])
    p=b.new_page(viewport={'width':390,'height':844},has_touch=True)
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.goto((Path(__file__).resolve().parents[1]/'index.html').as_uri())
    ev=p.evaluate
    def tap(name):
        p.get_by_role('button',name=name,exact=True).tap(timeout=10000)
    ev("""localStorage.setItem(petKey,JSON.stringify({version:3,active:petId(0,0),toys:['ball'],animals:[0,5].map((kind,i)=>({kind,name:['Luna','Tito'][i],id:petId(kind,0),variant:0}))}))""")
    p.reload()
    ev("""training(activePet()).stars=[2,3,0];training(family[1]).stars=[3,0,0];keepPets(family,walkingId)""")
    p.reload()
    tap('🐶 Animali')
    assert not p.get_by_role('button',name='👋 Saluta',exact=True).count()
    ev("window.originPet=[...getBuddy().p];window.oldProgress=JSON.stringify(training(activePet()))")
    tap('🔄 Girati')
    assert ev("!box.open&&getBuddy().showTrick.i===1")
    p.wait_for_timeout(480)
    assert ev("span(originPet,getBuddy().p)<.01")
    p.wait_for_function("!getBuddy().showTrick")
    assert ev("JSON.stringify(training(activePet()))===oldProgress")
    ev("enterBuilding(0);visitResident(family[1])")
    assert not p.get_by_role('button',name='🔄 Girati',exact=True).count()
    tap('👋 Saluta')
    assert ev("resident(family[1]).showTrick.i===0")
    p.wait_for_function("!resident(family[1]).showTrick")
    assert ev("""()=>{
     const c=document.createElement('canvas');c.width=560;c.height=264
     const g=c.getContext('2d')
     for(let kind=0;kind<6;kind++){
      const poses=new Set()
      for(let i=0;i<8;i++){
       g.clearRect(0,0,560,264);g.save();g.translate(280,210)
       drawCommand(g,{kind,variant:0},1,i/8,800);g.restore()
       if(!g.getImageData(280,210,1,1).data[3])return false
       poses.add(c.toDataURL())
      }
      if(poses.size!==8)return false
     }
     return true
    }""")
    assert not errors,errors
    print('PASS comandi fuori allenamento, salvataggi, Villa e 8 pose fisse per specie')
    b.close()
