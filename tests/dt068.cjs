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
car='🚗';x=2530;y=885
check(4580,885);check(20,885);check(1355,2550);check(3900,3900)
console.log('PASS DT-068')
`)(...Object.values(env))
