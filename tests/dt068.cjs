const fs=require('fs'),assert=require('assert')
const dummy=new Proxy(function(){},{get:(_,key)=>key==='open'?false:dummy,apply:()=>dummy})
const env={assert,console,window:dummy,document:dummy,Path2D:dummy,requestAnimationFrame(){},performance,addEventListener(){},setTimeout(){}}
let script=""
for(const name of ['dialoghi.js','graphics.js','index.html']){
 const source=fs.readFileSync(name,'utf8')
 script+="\n;"+(name.endsWith('html')?source.split('<script>')[1].split('</script>')[0]:source)
}
new Function(...Object.keys(env),script+`
box.open=false
traffic.length=0
function check(a,b){
 navigateTo(a,b)
 assert(trip,'no path '+[a,b])
 const goal=trip.path.at(-1)
 for(let i=0;trip&&i<4000;i++){
  const p=autoStep(car?10:5,.04)
  if(!p)continue
  assert(Math.hypot(p[0]-x,p[1]-y)<=10.001)
  x=wrap(p[0],WIDTH);y=wrap(p[1],HEIGHT)
  assert(!outdoorBlock(x,y)&&!inBay(x,y))
  if(car)assert(closestRoad(x,y).distance<=28)
 }
 assert(!trip&&Math.hypot(x-goal[0],y-goal[1])<.11,'miss '+[x,y,goal])
}
for(const [u,z] of doors.values()){check(u,z-110);assert(Math.hypot(x-u,y-z)<.11)}
check(430,2000);check(900,2000);navigateTo(650,2000);assert(!trip)
check(4690,3300);check(20,3300)
navigateTo(800,800);keys.ArrowUp=1;autoStep(5,.04);assert(!trip);stop()
// Un veicolo fermo impedisce il passo. Dopo la sua uscita si riparte.
x=700;y=415
navigateTo(850,415)
traffic.push({x:744,y:415})
assert(!autoStep(5,.04)&&trip&&x===700)
traffic.pop()
assert(autoStep(5,.04)[0]===705)
stop()
car='🚗';rider=1;x=885;y=415
leaveCar()
const passenger=people[1]
assert(passenger.curb)
const [cx,cy]=passenger.curb
const blocker={x:cx,y:cy}
traffic.push(blocker)
const tick=trafficTick
try{
 trafficTick=()=>{}
 for(let i=0;i<60;i++)returnStep(.04)
 assert(passenger.curb&&gap(cx,cy,passenger)>=41&&passenger.wait===null)
 traffic.pop()
 for(let i=0;i<60&&passenger.curb;i++)returnStep(.04)
 assert(!passenger.curb&&passenger.wait>=25&&passenger.wait<=55)
}finally{trafficTick=tick}
car='🚗';x=2530;y=885
check(4580,885);check(20,885);check(1355,2550);check(3900,3900)
console.log('PASS DT-068')
`)(...Object.values(env))
