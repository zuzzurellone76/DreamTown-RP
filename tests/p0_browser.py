import os
from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
 p=b.new_page(viewport={'width':390,'height':844},has_touch=True)
 errors=[]
 p.on('pageerror',lambda e: errors.append(str(e)))
 p.set_default_timeout(20000)
 p.goto(sys.argv[1] if len(sys.argv)>1 else (Path(__file__).resolve().parents[1]/'index.html').as_uri())
 ev=p.evaluate
 p.wait_for_function("typeof special==='function'")
 assert '1.27.0' in p.title();assert not errors,errors
 ev("""void(window.run=(k,i,name,interrupt=false)=>{
 if(k!==r){travel(k);r=k;x=270;y=420}
 if(i>=0){[x,y]=item(i);y+=46;use(i)}
 let el=[...main.querySelectorAll('button')].find(e=>e.innerText.includes(name))
 if(!el||el.disabled)throw Error(name+' / '+main.innerText)
 el.click()
 if(lesson){for(let f of [.1,.45,.9])drawActivity(lesson.start+lesson.duration*f);lessonTick(lesson.start+lesson.duration+1,interrupt)}
 return true
 })""")
 for l in Path(__file__).with_name('p0-activities.txt').read_text().splitlines():
  if l.startswith("x=WIDTH-1"):p.wait_for_function("car==='🚗'&&rider===1",timeout=12000)
  if not l:continue
  if l.startswith('#'):print(l,flush=True);continue
  assert ev('()=>{'+l+'}'),l
  assert not errors,errors
 p.wait_for_timeout(200)
 assert ev('x<500&&rider===1&&car==="🚗"');ev('stop();garageMenu();run(-1,-1,"Scendi")');assert ev('!car&&rider===-1')
 assert not errors,errors
 p.wait_for_function("!people[1].curb")
 assert ev("waitTime(0)===25&&waitTime(.5)===40&&waitTime(.99999)===55")
 assert ev("nearby(1)&&!nearby(0)&&!block(people[1].x,people[1].y)")
 ev("chat(1)")
 p.get_by_text("Seguimi",exact=True).tap()
 assert ev("following===1")
 assert ev("""()=>{
 const q=people[1],initial=x
 x=wrap(x+(offset(q.x,x,WIDTH)>0?-70:70),WIDTH)
 const d=distanceTo(q)
 followStep(.04)
 const ok=distanceTo(q)<d&&!block(q.x,q.y)
 x=initial
 return ok
 }""")
 ev("x=415;y=415;people[1].x=415;people[1].y=415;chat(1)")
 p.get_by_text("Aspetta qui",exact=True).tap()
 assert ev("following===-1&&crowns.length>0")
 p.wait_for_function("!people[1].curb&&people[1].resting")
 assert ev("""()=>{
 const q=people[1],a=q.x,b=q.y,first=q.gesture.kind
 if(closestRoad(a,b).distance<61||q.wait<23||!q.gesture.waiting)return false
 for(let j=0;j<125&&q.gesture.kind===first;j++)returnStep(.04)
 if(q.gesture.kind===first||q.x!==a||q.y!==b)return false
 for(const kind of ['dance','tap','look','sway','wave','walk'])animateFriend(1,kind,.45)
 for(const t of [50,440,8120])garden(180,2190,t,()=>{})
 return true
 }""")
 ev("chat(1)")
 p.get_by_text("Seguimi",exact=True).tap()
 assert ev("following===1&&!people[1].curb&&!people[1].gesture")
 ev("travel(0);garageMenu();run(-1,-1,'🚗')")
 assert ev("main.innerText.includes('Sofia')&&!main.innerText.includes('Leo')&&!main.innerText.includes('Mia')&&!main.innerText.includes('Emma')")
 ev("closeBox()")
 assert ev("""()=>{
 const q=people[0],old={...q}
 try{
 q.x=540;q.y=374;following=0;returnStep(.04);following=1
 for(let j=0;j<610;j++)returnStep(.04)
 if(q.x!==540||q.y!==374)return false
 for(let j=0;j<2300;j++){
 const a=q.x,b=q.y;returnStep(.04)
 if(outdoorBlock(q.x,q.y)||Math.hypot(offset(q.x,a,WIDTH),offset(q.y,b,HEIGHT))>4)return false
 }
 return q.x===82&&q.y===332
 }finally{following=-1;Object.assign(q,old)}
 }""")
 assert ev("!car&&!lesson&&rider===-1")
 assert ev("""()=>{
 const saved=tree,original=doll,order=[]
 tree=(a,b,t,l)=>order.push(l)
 doll=(c,i)=>{if(i===-1)order.push(3)}
 const raf=window.requestAnimationFrame
 try{
 window.requestAnimationFrame=()=>{}
 x=180;y=310
 frame(performance.now())
 if(!crowns.some(([a,b])=>a===312&&b===323))return false
 order.length=0
 x=4699;y=4699
 frame(performance.now())
 if(!crowns.length||crowns.some(([a,b])=>Math.abs(a-x)>600||Math.abs(b-y)>900))return false
 order.length=0
 x=2530;y=885
 frame(performance.now())
 return order.includes(1)&&order.includes(2)&&order.lastIndexOf(1)<order.indexOf(3)&&order.indexOf(3)<order.indexOf(2)
 }finally{tree=saved;doll=original;window.requestAnimationFrame=raf}
 }""")
 ev("outing(0);x=125;y=4*CELL+225")
 p.get_by_text('Dondolati',exact=True).tap()
 p.wait_for_function("lesson?.mode==='swing'")
 p.get_by_text('Ferma',exact=True).tap()
 assert ev('!lesson')
 ev('x=252;y=4*CELL+235')
 p.get_by_text('⚽ Gioca con Mia',exact=True).tap()
 p.wait_for_function("lesson?.mode==='ball'")
 p.keyboard.press('ArrowDown',delay=130)
 assert ev('!lesson')
 ev("outing(1);x=CELL+210;y=4*CELL+192")
 p.get_by_text('🏄 Surfa',exact=True).tap()
 p.wait_for_function('surf')
 p.keyboard.press('ArrowDown',delay=260)
 assert ev("!afloat()&&!surf")
 assert not errors,errors
 print('PASS',p.title())

 # Test dei punti interni dell'asfalto a partire dal canvas effettivo.
 assert ev("""()=>{
   const cvs=document.createElement('canvas'),g=cvs.getContext('2d',{willReadFrequently:true})
   cvs.width=cvs.height=240
   const junctionTests=[[2765,885],[4645,885],[-55,885],[1355,2765],[1355,4645],[1355,-55],[2765,2765],[4645,4645],[-55,-55],corner,[1825,415],[3705,885],[3705,3705],[1355,3705]]
   let tested=0
   for(const [a,b] of junctionTests){
     g.setTransform(1,0,0,1,0,0);g.fillStyle='#99d6a0';g.fillRect(0,0,240,240)
     g.translate(120-a,120-b)
     paintRoads(g,visibleRoadCopies(a-120,b-120,a+120,b+120))
     const pixels=g.getImageData(0,0,240,240).data
     for(let i=10;i<230;i+=4)for(let j=10;j<230;j+=4){
       if(closestRoad(a+i-120,b+j-120).distance>44)continue
       const k=(j*240+i)*4
       // grigio dell'asfalto oppure miscela con la segnaletica gialla:
       // esclusi i due colori dei bordi chiari, con tolleranza AA sulle linee.
       const [rr,gg,bb]=[pixels[k],pixels[k+1],pixels[k+2]]
       if((rr===223&&gg===199&&bb===135)||(rr===215&&gg===222&&bb===220))throw Error('Bordo trasversale: '+[a,b,i,j])
       tested++
     }
   }
   return tested>3000
 }""")
 print('PASS raster canvas raccordi')
 assert ev("""()=>{
  if(ROWS!==10||COLS!==10||WIDTH!==4700||HEIGHT!==4700||doors.size!==25)return false;
  for(let j=0;j<10;j++)for(let i=0;i<10;i++){
   const id=tile(i,j),a=i*CELL+180,b=j*CELL+310;
   if(j<4&&i<4){if(id!==j*4+i||pos(id).join()!==[a,b].join())return false}
   else if(i===4&&j<2){if(id!==16+j||pos(id).join()!==[a,b].join()||isWood(i,j)||outdoorBlock(a,b)||!outdoorBlock(a,b-90))return false}
   else if([[4,2],[4,3],[5,3],[6,1],[8,1],[4,7],[6,7]].some(([u,v])=>i===u&&j===v)){if(id<18||pos(id).join()!==[a,b].join()||isWood(i,j)||outdoorBlock(a,b)||!outdoorBlock(a,b-90))return false;continue}
   else if(id!==null||outdoorBlock(a,b))return false;
   if((i>=6||j>=6)&&!isWood(i,j))return false;
  }
  return true;
 }""")
 ev('map()')
 assert '100 lotti' in p.locator('dialog').inner_text()
 for dest in ['I9','J2','C10','J10']:
  p.get_by_text('Bosco · '+dest,exact=False).tap()
  assert ev('!car&&r===-1&&!!trip&&closestRoad(...trip.path.at(-1)).distance>=55')
  ev('map()')
 ev('closeBox()')
 print('PASS 100 lotti, 25 posizioni, atlante e accessi nuovi')
 # Verifica dei tre raccordi con input tastiera reale, e discesa.
 for a,b,key,expect in [(4680,885,'Right','x<120'),(20,885,'Left','x>4580'),(1355,4680,'Down','y<120'),(1355,20,'Up','y>4580')]:
  ev(f"r=-1;x={a};y={b};boardCar('🚗',2)")
  p.keyboard.press('Arrow'+key,delay=300)
  assert ev(expect+'&&rider===1&&closestRoad(x,y).distance<=28.001'),[key,ev('[x,y]')]
 ev('x=4480;y=4480;boardCar("🚙",3);x=4480;y=4480')
 for a,b,end in [('Right','Down',"district().includes('A1')"),('Left','Up',"district().includes('J10')&&x<4590")]:
  p.keyboard.down('Arrow'+a);p.keyboard.down('Arrow'+b)
  p.wait_for_function(end,timeout=5000)
  p.keyboard.up('Arrow'+b);p.keyboard.up('Arrow'+a)
  assert ev('rider===2&&closestRoad(x,y).distance<=28.001')
 ev("garageMenu()")
 p.get_by_text('Scendi',exact=True).tap()
 assert ev("!car&&rider===-1")
 print('PASS raccordi tastiera e discesa')
 # Nuova pagina per la regressione generale e per la scuola.
 ev("suspended=true;localStorage.removeItem(gameKey);localStorage.removeItem(petKey)");p.reload();p.wait_for_function("typeof special==='function'")
 ev("travel(1)")
 p.get_by_text('🚪 Entra',exact=True).tap()
 ev("[x,y]=item(0);y+=48")
 p.wait_for_function("near?.[0].includes('Usa')")
 p.locator('#act').tap()
 p.get_by_text('Studia',exact=True).tap()
 assert ev("lesson?.k===0")
 p.keyboard.press('ArrowDown',delay=150)
 assert ev("!lesson")
 ev("use(2)")
 p.get_by_text('Prepara lo zaino',exact=True).tap()
 ev("lessonTick(lesson.start+lesson.duration+1,false)")
 # prova effettiva di trasferimento libro
 ev("use(2);startLesson(2,true);lessonTick(lesson.start+lesson.duration+1,false)")
 assert ev("packed")
 print('PASS Scuola')
 for k in range(18):
  ev(f"travel({k})")
  p.get_by_text('🚪 Entra',exact=True).tap()
  p.wait_for_function(f'r==={k}')
  for i in range(ev('objects[r].length')):
   if k==0 and i in (2,4,7):
    assert ev(f"villaFloorFree(0,{i})&&!block(...item({i}))")
    continue
   ev(f'[x,y]=item({i});y+=48')
   p.wait_for_function(f"near?.[0]===(r===12&&{i}===1?'🚪':objects[r][{i}])+' Usa'")
   p.locator('#act').tap()
   assert ev("""()=>{if(!box.open||!block(...item("""+str(i)+""")))return false
   let el=main.querySelector('button:not(:disabled)')
   if(el)el.click()
   if(lesson){
    let before=coins
    for(let n of [.05,.4,.9]){let t=lesson.start+n*lesson.duration;if(lesson.mode)drawActivity(t);else drawLesson(t)}
    lessonTick(performance.now(),true)
    if(lesson||coins!==before)return false
   }
   closeBox();return true}"""),(k,i,ev("[r,x,y,box.open,near?.[0]]"))
   if k==0 and i in (4,7):
    p.wait_for_function('!trip&&box.open')
    assert ev("document.querySelector('h2').textContent")==('📖 Ricettario' if i==4 else '🧊 Frigorifero')
    ev('closeBox()')
   if k==0 and i==6:
    assert ev("trip?.bathTool===1")
    ev("stop()")
   assert not errors,errors
  ev("x=270;y=480")
  p.get_by_text('🚪 Esci',exact=True).tap()
  assert ev('r===-1')
  print(k,'ok',flush=True)
 ev("travel(0)")
 p.mouse.move(84,755);p.mouse.down();p.mouse.move(127,755);p.wait_for_timeout(240);p.mouse.up()
 assert ev("x>185")
 ev("r=4;use(1)")
 for i in range(2):
  ev("use(1)")
  p.get_by_text('Apri la cassaforte',exact=True).tap()
  p.get_by_text('8',exact=True).tap()
 assert ev('coins===300')
 ev("r=6;coins=0;use(0)")
 p.get_by_text('Metti nel carrello',exact=False).first.tap()
 p.wait_for_function('cart.length===1')
 ev('x=145;y=450;goToCounter()')
 assert p.get_by_role('button',name='Paga 5 💵').is_disabled()
 p.get_by_text('Posa tutto').tap()
 assert ev('!cart.length')
 assert ev('!lesson&&coins===0')
 ev('r=0;use(0)')
 p.get_by_text('Arreda la villa').tap()
 p.get_by_text('🎹',exact=True).tap()
 assert ev("activities[0][0][1]==='piano'")
 for wh in [(320,568),(844,390),(1280,720)]:
  p.set_viewport_size(dict(zip(['width','height'],wh)))
  ev('travel(0);map()')
  p.get_by_text('🌳 Parco').tap()
  p.wait_for_timeout(140)
  assert ev('r===-1&&trip?.path.at(-1)[1]===4*CELL+290&&y<4*CELL')
  assert ev('!box.open')
 assert not errors,errors
 print('PASS regressione')
 p.set_viewport_size({'width':390,'height':844})
 ev("suspended=true;localStorage.removeItem(gameKey);localStorage.removeItem(petKey)");p.reload()
 # DT-049: the old dialogue regression now places both speakers in voice range.
 ev('people[1].x=x+45;people[1].y=y')
 p.get_by_text('Chat',exact=False).first.tap()
 def ask(msg,expected):
  p.locator('form input').fill(msg)
  p.get_by_text('Invia',exact=True).tap()
  answer=p.locator('.log').inner_text().splitlines()[-1]
  assert expected in answer,(msg,answer)
 ask('Ciao, come stai?', 'Sto bene')
 ask('Andiamo a prendere un gelatto?', 'Gelateria')
 ask('Dove?', 'Gelateria')
 p.get_by_text('Leo',exact=True).tap()
 ask('Dove?', 'Non ho capito')
 p.get_by_text('Sofia',exact=True).tap()
 ask('E poi?', 'tre gusti')
 ask('Non voglio il gelato','cambiamo')
 ask('Dove?', 'Non ho capito')
 ask('Come ti chiami?', 'Sofia')
 ask('Quante monete ho?', '200')
 ask('Come faccio a prendere la pizza?', 'Pizzeria')
 ask('Il tuo telefono?', 'dati personali')
 ask('<b>xyz</b>', 'Non ho capito')
 assert not p.locator('.log b').count()
 assert not errors,errors
 print('PASS DT-041')

 ask('Ciao sono luna','Piacere')
 ask('Ciao','Sono Sofia')
 ask('Vieni con me?', 'Dove andiamo')
 ask('Al parco!', 'Parco')
 ask('No', 'cambiamo')
 ask('Mi chiamo Stella', 'Piacere')
 ask('Sì!', 'Dove andiamo')
 ask('Decidi tu', 'Parco')
 ask('Non vieni con me?', 'cambiamo')
 ask('Vieni con me in macchina?', 'Auto')
 ask('Ciao sono luna telefono', 'dati personali')
 assert not errors,errors
 print('PASS BUG-004')

 p.locator('#back').tap()
 ev("travel(0);boardCar('🚗',2);x=200;y=415")
 p.keyboard.press('ArrowDown',delay=220)
 assert ev("y>420&&y<=443.01")
 ev("x=200;y=415")
 stick=p.locator('#stick').bounding_box()
 px,py=stick['x']+64,stick['y']+64
 p.mouse.move(px,py);p.mouse.down();p.mouse.move(px,py-40);p.wait_for_timeout(200);p.mouse.up()
 assert ev("y<410&&y>=386.99&&rider===1")
 assert not errors,errors

 p.wait_for_function("document.querySelector('#jump').textContent.includes('Accelera')")
 pedal=p.locator('#jump').bounding_box()
 p.mouse.move(pedal['x']+20,pedal['y']+20)
 p.mouse.down()
 assert ev("drivingSpeed()===428")
 p.mouse.up()
 assert ev("drivingSpeed()===285")
 p.keyboard.down('Shift')
 assert ev("drivingSpeed()===428")
 p.keyboard.up('Shift')
 assert ev("""()=>{
 // Isolate curb timing from random traffic. Traffic interaction is tested separately below.
 const savedCars=traffic.splice(0);try{
 for(const [a,b] of [[885,415],[885,388],[912,250],[250,415],[2819,885],[1355,2819],corner]){
  x=a;y=b;car='🚗';rider=1;leaveCar()
  const p=people[1]
  if(!p.curb)return false
  for(let i=0;i<60&&p.curb;i++){
   returnStep(.04)
   if((p.curb&&p.wait!==null)||outdoorBlock(p.x,p.y))return false
  }
  const d=closestRoad(p.x,p.y).distance
  if(p.curb||d<61.9||d>63)return false
  if(a===912&&p.x<940)return false
  const u=p.x,z=p.y
  if(!(p.wait>=25&&p.wait<=55))return false
  const frames=Math.floor(p.wait/.04)-1
  for(let i=0;i<frames;i++)returnStep(.04)
  if(p.x!==u||p.y!==z)return false
  for(let i=0;i<10;i++)returnStep(.04)
  if(p.x===u&&p.y===z)return false
 }
 }finally{traffic.push(...savedCars)}
 return true
 }""")
 p.get_by_text('⬆️ Salta',exact=True).tap()
 assert ev("hop>performance.now()")
 assert not errors,errors

 ev("travel(3);boardCar('🚙',0);x=1492;y=415;garageMenu()")
 assert ev("main.innerText.includes('Scendi')&&main.innerText.split('Fai salire').length===2")
 p.get_by_text("Fai salire Emma",exact=True).tap()
 assert ev("car==='🚙'&&rider===3&&x===1492&&y===415")
 ev("garageMenu()")
 assert ev("!main.innerText.includes('Fai salire')")
 p.get_by_text("Fai scendere Emma",exact=True).tap()
 assert ev("car==='🚙'&&rider===-1&&people[3].curb!==null")
 p.get_by_text("Scendi",exact=True).tap()
 p.wait_for_function("!people[3].curb")
 assert ev("!car&&closestRoad(people[3].x,people[3].y).distance>=61")
 assert not errors,errors

 ev("Object.assign(people[2],parkSpot,{visit:'park',home:parkSpot.x,homeY:parkSpot.y,pause:90,curb:null,path:null,wait:null});outing(0);garageMenu()")
 p.locator("main").get_by_text("🚗",exact=True).tap()
 p.get_by_text("Mia",exact=True).tap()
 p.wait_for_function("rider===2")
 assert ev("rider===2&&!miaPlaying()")
 ev("garageMenu()")
 p.get_by_text("Scendi",exact=True).tap()
 assert ev("""()=>{
 for(let j=0;j<2800&&!miaPlaying();j++)returnStep(.04)
 return miaPlaying()
 }""")
 ev("x=415;y=2091;car='🚙';garageMenu()")
 p.get_by_text("Fai salire Mia",exact=True).tap()
 assert ev("rider===2&&!miaPlaying()&&x===415")
 ev("leaveCar()")
 assert ev("""()=>{
 for(const [i,q] of people.entries()){
  x=q.x;y=q.y
  if(!nearby(i))return false
 }
 for(const worker of staff){
  const before=worker.clock
  worker.clock=1;r=-1
  if(!shiftState(worker).outside)return false
  drawWorker(worker,...pos(worker.room))
  r=worker.room
  for(let j=0;j<110;j++){
   worker.clock=4+j/10
   const q=shiftState(worker)
   if(q.outside||block(q.x,q.y))return false
   drawWorker(worker)
  }
  if(!shiftState(worker).working)return false
  worker.clock=worker.period-1
  if(!shiftState(worker).outside)return false
  worker.clock=before
 }
 travel(0);return true
 }""")
 assert not errors,errors

 assert ev("""()=>{
 const all=[...people,...staff]
 for(const [i,p] of all.entries()){
  if(i>=4){
   p.clock=p.period-.01;routines(.02)
   if(!p.away)return false
  }
  p.stops=[]
  const seen=new Set()
  for(let n=0;n<3;n++){
   nextStop(p,i);seen.add(p.visit)
   for(let j=0;j<2200&&!atStop(p);j++){
    returnStep(.04)
    if(outdoorBlock(p.x,p.y))throw Error('collision '+i)
   }
   if(!atStop(p))throw Error('route '+i+' '+JSON.stringify(p))
   pastime(p,460)
   setDestination(p,null,p.base,0)
   for(let j=0;j<2200&&!atStop(p);j++)returnStep(.04)
   if(!atStop(p))throw Error('return '+i+' '+JSON.stringify([p,traffic]))
  }
  if(seen.size!==3)return false
 }
 return true
 }""")
 assert not errors,errors

 assert ev("""()=>{
 outing(1)
 const original=swimmer,raf=window.requestAnimationFrame,seen=[]
 try{
  window.requestAnimationFrame=()=>{}
  swimmer=(t,id=-1)=>{seen.push(id);original(t,id)}
  for(const i of [0,1,2,3]){
   const q=people[i]
   following=i;x=650;y=1990;q.x=650;q.y=2090
   for(let j=0;j<20;j++)followStep(.04)
   seen.length=0;frame(performance.now())
   if(!seen.includes(i)||!seen.includes(-1))throw Error('swim '+i)
   y=2160
   for(let j=0;j<25;j++)followStep(.04)
   seen.length=0;frame(performance.now())
   if(seen.includes(i)||seen.includes(-1))throw Error('shore '+i)
  }
  ctx.save();ctx.setTransform(1,0,0,1,0,0)
  for(const id of [-1,0,1,2,3,5,6]){
   ctx.clearRect(0,0,150,180)
   ctx.save();ctx.translate(75,100);original(380,id);ctx.restore()
   if(ctx.getImageData(30,118,90,45).data.some(v=>v))throw Error('feet '+id)
   if(!ctx.getImageData(62,70,26,25).data.some(v=>v))throw Error('head '+id)
  }
  ctx.restore()
  return !inBay(502,1920)&&inBay(650,2000)
 }finally{swimmer=original;window.requestAnimationFrame=raf;following=-1}
 }""")
 assert not errors,errors

 session=p.context.new_cdp_session(p)
 session.send('Emulation.setTimezoneOverride',{'timezoneId':'Europe/Rome'})
 assert ev("""()=>{
 lightMode=0
 syncClock(new Date('2026-03-29T00:59:00Z'))
 if(!$('#clock').textContent.includes('01:59'))return false
 syncClock(new Date('2026-03-29T01:00:00Z'))
 if(!$('#clock').textContent.includes('03:00'))return false
 syncClock(new Date('2026-12-31T23:00:00Z'))
 if(!dark||!$('#clock').textContent.includes('00:00 · 01/01'))return false
 syncClock(new Date(2026,5,21,12))
 if(dark||night!==0)return false
 if(localSky(new Date(2026,5,21,19)).level>=localSky(new Date(2026,11,21,19)).level)return false
 for(let m=1;m<1440;m++){
 const level=i=>localSky(new Date(2026,11,21,0,i)).level
 if(Math.abs(level(m)-level(m-1))>.02)return false
 }
 return true
 }""")
 session.send('Emulation.setTimezoneOverride',{'timezoneId':'America/New_York'})
 assert ev("()=>{syncClock(new Date('2026-12-31T23:00:00Z'));return $('#clock').textContent.includes('18:00 · 31/12')}")
 ev("window.dispatchEvent(new Event('pageshow'))")
 assert ev("Math.abs(new Date($('#clock').dateTime)-Date.now())<2000")
 assert ev("""()=>{
 r=-1;following=-1;car='';rider=-1;stop()
 x=700;y=442
 junctions.forEach(j=>j.owner=null)
 traffic.forEach((q,i)=>{
  const origin=i<2?442:912
  Object.assign(q,{size:886,left:origin,top:origin,outer:false,manoeuvre:null})
  const phase=[170,1920,1020,2780][i]
  Object.assign(q,lanePoint(q,phase),{phase,manoeuvre:null,reverse:0,retreat:0,speed:0,blocked:0})
 })
 const v=traffic[0]
 Object.assign(v,lanePoint(v,170),{phase:170,reverse:0,retreat:0,speed:80})
 for(let i=0;i<60;i++){trafficTick(.04);if(gap(x,y,v)<41)throw Error('pedestrian')}
 if(v.speed!==0)throw Error('yield')
 car='🚗';x=v.x+54;y=v.y
 drive(x-17,y)
 if(gap(x,y,v)<52)throw Error('boost collision')
 car='';x=180;y=310
 const distances=traffic.map(()=>0)
 for(let i=0;i<2000;i++){
 const before=traffic.map(q=>[q.x,q.y])
 trafficTick(.04)
 traffic.forEach((q,j)=>{
 const step=gap(...before[j],q)
 if(step>4.1||!laneFree(q.x,q.y,q,52)||closestRoad(q.x,q.y).distance>28.01)throw Error('geometry '+JSON.stringify([step,closestRoad(q.x,q.y).distance,traffic]))
 distances[j]+=step
 })
 }
 if(distances.some(d=>d<500))throw Error('stuck '+distances)
 return true
 }""")
 assert not errors,errors

 assert ev("""()=>{
 const [v,w]=[traffic[0],traffic[2]]
 const full=traffic.splice(0,traffic.length,v,w)
 try{
 for(const [q,phase] of [[v,886+400],[w,346]]){
  Object.assign(q,lanePoint(q,phase),{phase,manoeuvre:null,reverse:0,retreat:0,speed:0,blocked:0})
 }
 junctions[0].owner=null
 trafficTick(.04)
 if(junctions[0].owner!==v||w.speed!==0||v.speed<=0)throw Error('priority')
 for(let j=0;j<175;j++){
  trafficTick(.04)
  if(gap(v.x,v.y,w)<52)throw Error('intersection collision')
 }
 if(v.y<=990||w.x<=1400)throw Error(JSON.stringify([v,w]))
 return true
 }finally{traffic.splice(0,traffic.length,...full)}
 }""")
 ev("lightMenu()")
 p.get_by_text("Notte",exact=True).tap()
 assert ev("dark&&night===1")
 ev("lightMenu()")
 p.get_by_text("Giorno",exact=True).tap()
 assert ev("!dark&&night===0")
 ev("lightMenu()")
 p.get_by_text("Automatica",exact=True).tap()
 assert ev("lightMode===0")
 assert not errors,errors

 assert ev("""()=>{
 const full=traffic.splice(0),v={...full[0],left:442,top:442,size:886,outer:false}
 traffic.push(v)
 const reset=(phase=200)=>Object.assign(v,lanePoint(v,phase),{phase,speed:0,reverse:0,retreat:0,blocked:0,manoeuvre:null})
 try{
  reset();r=-1;car='🚗';x=v.x+60;y=v.y
  let frames=0
  for(let i=0;i<132;i++){
   const prev=v.x
   trafficTick(.04)
   if(v.x<prev)frames++
   if(v.angle!==Math.PI/2||prev-v.x>.89||v.x>prev||v.y!==442)throw Error('reverse jump')
  }
  if(frames<35||v.retreat!==34&&Math.abs(v.retreat-34)>.001||v.speed!==0)throw Error('reverse duration')
  x=180;y=415
  for(let i=0;i<60;i++)trafficTick(.04)
  if(v.phase<=200||v.angle!==Math.PI/2)throw Error('restart')
  reset();x=v.x+60;y=v.y
  const rear={...v,x:v.x-52,phase:148,pace:0}
  traffic.push(rear)
  let rearMoved=false,frontMoved=false,passed=false
  for(let i=0;i<290;i++){
   const prev=v.x
   trafficTick(.04)
   if(rear.phase<148)rearMoved=true
   if(v.phase<200){
    if(!rearMoved)throw Error('queue order')
    frontMoved=true
   }
   if(gap(v.x,v.y,rear)<52||gap(x,y,v)<52||Math.abs(v.x-prev)>6)throw Error('unsafe pass')
   if(v.manoeuvre?.kind==='pass')passed=true
  }
  if(!passed||!frontMoved||v.x<x+52||v.y!==442)throw Error('pass '+JSON.stringify([v,rear]))
  traffic.pop()
  reset(300);x=v.x+60;y=v.y
  const stopX=x
  let turned=false
  for(let i=0;i<220;i++){
   const prev={...v}
   trafficTick(.04)
   if(v.manoeuvre?.kind==='turn')turned=true
   if(gap(v.x,v.y,prev)>6||gap(x,y,v)<52)throw Error('unsafe turn')
  }
  if(!turned||!v.outer||v.y!==388||v.x>=stopX-100||Math.sin(v.angle)>-.99)throw Error('turn '+JSON.stringify(v))
  for(let k=0;k<4;k++){
   for(const outer of [true,false]){
    const size=outer?994:886,left=outer?388:442,phase=k*size+300
    Object.assign(v,{outer,size,left,top:left,phase})
    Object.assign(v,lanePoint(v,phase))
    const m={kind:'turn',x:v.x,y:v.y,angle:v.angle,f:.999}
    const end=manoeuvrePoint(m,1)
    x=100;y=415;v.manoeuvre=m;advanceManoeuvre(v,.04)
    if(gap(end.x,end.y,v)>.01||Math.cos(v.angle-end.angle)<.999)throw Error('wrong lane')
   }
  }
  for(let i=0;i<4*v.size;i++){
   const d=lanePoint(v,i+1).angle-lanePoint(v,i).angle
   if(Math.abs(Math.atan2(Math.sin(d),Math.cos(d)))>.04)throw Error('turn')
  }
  return true
 }finally{traffic.splice(0,traffic.length,...full);car=''}
 }""")
 assert not errors,errors

 assert ev("""()=>{
 const full=traffic.splice(0)
 const v={left:442,top:442,size:886,phase:450,pace:92,reverse:0,blocked:0,speed:0,retreat:0}
 traffic.push(v)
 const tick=n=>{for(let i=0;i<n;i++){
  const prev={...v}
  trafficTick(.04)
  if(gap(v.x,v.y,prev)>6||gap(x,y,v)<52)throw Error('unsafe recovery')
 }}
 try{
  Object.assign(v,lanePoint(v,v.phase))
  r=-1;car='🚗';x=v.x+60;y=v.y
  tick(80)
  while(v.reverse>0)tick(1)
  if(!v.retreat)throw Error('first reverse')
  for(let n=0;n<2;n++){
   x=v.x+54
   const phase=v.phase
   tick(249)
   if(v.phase!==phase||v.reverse)throw Error('early')
   tick(2)
   if(v.phase>=phase)throw Error('no retry '+JSON.stringify(v))
   while(v.reverse>0)tick(1)
  }
  x=180;y=415
  tick(40)
  if(!v.speed||v.retreat)throw Error('restart')
  Object.assign(v,lanePoint(v,200),{phase:200,still:0,speed:0})
  if(!startManoeuvre(v))throw Error('pass setup')
  tick(21)
  x=v.x+52;y=v.y
  tick(251)
  if(!v.manoeuvre?.undo)throw Error('no rollback')
  tick(50)
  if(v.manoeuvre||Math.abs(v.y-442)>.01)throw Error('return to lane')
  return true
 }finally{traffic.splice(0,traffic.length,...full);car=''}
 }""")
 assert not errors,errors

 assert ev("""()=>{
 const q=staff[1],v={x:1382,y:1256.93}
 const walker={x:1420.92,y:1272,path:[[1240,1272]]}
 return walkingClear(walker,v.x,v.y-2,v)&&!walkingClear(walker,v.x,v.y+2,v)
 }""")

 # DT-049/050/053: real dialog and proximity, stable identities, public play.
 ev("suspended=true;localStorage.removeItem(gameKey);localStorage.removeItem(petKey)");p.reload()
 ev("r=-1;car='';rider=-1;x=180;y=310")
 p.get_by_role('button',name='Chat').tap()
 assert p.get_by_role('button',name='Sofia',exact=True).count()==1
 assert p.get_by_role('button',name='Leo',exact=True).count()==0
 ev("x=1000;y=1400");p.wait_for_function("!box.open")
 ev("chat()")
 assert 'Nessun personaggio' in p.locator('main').inner_text()
 ev("closeBox();r=-1;childClock=0;({x,y}=parkChild());chat(4)")
 assert p.get_by_role('heading',name='💬 Lino').count()==1
 ask('Vuoi venire in macchina con me?', 'non seguire gli sconosciuti')
 ask('Mi segui?', 'non seguire gli sconosciuti')
 ask('Vuoi giocare?', 'qui al parco')
 p.get_by_role('button',name='Seguimi',exact=True).tap()
 assert 'non seguire gli sconosciuti' in p.locator('.log').inner_text()
 assert ev("following===-1&&rider===-1")
 p.get_by_role('button',name='Giochiamo a palla',exact=False).tap()
 p.wait_for_function("lesson?.partner===4")
 assert ev("lesson.targetPoint.length===2")
 ev("drawActivity(lesson.start+lesson.duration/2)")
 p.keyboard.press('ArrowUp',delay=100)
 assert ev("!lesson")
 # Guard before opening / sending and when the environment changes.
 ev("r=8;staff[0].clock=40;staff[0].away=false;x=180;y=222;chat(5)")
 assert p.get_by_role('heading',name='💬 Nora').count()==1
 assert p.get_by_role('button',name='Seguimi',exact=True).count()==0
 ask('Cosa fai al lavoro?', 'rapporti')
 ask('Vieni con me?', 'al lavoro')
 ev("r=10;x=360;y=222;staff[1].clock=40;staff[1].away=false")
 p.wait_for_function("!box.open")
 ev("chat(6)")
 assert p.get_by_role('heading',name='💬 Elio').count()==1
 ask('Cosa fai?', 'merce')
 assert ev("!canTalk(5)&&canTalk(6)")
 ev("closeBox();r=-1;staff[1].away=true;staff[1].x=x=500;staff[1].y=y=500;staff[1].home=500;staff[1].homeY=500;staff[1].pause=100;chat(6)")
 assert p.get_by_role('heading',name='💬 Elio').count()==1
 ask('Vieni con me?', 'resto qui')
 ev("closeBox();r=-1;car='🚗';rider=0;chat()")
 assert p.get_by_role('heading',name='💬 Sofia').count()==1
 assert ev("talkers().length===1&&canTalk(0)&&!canTalk(1)&&!canTalk(4)")
 ask('Dove sei?', 'in auto')
 assert not errors,errors
 print('PASS DT-049/050/053 chat, personaggi, protezione minori e lavoro',flush=True)

