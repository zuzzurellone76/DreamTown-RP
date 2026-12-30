const fs=require('fs'),assert=require('assert')
const dummy=new Proxy(function(){},{get:(_,key)=>key==='open'?false:dummy,apply:()=>dummy})
const env={assert,console,window:dummy,document:dummy,Path2D:dummy,requestAnimationFrame(){},performance,addEventListener(){},setTimeout(){}}
let script=""
for(const name of ['dialoghi.js','graphics.js','index.html']){
 const source=fs.readFileSync(name,'utf8')
 script+="\n;"+(name.endsWith('html')?source.split('<script>')[1].split('</script>')[0]:source)
}
new Function(...Object.keys(env),script+`
traffic.length=0
r=-1
for(let j=0;j<8;j++)newGuest(j)
assert.equal(new Set(chatNames).size,15)
assert.equal(new Set(guests.map(p=>p.start)).size,8)
assert.equal(new Set(visitorNames).size,203)
assert.equal(visitorNames.length,new Set(visitorNames).size)
assert(visitorNames.every(n=>!chatNames.slice(0,7).includes(n)))
let count=0
for(let j=0;j<8;j++){
 for(const stop of [0,1,2,9,10,12,13,14]){
  const p=guests[j]
  if(stop===p.start)continue
  p.goal=stop
  let reached=false
  for(let n=0;n<6000&&p===guests[j];n++){
   visitTick(p,.05)
   if(span([p.x,p.y],pos(stop))<1)reached=true
  }
  assert(reached&&guests[j]!==p,'itinerario '+j+' '+stop)
  count++
 }
}
placements={0:{name:'Milo',kind:1,variant:0,id:petId(1,0)}}
const q=petOuting(0)
x=1200;y=1100
q.time=76;townPetsTick(.03);assert(q.home)
q.time=23;townPetsTick(.03);assert(!q.home)
q.time=13;townPetsTick(.03);assert(q.play>0)
people[0].room=0;townPetsTick(.03);assert(q.home)
console.log('PASS',count,'itinerari a strade libere, cambio, casa, passeggiata e gioco')
`)(...Object.values(env))
