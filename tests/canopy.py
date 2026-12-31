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
    ev("""window.birdTest=(kind,u,z)=>{
      stop();r=-1;car='';x=u;y=z
      const a={kind,variant:0,id:petId(kind,0),name:'Blu'}
      family=[a];walkingId=a.id;buddy=null
      const b=getBuddy();b.mode=kind===4?'explore':'lead'
      return b
    }
    const originalTree=tree,originalArt=petArt
    window.order=[]
    tree=(...args)=>{if(args[3]===2)order.push('tree');originalTree(...args)}
    petArt=(...args)=>{if(args[1]===activePet())order.push('pet');originalArt(...args)}
    window.layerTest=()=>{order.length=0;const raf=requestAnimationFrame;try{window.requestAnimationFrame=()=>{};frame(performance.now())}finally{window.requestAnimationFrame=raf}return [order.indexOf('pet'),order.lastIndexOf('tree')]}
    window.sit=q=>{buddy.perch=q;buddy.p=q.slice();buddy.next=100;buddy.landed=true}
    birdTest(4,...pos(0))
    sit(perches([x,y]).find(q=>Math.abs(q[0]-x-132)<1&&Math.abs(q[1]-y+41.4)<1))""")
    def above():
        pet,tree=ev("layerTest()")
        assert pet>tree>=0,(pet,tree)
    above()
    assert ev("perches([x,y]).some(q=>q[0]===x&&q[1]===y-228)")
    ev("""const [uTest,zTest,sTest]=wood.find(([a,b])=>Math.floor(a/CELL)===9&&Math.floor(b/CELL)===2)
    birdTest(4,uTest-70,zTest)
    sit(perches([x,y]).find(q=>q[0]===uTest&&Math.abs(q[1]-zTest+68*sTest)<.01))""")
    above()
    ev("buddy.landed=false;buddy.p=[x,y]")
    above()
    ev("sit([x+65,y])")
    pet,tree=ev('layerTest()')
    assert tree>pet>=0
    assert ev("buddy.mode='shoulder';levels(buddy.a)[4]=20;buddy.rest=quietSpot(buddy,[x,y]);buddy.p=buddy.rest.slice();buddy.rest.high&&((pair)=>pair[0]>pair[1]&&pair[1]>=0)(layerTest())")
    ev("birdTest(3,x,y)")
    pet,tree=ev('layerTest()')
    assert tree>pet>=0
    assert not errors,errors
    print('PASS villa, tetto, bosco J3, volo, terra e criceto')
    b.close()
