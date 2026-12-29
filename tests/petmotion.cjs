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
let minutes=[]
for(let kind=0;kind<6;kind++){
 const a={kind,variant:1,id:petId(kind,1),name:'Blu'}
 family=[a];walkingId=a.id;buddy=null
 r=9;x=270;y=420
 const q=homeTrip(a)
 assert(q)
 returning.set(a.id,q)
 let i=0,stripes=0
 while(returning.size&&i++<12000){
  const before=q.p,room=q.room
  travelPets(.04)
  if(q.cross)stripes++
  if(room===q.room)assert(span(before,q.p)<=petPace[kind]*.04+.01)
 }
 assert(!returning.size&&q.room===0&&span(q.p,bedPoint(a))<1,'stallo '+[kind,q.p,q.path[0]])
 assert(kind===4?stripes===0:stripes>0)
 minutes.push(i)
}
assert(minutes[5]>minutes[0]&&minutes[4]<minutes[0])
console.log('PASS 6 rientri, fotogrammi a 25 Hz',minutes)
`)(...Object.values(env))
