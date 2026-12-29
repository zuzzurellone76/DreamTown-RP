"""DT-049/042/047 · touch e reazioni dell'accompagnatore nel browser."""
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
    p.wait_for_function("typeof companionTick==='function'")
    ev("""outing(1);[x,y]=[650,1990];Object.assign(people[0],{x:700,y:1990,home:700,homeY:1990,wait:0,pause:90,path:null,curb:null});chat(0)""")
    p.get_by_role('button',name='Seguimi',exact=True).tap()
    p.wait_for_function('following===0&&companion?.zone==="water"')
    # Force deterministic alternatives for the test only; use actual touch input.
    ev("window.dtRandom=Math.random;Math.random=()=>0")
    p.locator('#splash').tap()
    p.wait_for_function("companionFx(0)?.kind==='splash'")
    assert ev('!companionSurf(0)&&bagItems.length===0')
    p.keyboard.press('ArrowDown',delay=120)
    assert ev('!companion.reaction')
    ev("Math.random=()=>.999;companion.lastSplash=-Infinity;splashStart=-Infinity")
    before=ev('distanceTo(people[0])')
    p.locator('#splash').tap()
    p.wait_for_function("companionFx(0)?.kind==='avoid'")
    p.wait_for_function(f'distanceTo(people[0])>{before+8}')
    assert ev('inBay(people[0].x,people[0].y)&&following===0')
    ev("Math.random=window.dtRandom;bagItems.push('🏄')")
    p.get_by_role('button',name='🏄 Surfa',exact=True).tap()
    p.wait_for_function('companionSurf(0)&&!companion.reaction')
    assert ev("bagItems.length===1&&bagItems[0]==='🏄'&&coins===250")
    # Verify both boards are drawn with distinct actual fill colours.
    assert ev("""()=>{const old=oval,colors=[];try{
      oval=(a,b,c,d,col)=>{colors.push(col);old(a,b,c,d,col)}
      swimmer(performance.now(),-1);swimmer(performance.now(),0)
      return colors.includes('#ff8366')&&colors.includes(companionBoards[0])
    }finally{oval=old}}""")
    p.get_by_role('button',name='Nuota',exact=True).tap()
    p.wait_for_function('!surf&&!companionSurf(0)')
    # Walk out rather than teleport. Companion follows all the way onto sand.
    p.keyboard.down('ArrowDown')
    p.wait_for_function('y>=2155')
    p.keyboard.up('ArrowDown')
    p.wait_for_function('!afloat()&&!inBay(people[0].x,people[0].y)&&following===0')
    p.wait_for_function("companion?.zone==='beach'&&!!companion.gesture")
    assert ev("['shell','look','read','wave'].includes(companion.gesture.kind)")
    p.keyboard.press('ArrowLeft',delay=120)
    assert ev("!companion.gesture")
    # Explicit castle partner keeps the original shared action; never mutates NPC inventory.
    ev("[x,y]=castleSpot;Object.assign(people[0],{x:x+45,y:y});castleMenu()")
    p.get_by_role('button',name='Costruisci con Sofia').tap()
    p.wait_for_function('beachBusy(0)')
    p.get_by_role('button',name='Ferma',exact=True).tap()
    assert ev('following===0&&castleLevel===0')
    # Wait/road safety, movement and novel context using full game logic.
    assert ev("""()=>{const old=traffic.splice(0);try{
      x=415;y=410;people[0].x=415;people[0].y=460;resetCompanion()
      for(let j=0;j<90;j++){const a=people[0].x,b=people[0].y;companionTick(.04);followStep(.04);if(outdoorBlock(people[0].x,people[0].y)||Math.hypot(offset(people[0].x,a,WIDTH),offset(people[0].y,b,HEIGHT))>8.601)return false}
      if(following!==0||closestRoad(people[0].x,people[0].y).distance<61||!companion.gesture)return false
      companionTick(.04,true);if(companion.gesture||companion.curb||companion.pauseOnCurb)return false
      return true
    }finally{traffic.push(...old)}}""")
    for zone,xy in [('park',[180,2130]),('grass',[1120,2140]),('wood',[2100,2460])]:
        ev(f"r=-1;car='';following=0;[x,y]={xy};people[0].x=x+25;people[0].y=y;resetCompanion();companionTick(.65)")
        assert ev(f"companion.zone==='{zone}'&&!!companion.gesture"),(zone,ev("companion?.zone"))
    ev("r=-1;car='';following=0;x=650;y=2150;people[0].x=690;people[0].y=2150;chat(0)")
    p.get_by_role('button',name='Aspetta qui',exact=True).tap()
    assert ev('following===-1&&!companion')
    ev("car='🚗';rider=3;companionTick(.1)")
    assert ev("companion?.zone==='car'&&companion.id===3")
    ev("leaveCar();companionTick(.04)")
    assert ev("!companion&&rider===-1")
    assert not errors,errors
    print('PASS DT-049/042/047: touch, reazioni, surf, riva, attività contestuali, marciapiede, interruzione e auto',flush=True)
    b.close()

