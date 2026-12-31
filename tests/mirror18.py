"""Verifica tocco, conferma, annullamento, profilo e dialoghi locali."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'),args=['--no-sandbox'])
    p=b.new_page(viewport={'width':320,'height':568},has_touch=True)
    p.set_default_timeout(12000)
    errors=[]
    p.on('pageerror',lambda e: (errors.append(str(e)),print(str(e))) if not errors else None)
    p.goto((Path(__file__).resolve().parents[1]/'index.html').as_uri())
    ev=p.evaluate
    def tap(name):
        p.get_by_role('button',name=name,exact=True).tap()
    ev("profile.name='Blu';enterBuilding(0);bedroomDoor(true);use(1)")
    tap('Specchiati')
    p.wait_for_function('mirrorSeat()&&box.open')
    assert ev('heading===0&&!block(x,y)&&box.scrollWidth<=box.clientWidth+1')
    tap('🪮 Pettinati')
    tap('Codini')
    rect=p.locator('#glass').bounding_box()
    for x,y in [(91,63),(135,50),(179,63)]:
        p.touchscreen.tap(rect['x']+x*rect['width']/270,rect['y']+y*rect['height']/180)
    tap('Conferma')
    p.wait_for_function('profile.arrangement===1&&!lesson')
    def blush():
        ev('vanityMenu()')
        tap('🎨 Trucco')
        tap('Rosa')
        tap('⚡ Rapido')
    blush()
    tap('Annulla')
    assert ev('!profile.blush')
    blush()
    tap('Conferma')
    p.wait_for_function('profile.blush===1&&!lesson')
    p.reload()
    p.wait_for_function('profile.blush===1&&profile.arrangement===1')
    ev("vanityMenu()")
    tap('🚰 Lava il viso')
    tap('⚡ Rapido')
    tap('Conferma')
    ev('v=1')
    p.wait_for_function('!lesson')
    assert ev('profile.blush===1')
    ev('v=0;approachMirror()')
    tap('🚰 Lava il viso')
    tap('⚡ Rapido')
    tap('Conferma')
    p.wait_for_function('profile.blush===0&&!lesson')
    ev('x=180;y=245')
    q=p.locator('#c').bounding_box()
    s=min(1.2,q['width']/460)
    p.touchscreen.tap(q['x']+.46*q['width']+90*s,q['y']+.46*q['height']-105*s)
    p.wait_for_function('mirrorSeat()&&box.open')
    tap('⚡ Guardati subito')
    p.wait_for_function('!lesson')
    assert ev('!box.open&&heading===0&&profile.arrangement===1')
    print('PASS specchio, tocco e persistenza')
    assert ev("""()=>{
      const reply=(i,t,topic)=>Dialoghi.respond(t,{id:i,residence:residenceFacts(i),topic,child:i===4,places,items:[]})
      for(const i of [0,1,2,3,5,6]){
        const a=reply(i,'Tu dove vivi?'),h=residenceFacts(i)
        if(a.topic!=='home'||!a.text.includes(h.name))return false
        const msg=reply(i,'Dov’è?',a.topic).text
        if(!msg.startsWith(h.name+' si trova nel lotto '+h.lot+', a ')||!msg.endsWith(h.landmarks[0].name+'.'))return false
        if(reply(i,'Dove è?',a.topic).text!==msg||reply(i,'Vicino a cosa?',a.topic).text!==msg)return false
      }
      return reply(7,'Dove abiti?').text.includes('passaggio')&&
       !reply(4,'Dove abiti?').text.includes('Felce')&&
       reply(5,'Abiti vicino alla scuola?').text.includes('Scuola')&&
       reply(0,'Dove abiti? telefono').text.includes('dati personali')
    }""")
    ev('closeBox();exitBuilding();r=-1;people[0].room=-1;people[0].x=x;people[0].y=y;following=0;chat(0)')
    tap('Dove abiti?')
    tap('Dov’è?')
    assert ev("logs[0].includes('Casa rosa si trova nel lotto D2, a un isolato dalla Casa sul mare.')")
    assert not errors,errors
    print('PASS dialoghi case, visitatori, minori e privacy')
    b.close()
