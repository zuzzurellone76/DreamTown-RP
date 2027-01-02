"""DT-075 · Accademia su schermo touch e persistenza."""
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
        print(name,flush=True)
        p.get_by_role('button',name=name,exact=exact).first.tap()
    def wait(expr):
        p.wait_for_function(expr)
    p.set_default_timeout(45000)
    ev("profile.name='Blu';closeBox();travel(22)")
    tap("🚪 Entra")
    wait("r===22")
    ev("x=270;y=373;use(4)")
    tap("Frullato di fragole",False)
    ev("closeBox();x=67;y=230")
    tap('🚪 Aula')
    ev("x=270;y=193;roomTask()")
    tap('Forno')
    tap('Rileggi')
    tap('Frulla')
    ev("lessonTick(lesson.start+100,true)")
    assert ev('!lesson&&profile.course.step===0')
    def finish():
        ev('drawActivity(lesson.start+300);lessonTick(lesson.start+lesson.duration+1,false)')
    ev("roomTask()")
    tap('Frulla')
    finish()
    ev('closeBox();changeWing(0);changeWing(2);x=270;y=193;roomTask()')
    tap('🍏')
    tap('Riprova')
    tap('🍓')
    finish()
    p.reload()
    wait('r===22&&wing===2&&profile.course.added===1')
    ev('roomTask()')
    tap('🥛')
    finish()
    tap('Frulla')
    finish()
    ev('closeBox();x=475;y=230')
    tap('🚪 Degustazione')
    assert ev('wing===3&&saveGame()')
    p.reload()
    wait('wing===3')
    ev('x=270;y=193;roomTask()')
    tap('Assaggia')
    finish()
    assert ev("!profile.course&&logDish('🍓🥛').count===1&&logDish('🍓🥛').source==='Accademia'")
    ev('closeBox();navigateTo(...pos(1))')
    wait('r===-1&&!wing')
    assert ev("""()=>{
      stop();enterBuilding(22)
      const before=JSON.stringify([coins,bagItems])
      function click(label){
       const b=[...main.querySelectorAll('button')].find(v=>v.innerText.includes(label))
       if(!b)throw Error(label)
       b.click()
       if(lesson)lessonTick(lesson.start+lesson.duration+1,false)
      }
      remember(discoveries[0],'Amici')
      for(const d of [...discoveries,discoveries[0],discoveries[0]]){
       closeBox();wing=0;use(1);click(d.name)
       closeBox();changeWing(1);roomTask();click(method(d))
       closeBox();changeWing(0);changeWing(2);roomTask()
       for(const v of d.items)click(v)
       click(method(d));closeBox();changeWing(3);roomTask();click('Assaggia')
      }
      return !saveIssue&&level(logDish('🥧'))==='Padroneggiata'&&logDish('🥧').source==='Amici'&&profile.notebook.length===5&&before===JSON.stringify([coins,bagItems])
    }""")
    assert not errors,errors[:1]
    print('PASS Accademia E3 · 5 ricette, ripresa, porte, errori, livelli e inventario')
    browser.close()
