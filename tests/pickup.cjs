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
people.length=staff.length=0
for(const origin of [...doors.values(),[180,310],[1355,1355],[2530,885],[4480,4480],[816,1100],[954,1100]]){
 ;[x,y]=origin;car=''
 approachCar('🚗',0)
 assert(trip?.pickup&&!car&&span(origin,[x,y])===0,'start '+origin)
 const q=trip.pickup
 assert(!clearDrive(q.x,q.y,{x:0,y:0}))
 let frames=0
 while(trip&&frames++<2000){
  const before=[x,y],step=autoStep(5.8,.04)
  if(step)[x,y]=step
  assert(span(before,[x,y])<=5.801)
  if(car)assert(gap(x,y,q)<.1)
 }
 assert(car&&frames>6,'finish '+[origin,x,y,frames])
}
car='';x=180;y=310
approachCar('🚙',0)
keys.ArrowUp=1;autoStep(4,.03)
assert(!car&&!trip&&x===180&&y===310)
console.log('PASS salita a piedi, continuità, prenotazione e interruzione')
`)(...Object.values(env))
