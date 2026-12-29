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
car='🚗'
people.length=staff.length=0
for(const dt of [.04,1/60,1/120])for(const [dx,dy] of [[0,1],[1,0],[0,-1],[-1,0]]){
 const angle=Math.atan2(dx,-dy)
 x=885-26*dy;y=885+26*dx
 const lead={x:x+115*dx,y:y+115*dy,speed:81,angle}
 traffic.splice(0,traffic.length,lead)
 trip={car,path:[[x+1800*dx,y+1800*dy]],velocity:190,wait:0}
 for(let i=0;i<Math.round(10/dt);i++){
  const t=i*dt
  lead.speed=t<3?81:t<6?0:92
  const p=autoStep(285*dt,dt)
  if(p)[x,y]=p
  const distance=gap(x,y,lead)
  assert(distance>=60,'gap '+distance)
  lead.x+=dx*lead.speed*dt;lead.y+=dy*lead.speed*dt
  if(t>2.6&&t<3||t>5.6&&t<6||t>9)assert(Math.abs(trip.velocity-lead.speed)<2,JSON.stringify({dt,t,dx,dy,x,y,distance,s:trip.velocity}))
 }
 traffic.splice(0,1,{x:x+86*dx+52*dy,y:y+86*dy-52*dx,angle:angle+Math.PI,speed:80})
 trip.velocity=200
 autoStep(285*dt,dt)
 assert(trip.velocity>200)
}
console.log('PASS coda, arresto, ripartenza e opposta')
traffic.length=0
x=1329;y=930
circuit(442,442,886,886+602,'🚕',92)
navigateTo(1355,1600)
let sample=[]
for(let i=0;i<130;i++){
 const p=autoStep(11.4,.04)
 if(p)drive(...p)
 trafficTick(.04)
 const q=traffic[0]
 if(i===90)assert(Math.abs(trip.velocity-q.speed)<5)
 assert(gap(x,y,q)>=60)
 if(i>=35&&i<70)sample.push(trip.velocity)
}
assert(sample.every(s=>Math.abs(s-92)<2))
`)(...Object.values(env))
