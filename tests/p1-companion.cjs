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
for(let id=0;id<4;id++){
 ev(`r=-1;car='';rider=-1;following=${id};[x,y]=[650,1990];Object.assign(people[${id}],{x:700,y:1990,walking:false});surf=false;resetCompanion();companionTick(.04)`)
 assert(ev('companionSplash(()=>0)'))
 assert.equal(ev('companion.reaction.kind'),'splash')
 ev('companionTick(.5)');assert(ev('companionFx(following)?.kind==="splash"'))
 assert(!ev('companionSplash(()=>0)'))
 ev('companionTick(.04,true)');assert(ev('!companion.reaction'))
 clock.now+=2500
 assert(ev('companionSplash(()=>.999)'))
 assert.equal(ev('companion.reaction.kind'),'avoid')
 const a=ev('people[following].x')
 ev('for(let j=0;j<20;j++){companionTick(.04);followStep(.04)}')
 assert(ev('inBay(people[following].x,people[following].y)'))
 assert(ev('people[following].x')>a)
 ev('surf=true;companionTick(.04);for(let j=0;j<20;j++)followStep(.04)')
 assert(ev('companionSurf(following)&&!companionFx(following)'))
 assert(ev('distanceTo(people[following])>=80'))
 ev('surf=false;for(let j=0;j<30;j++){y+=170/30;companionTick(.04,true);followStep(.04)}for(let j=0;j<20;j++){companionTick(.04);followStep(.04)}')
 assert(ev('!inBay(people[following].x,people[following].y)&&!companionSurf(following)'))
 ev('companionTick(.6);companionTick(.04)')
 assert(ev('companion.gesture&&companion.zone==="beach"'))
 ev('companionTick(.04,true)')
 assert(ev('!companion.gesture&&!companion.reaction'))
}
ev('following=0;x=415;y=410;people[0].x=415;people[0].y=460;resetCompanion()')
for(let j=0;j<90;j++){const pos=ev('[people[0].x,people[0].y]');ev('companionTick(.04);followStep(.04)');assert(ev(`Math.hypot(offset(people[0].x,${pos[0]},WIDTH),offset(people[0].y,${pos[1]},HEIGHT))<=8.601&&!outdoorBlock(people[0].x,people[0].y)`))}
assert(ev('following===0&&closestRoad(people[0].x,people[0].y).distance>=61&&companion.gesture'))
ev('companionTick(.04,true)');assert(ev('!companion.gesture&&!companion.pauseOnCurb&&!companion.curb'))
ev('following=-1;companionTick(.04)');assert(ev('companion===null'))
ev('car="🚗";rider=3;companionTick(.04)');assert(ev('companion.id===3&&companion.zone==="car"'))
ev('rider=-1;companionTick(.04)');assert(ev('companion===null'))
for (const [zone,xy] of [['park',[180,2130]],['grass',[1120,2140]],['wood',[2100,2460]]]){ev(`car='';following=0;[x,y]=${JSON.stringify(xy)};people[0].x=x+25;people[0].y=y;resetCompanion();companionTick(.65)`);assert.equal(ev('companion.zone'),zone);assert(ev('!!companion.gesture'))}
assert(ev('coins===200&&bagItems.length===0'))
console.log('PASS accompagnatori: 4 amici, spruzzi e reazioni, surf con distanza, riva, attesa sicura, interruzione, passeggero, inventario')

