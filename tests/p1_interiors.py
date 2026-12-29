"""BUG-014/015, DT-042: animation and actual touch door/room actions."""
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
    p.wait_for_function("typeof enterBuilding==='function'")
    ev("traffic.length=0;travel(1);Object.assign(people[1],{x:x-48,y:y+15,room:-1});chat(1)")
    p.get_by_role('button',name='Seguimi',exact=True).tap()
    p.get_by_role('button',name='🚪 Entra',exact=True).tap()
    p.wait_for_function("r===1&&following===1&&people[1].room===1&&canTalk(1)")
    p.keyboard.press('ArrowUp',delay=950)
    p.wait_for_function("Math.hypot(people[1].x-x,people[1].y-y)<=60")
    assert ev("y<375&&following===1&&!block(people[1].x,people[1].y)")
    ev("chat(1)")
    p.get_by_role('button',name='Aspetta qui',exact=True).tap()
    assert ev("following===-1&&people[1].room===1")
    ev("chat(1)")
    p.get_by_role('button',name='Seguimi',exact=True).tap()
    ev("x=270;y=480")
    p.get_by_role('button',name='🚪 Esci',exact=True).tap()
    p.wait_for_function("r===-1&&following===1&&people[1].room===-1&&canTalk(1)")
    p.get_by_role('button',name='🚪 Entra',exact=True).tap()
    p.wait_for_function("r===1&&people[1].room===1")
    ev("chat(1)")
    p.get_by_role('button',name='Aspetta qui',exact=True).tap()
    ev("x=270;y=480")
    p.get_by_role('button',name='🚪 Esci',exact=True).tap()
    assert ev("r===-1&&people[1].room===1&&!canTalk(1)&&!nearby(1)")
    # A different building must not contain Leo; automatic return works off-screen.
    ev("travel(0)")
    p.get_by_role('button',name='🚪 Entra',exact=True).tap()
    assert ev("r===0&&people[1].room===1&&!canTalk(1)")
    ev("people[1].wait=0")
    p.wait_for_function("people[1].room===-1")
    # Actual rendering functions: count skin-coloured long arm rectangles,
    # and verify no extra surf-arm rectangles. Both avatars, multiple phases.
    assert ev("""()=>{travel(3);outing(1);x=650;y=1990;following=1;
      Object.assign(people[1],{room:-1,x:745,y:1990});surf=true;
      const orig=round;
      try{
        for(const id of [-1,1])for(const t of [50,260,650,1100]){
          const arms=[];round=(a,b,w,h,col,...rest)=>{
            if(col===personSkin(id)&&(w===10&&h===22||w===20&&h===8))arms.push([w,h]);
            return orig(a,b,w,h,col,...rest)
          }
          swimmer(t,id);
          if(arms.length!==2||arms.some(a=>a[0]!==10))return false;
        }
        return true;
      }finally{round=orig}
    }""")
    # Intercept actual doll calls in frame: farthest feet drawn first,
    # both outdoor and indoor, and reversed when the player passes in front.
    assert ev("""()=>{const old=doll,raf=window.requestAnimationFrame,seen=[];
      try{
        window.requestAnimationFrame=()=>{};doll=(g,id=-1,...args)=>{seen.push(id);old(g,id,...args)};
        r=-1;following=1;surf=false;x=2100;y=2460;
        Object.assign(people[1],{room:-1,x:2100,y:2509});
        last=performance.now();frame(last);if(seen.indexOf(-1)>seen.indexOf(1)||!seen.includes(1))return false;
        seen.length=0;people[1].y=2411;last=performance.now();frame(last);
        if(seen.indexOf(1)>seen.indexOf(-1))return false;
        enterBuilding(0);x=270;y=220;people[1].x=270;people[1].y=269;
        seen.length=0;last=performance.now();frame(last);
        if(!seen.includes(1)||seen.indexOf(-1)>seen.indexOf(1))return false;
        seen.length=0;people[1].y=171;last=performance.now();frame(last);
        return seen.includes(1)&&seen.indexOf(1)<seen.indexOf(-1);
      }finally{doll=old;window.requestAnimationFrame=raf}
    }""")
    assert not errors,errors
    print('PASS BUG-014/015 e DT-042: doppie braccia, ordine piedi, touch, inseguimento interno, chat, porta e rientro',flush=True)
    b.close()
