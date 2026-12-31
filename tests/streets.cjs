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
const goals=[...doors.values(),[180,2170],[650,2170],[2530,885],[1355,2575],corner,[3705,3705],[4520,885],[1355,4520],[4520,4520]]
let missing=0,unsafe=0,max=0
for(const f of goals)for(const t of goals){
 const path=footRoute(f,t)
 if(!path)missing++
}
assert.equal(missing,0,'mete a piedi')
car='🚗'
for(const f of goals)for(const t of goals){
 const q=closestRoad(...f)
 x=wrap(q.px+26*Math.cos(q.angle),WIDTH);y=wrap(q.py+26*Math.sin(q.angle),HEIGHT)
 navigateTo(...t)
 if(!trip){missing++;continue}
 let prev=[x,y],bad=false
 for(const p of trip.path){
 const len=span(prev,p),d=direction(prev,p)
 for(let j=0;j<len;j+=10){
 const at=stepAt(prev,d,j),n=closestRoad(...at).distance
 if(n>28.001){if(n>max){max=n;console.log('max',f,t,at,n)}bad=true;break}
 }
 prev=p
 }
 if(bad)unsafe++
}
assert.equal(missing+unsafe,0,'mete in auto e margine asfalto')
for(const [a,b,u,z] of [[911,1190,650,885],[859,1020,1120,1355],[610,911,1120,885],[1150,859,650,885]]){
 x=a;y=b;navigateTo(u,z)
 const [dx,dy]=direction([a,b],trip.path[0])
 const q=closestRoad(a,b)
 assert(Math.abs(dx*(b-q.py)-dy*(a-q.px)-26)<.01,'corsia errata')
}
console.log('PASS '+goals.length**2+' percorsi pedonali, '+goals.length**2+' in auto con campioni asfalto, quattro direzioni B3')
`)(...Object.values(env))
