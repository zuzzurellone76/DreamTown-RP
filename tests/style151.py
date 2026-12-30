"""Verifica colori, sovrapposizioni e persistenza dell'avatar."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'), args=['--no-sandbox'])
    p = browser.new_page(viewport={'width':390,'height':844}, has_touch=True, color_scheme='dark')
    errors = []
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.goto((Path(__file__).resolve().parents[1]/'index.html').as_uri())
    p.wait_for_function('guests.length===8')
    p.evaluate('avatar()')
    p.get_by_label('Nome di fantasia').fill('Sole')
    p.get_by_role('button',name='Corpo',exact=True).tap()
    assert p.evaluate("""()=>{
      const rgb=(c,x,y)=>c.getContext('2d').getImageData(x,y,1,1).data.slice(0,3).join()
      return [...document.querySelectorAll('.swatches button')].every(b=>{
        b.click()
        return b.getAttribute('aria-pressed')==='true' &&
          rgb(b.firstChild,16,16)===rgb($('#av'),150,130)
      })
    }""")
    p.get_by_role('button',name='Stile',exact=True).tap()
    def choose(label,value):
        p.get_by_label(label,exact=True).select_option(value)
    choose('Taglio','0')
    choose('Abito','2')
    choose('Maniche','3')
    images=set()
    for item in ['🧢','👒','🎩','berretto']:
        choose('Accessorio',item)
        images.add(p.evaluate("$('#av').toDataURL()"))
    assert len(images)==4
    p.get_by_role('button',name='Salva personaggio').tap()
    p.reload()
    p.wait_for_function('guests.length===8')
    assert p.evaluate("profile.shape.bottom===2 && profile.shape.sleeves===3 && hat==='berretto' && skin==='#50311e'")
    assert p.evaluate("""()=>{
      const c=document.createElement('canvas'),g=c.getContext('2d')
      g.translate(80,100)
      const pixel=(x,y)=>'#'+Array.from(g.getImageData(80+x,100+y,1,1).data.slice(0,3),v=>v.toString(16).padStart(2,'0')).join('')
      for(const bottom of [0,1,2]){
        g.clearRect(-80,-100,200,150)
        doll(g,-1,0,{shape:{...profile.shape,bottom}})
        if(pixel(8,-5)!==(bottom===0?pants:skin)||pixel(8,-10)!==pants||pixel(18,-29)!==skin)return false
      }
      return true
    }""")
    assert not errors,errors
    print('PASS colori, tre abiti, canottiera, quattro cappelli e ripristino')
    browser.close()
