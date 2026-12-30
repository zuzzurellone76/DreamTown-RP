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
r=0;x=270;y=420
family=[0,4,5].map(kind=>({id:petId(kind,0),name:'Blu',kind,variant:0}))
const moved=new Set()
for(let i=0;i<800;i++){
 petTick(.04)
 for(const a of family){
  const q=resident(a)
  assert(!roomBlock(0,...q.p))
  if(span(q.p,bedPoint(a))>10)moved.add(a.id)
 }
}
assert.equal(moved.size,3)
for(const a of family){
 const p=resident(a).p.slice()
 takeFromVilla(a)
 assert(activePet()===a&&span(buddy.p,p)===0)
 for(let i=0;i<500&&buddy.join;i++)petTick(.04)
 assert(!buddy.join&&family.filter(atVilla).length===2)
}
console.log('PASS villa, tre animali in movimento, arredi e cambio')
`)(...Object.values(env))
