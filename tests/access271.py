"""DT-076 · Accessi E3, recupero e pagamento atomico."""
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
    assert ev("""()=>{
      profile.name='Blu';closeBox();enterBuilding(22);floorPlan()
      if(!main.innerText.includes('Retrobancone'))throw Error('pianta')
      closeBox();suspended=true
      const balance=coins
      enroll(0)
      if(coins!==balance||profile.course||profile.passes)throw Error('rollback')
      suspended=false;closeBox()
      const old=JSON.parse(JSON.stringify(snapshot()))
      old.wing=2;old.profile.course={id:0,step:1,added:1}
      resumeGame(old)
      if(wing!==2||!profile.passes.includes(0)||coins!==balance)throw Error('migrazione')
      changeWing(1);changeWing(4);changeWing(0)
      academy()
      function click(s){[...main.querySelectorAll('button')].find(b=>b.innerText===s).click()}
      click('Cambia corso');click('Sì, cambia')
      enroll(1);enroll(1)
      if(coins!==balance-10||!enrolled(0)||!enrolled(1))throw Error('cambio')
      const data=JSON.parse(JSON.stringify(snapshot()))
      delete data.profile.course;data.wing=2;resumeGame(data)
      if(wing!==0)throw Error('accesso')
      data.wing=0;data.y=100;resumeGame(data)
      if(y<185)throw Error('banco')
      return !saveIssue
    }""")
    assert not errors,errors[:1]
    print('PASS pagamento, cambio, accessi e migrazione')
    browser.close()
