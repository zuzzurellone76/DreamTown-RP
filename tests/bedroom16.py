"""Villa moderna, stanza e arredamento su schermo piccolo."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'),args=['--no-sandbox'])
    p=b.new_page(viewport={'width':320,'height':568},has_touch=True)
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.goto((Path(__file__).resolve().parents[1]/'index.html').as_uri())
    ev=p.evaluate
    def tap(name):
        p.get_by_role('button',name=name,exact=True).tap()
    def design():
        ev('use(2)')
        tap('🎨 Arreda la cameretta')
        assert ev('box.scrollWidth<=box.clientWidth+1')
    ev("profile.name='Blu';enterBuilding(0);x=450;y=195")
    assert ev('!roomBlock(0,450,140)&&roomSegment(0,450,195,450,88)')
    p.keyboard.down('ArrowUp')
    p.wait_for_function('y<140')
    p.keyboard.up('ArrowUp')
    assert ev("!near&&!objects[0][2]")
    ev("use(2)")
    assert ev("!box.open")
    assert not p.get_by_role('button',name='🚪 Entra in cameretta').count()
    ev('closeBox();x=480;y=230')
    tap('🚪 Entra in cameretta')
    assert ev('bedroom&&!box.open&&!roomBlock(0,x,y)&&roomBlock(0,450,140)')
    design()
    p.get_by_label('Pareti',exact=True).select_option('1')
    tap('Annulla')
    assert ev('decor[0]===0')
    design()
    for i,k in enumerate(['Pareti','Letto','Mobile','Decorazione']):
        p.get_by_label(k,exact=True).select_option(str([1,2,1,3][i]))
    tap('Salva cameretta')
    p.reload()
    assert ev("bedroom&&r===0&&decor.join()==='1,2,1,3'&&coins===200")
    assert ev("""()=>{
        let d=snapshot();delete d.bedroom;delete d.decor;verifyGame(d)
        try{verifyGame({...d,decor:[4,0,0,0]});return false}catch{return true}
    }""")
    ev('x=90;y=195')
    tap('🎹 Usa')
    tap('Suona')
    assert ev("lesson?.mode==='piano'")
    p.keyboard.down('ArrowDown')
    p.wait_for_function('!lesson')
    p.keyboard.up('ArrowDown')
    ev('x=56;y=230')
    tap('🚪 Salotto')
    assert ev('r===0&&!bedroom&&!roomBlock(0,x,y)')
    ev('x=270;y=495')
    tap('🚪 Esci')
    assert ev('r===-1&&!bedroom')
    assert not errors,errors
    print('PASS villa, camera, scelte, annullamento, ripresa, animazione, uscita e compatibilità')
    b.close()
