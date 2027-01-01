"""Ricettario, fonti, varianti, assaggi e ripristino."""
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
    p.set_default_timeout(12000)
    ev("profile.name='Blu';enterBuilding(1);closeBox();classroom(0)")
    tap("📖 Libri di cucina")
    tap("🥧 Torta di mele")
    ev("lessonTick(lesson.start+lesson.duration+1,false)")
    assert ev("logDish('🥧').source==='Libro di cucina'")
    ev("closeBox();exitBuilding();following=0;enterBuilding(0);kitchenDoor(true)")
    wait("canTalk(0)")
    ev("chat(0)")
    def ask(t):
        p.locator('form input').fill(t)
        tap('Invia')
        return p.locator('.log').inner_text().splitlines()[-1]
    assert 'Vuoi' in ask('Sai come si fa il frullato di fragole?')
    assert not ev("!!logDish('🍓🥛')")
    assert 'imparato' in ask('Sì grazie!')
    assert 'non la conosco' in ask('Come si fa la torta di pere?')
    ev("closeBox();bagItems.push('🍏','🍓','🧀');recipeBook()")
    tap('🧪 Sperimenta')
    tap('🍏');tap('🍓');tap('Mescola')
    p.locator('dialog input').fill('Alba')
    tap('Inizia la preparazione')
    assert ev("document.querySelector('h2').textContent.includes('Alba')")
    assert ev("""()=>{
      function click(s){const b=[...main.querySelectorAll('button')].find(v=>v.innerText===s);if(!b)throw Error(s);b.click()}
      function done(){lessonTick(lesson.start+lesson.duration+1,false)}
      function walk(){for(let n=0;trip&&n<500;n++){const q=autoStep(5,.04);if(q)[x,y]=q}}
      for(const a of ['🍏','🍓']){click(a);walk();done();walk();done()}
      for(const s of ['sinistra','destra','centro'])main.querySelector('[aria-label="Mescola a '+s+'"],[aria-label="Mescola al '+s+'"]').click()
      done()
      const a=mealFor('🍽️1')
      if(a?.name!=='Alba'||!bagItems.includes(a.icon))return false
      const b={...a,name:'Tramonto',parent:a.icon,icon:'🍽️2',items:['🍏','🧀']}
      bagItems.push('🍏');completeDish(b)
      if(!logDish(b.icon)||taste(a,0)<=taste(b,0))return false
      diners.push({id:0,route:[],u:460,z:225})
      for(const d of [a,b,a]){
       closeBox();profile.covers=['🥘',d.icon,'stored','stored']
       dine([0,1]);done()
       if(countState('dirty')!==2)return false
      }
      return !logDish('🥘')&&reviews(logDish(a.icon)).includes('Assaggi 2')&&logDish(b.icon).votes.length===1
    }""")
    p.reload()
    wait("inKitchen()")
    assert ev("""()=>{
      const backup=JSON.parse(JSON.stringify(snapshot()))
      verifyGame(backup)
      const a=logDish('🍽️1')
      if(a.votes.length!==2||mealFor('🍽️2').parent!==a.id)return false
      backup.profile.notebook.find(e=>e.id===a.id).votes.push(7)
      try{verifyGame(backup);return false}catch{return true}
    }""")
    assert ev("""()=>{
      closeBox();kitchenDoor(false);exitBuilding();enterBuilding(6)
      for(const label of ["Stendi la pasta","Aggiungi il pomodoro","Inforna"]){
       use(0);[...main.querySelectorAll("button")].find(b=>b.innerText===label).click()
       lessonTick(lesson.start+lesson.duration+1,false)
      }
      if(logDish("🍅🫓")?.source!=="Pizzeria")return false
      exitBuilding();enterBuilding(0);kitchenDoor(true)
      const a=mealFor("🍽️1")
      for(let n=0;n<2;n++){bagItems.push(...a.items);completeDish(a);closeBox()}
      experiment(["🍏","🥛"])
      ;[...main.querySelectorAll("button")].find(b=>b.innerText==="Frulla").click()
      return level(logDish(a.icon))==="Padroneggiata"&&document.querySelector("h2").innerText.includes("Frullato di mela")&&logDish(a.icon, {})===undefined
    }""")
    ev("closeBox();kitchenDoor(false);bedroomDoor(true);decor[2]=3;bedroomAction(0)")
    tap("📖 Libri di cucina")
    tap("🥣🍅 Crema di pomodoro")
    ev("lessonTick(lesson.start+lesson.duration+1,false)")
    assert ev("logDish('🥣🍅').source==='Libro di cucina'")
    ev("closeBox();bedroomDoor(false);following=0;people[0].room=0;ties[0]=2;topics[0]=null;kitchenDoor(true)")
    wait("canTalk(0)")
    ev("chat(0)")
    assert "Freschezza estiva" in p.locator(".log").inner_text()
    assert "Va bene" in ask("No grazie")
    assert not ev("!!logDish('🍉🍓')")
    assert not errors,errors[:1]
    print('PASS libri, dialogo libero, esperimenti, varianti, voti e ripristino')
    browser.close()
