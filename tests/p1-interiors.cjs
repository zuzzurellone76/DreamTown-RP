/* DT-049/042/047 · modello JS: codice reale, DOM/Canvas minimi. */
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm')
const root=path.join(__dirname,'..'),html=fs.readFileSync(path.join(root,'index.html'),'utf8')
const make=()=>({style:{},classList:{toggle(){}},addEventListener(){},append(){},insertAdjacentHTML(){},getContext(){return {}},innerHTML:'',textContent:'',open:false,close(){this.open=false}})
const els={},clock={now:1000}
class Path{moveTo(){}lineTo(){}}
const scope=vm.createContext({document:{querySelector:s=>els[s]??=make(),createElement:make,addEventListener(){}},window:{addEventListener(){}},requestAnimationFrame(){},Path2D:Path,Math,performance:{now:()=>clock.now},console})
vm.runInContext(fs.readFileSync(path.join(root,'graphics.js'),'utf8'),scope)
vm.runInContext(html.split('<script>').pop().split('</script>')[0],scope)
const ev=s=>vm.runInContext(s,scope)
ev('traffic.length=0')

// All 18 rooms, both door transitions, clear path and obstacle avoidance.
for(let id=0;id<18;id++){
 ev(`r=-1;following=1;[x,y]=pos(${id});Object.assign(people[1],{room:-1,x:x-45,y:y+15});enterBuilding(${id})`)
 assert(ev(`following===1&&r===${id}&&people[1].room===r&&canTalk(1)&&!nearby(1)&&!block(people[1].x,people[1].y)`))
 ev('x=270;y=230')
 for(let j=0;j<180;j++){
  const old=ev('[people[1].x,people[1].y]')
  ev('people[1].walking=false;followStep(.04);companionTick(.04)')
  assert(ev(`!block(people[1].x,people[1].y)&&Math.hypot(people[1].x-${old[0]},people[1].y-${old[1]})<=7.201`))
 }
 assert(ev('Math.hypot(people[1].x-x,people[1].y-y)<=60'), 'distance room '+id)
 // Across obstacle row through side corridor.
 ev('x=450;y=220')
 for(let j=0;j<180;j++)ev('followStep(.04)')
 assert(ev('Math.hypot(people[1].x-x,people[1].y-y)<=60'), 'cross room '+id)
 ev('exitBuilding()')
 assert(ev('r===-1&&following===1&&people[1].room===-1&&!outdoorBlock(people[1].x,people[1].y)&&canTalk(1)'))
}
ev('r=-1;following=0;[x,y]=pos(0);people[0].room=-1;enterBuilding(0);x=270;y=220')
for(let j=0;j<180;j++)ev('followStep(.04)')
ev('following=-1;people[0].wait=0;people[0].roomPath=null;people[0].roomGoal=null;travel(1)')
assert(ev('people[0].room===0&&!canTalk(0)&&!nearby(0)'))
for(let j=0;j<220&&ev('people[0].room>=0');j++)ev('returnFromRoom(people[0],.04)')
assert(ev('people[0].room===-1&&!outdoorBlock(people[0].x,people[0].y)'))
ev('r=-1;following=0;[x,y]=[2100,2460];people[0].x=x;people[0].y=y;resetCompanion()')
for(let j=0;j<9;j++)ev('followStep(.04)')
assert(ev('distanceTo(people[0])>=34&&!outdoorBlock(people[0].x,people[0].y)'))
// Il room dei lavoratori identifica il posto di lavoro, non la stanza
// attuale: durante le uscite devono usare il percorso esterno ordinario.
ev('following=-1;staff[0].away=true;Object.assign(staff[0],{x:180,y:332,home:300,homeY:332,wait:0,path:[[300,332]]});returnStep(.04)')
assert(ev('staff[0].x>180&&staff[0].away'))
console.log('PASS 18 interni, porte, collisioni, chat, rientro autonomo e separazione a terra')

