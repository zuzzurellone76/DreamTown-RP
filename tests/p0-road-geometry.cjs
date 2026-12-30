/*
 * DreamTown P0: regression on the real road definitions and renderer.
 * Run: node tests/p0-road-geometry.cjs [index.html]
 * This models rounded canvas strokes at sample points; not a browser or
 * a substitute for checking crosswalks, trees, labels, touch or screenshots.
 */
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const path=require('node:path');
const html=fs.readFileSync(process.argv[2]||path.join(__dirname,'..','index.html'),'utf8');
const body=html.slice(html.indexOf('const city='),html.indexOf('function atlas()'))+html.slice(html.indexOf('function tile('),html.indexOf('function park('));
assert(body.startsWith('const city='),'Road definitions not found');

class Path {
  constructor(){this.points=[]}
  moveTo(x,y){this.points.push([x,y])}
  lineTo(x,y){this.points.push([x,y])}
}
function segmentDistance(x,y,[ax,ay],[bx,by]){
  const dx=bx-ax,dy=by-ay;
  const t=Math.max(0,Math.min(1,((x-ax)*dx+(y-ay)*dy)/(dx*dx+dy*dy)));
  return Math.hypot(x-ax-t*dx,y-ay-t*dy);
}
class CanvasModel {
  constructor(){this.calls=[];this.stack=[];this.ox=this.oy=0}
  save(){this.stack.push([this.ox,this.oy,this.lineWidth,this.strokeStyle])}
  restore(){[this.ox,this.oy,this.lineWidth,this.strokeStyle]=this.stack.pop()}
  translate(x,y){this.ox+=x;this.oy+=y}
  scale(){} setLineDash(){}
  stroke(path){
    this.calls.push({points:path.points.map(([x,y])=>[x+this.ox,y+this.oy]),width:this.lineWidth,color:this.strokeStyle});
  }
  covers(call,x,y){
    return call.points.slice(1).some((p,i)=>segmentDistance(x,y,call.points[i],p)<=call.width/2);
  }
  sample(x,y){
    const hits=this.calls.filter(c=>this.covers(c,x,y));
    return {asphalt:hits.some(c=>c.width===108),top:hits.at(-1)?.color};
  }
}
const ctx=new CanvasModel();
const scope=vm.createContext({
  Path2D:Path,ctx,
  wrap:(n,p)=>n-Math.floor(n/p)*p,tree(){},round(){},text(){},
  x:0,y:0,car:'',rider:-1,surf:false,heading:0, chatNames:['Sofia','Leo','Mia','Emma'],say(){},
});
vm.runInContext(body,scope);
const ev=s=>vm.runInContext(s,scope);
assert.equal(ev('WIDTH'),4700);
assert.equal(ev('HEIGHT'),4700);
let checked=0,errors=[];
const corners=[
  ['J2–A2',4645,885,4700,0],
  ['C10–C1',1355,4645,0,4700],
  ['J10–A1',4645,4645,4700,4700],
  ['Ingresso bosco',1825,415,0,0],
  ['Incrocio urbano',415,415,0,0],
  ['Bivio F2',2530,885,0,0],
  ['Bivio C6',1355,2575,0,0],
  ['Bivio F6',...ev('corner'),0,0],
  ['Vecchio limite F2',2765,885,0,0],['Vecchio limite C6',1355,2765,0,0],['Vecchio limite F6',2765,2765,0,0],
  ['Anello est',3705,885,0,0],['Anello sud',1355,3705,0,0],['Anello diagonale',3705,3705,0,0],
];
for(const [name,cx,cy,dx,dy] of corners){
  for(const [a,b] of [[cx,cy],[cx-dx,cy-dy]]){
    ctx.calls=[];
    ev('landscape('+[a-190,b-190,a+190,b+190,0].join(',')+')');
    let count=0,bad=0;
    for(let i=-85;i<=85;i+=5)for(let j=-85;j<=85;j+=5){
      const {asphalt,top}=ctx.sample(a+i,b+j);
      if(asphalt){count++;if(!['#536371','#ffefb2'].includes(top))bad++}
    }
    assert(count>100,name+' no road samples');
    checked+=count;
    if(bad)errors.push(name+' ('+a+','+b+'): '+bad+' pixel-log exceptions');
  }
}
assert(!errors.length,errors.join('\n'));
console.log('PASS: '+checked+' interior road samples, all 3 crossings and additional junctions (modelled strokes).');
assert(ev('wood.every(([a,b])=>isWood(Math.floor(a/CELL),Math.floor(b/CELL))&&closestRoad(a,b-30).distance>125)'));
assert(ev('city.length===10&&city.every(row=>row.length===11)&&city.flatMap(row=>row.slice(1)).filter(v=>v!==null).sort((a,b)=>a-b).join()===Array.from({length:18},(_,i)=>i).join()'));
assert.equal(ev('woodByTile.size'),78);
assert(ev('wood.length>592&&woodByTile.size===78&&Array.from(woodByTile.values()).flat().length===wood.length'));
assert(ev(`(()=>{
  for(const [a,b,dx,dy] of [[4680,885,1,0],[20,885,-1,0],[1355,4680,0,1],[1355,20,0,-1]]){
    x=a;y=b;boardCar('🚗',2);
    for(let i=0;i<30;i++)drive(x+dx*4,y+dy*4)
    if(closestRoad(x,y).distance>28.001||rider!==1)return false;
    if((x-a)*dx+(y-b)*dy<100)return false;
  }
  return true;
})()`),'F2/C6 crossing movement failed');
assert(ev(`(()=>{
  for(const route of [[corner,[2765,2765],[4645,4645],[4760,4645]],[[4760,4645],[4645,4645],[2765,2765],corner],[[2530,885],[3705,885],[3705,3705],[1355,3705],[1355,2575]],trail,[...trail].reverse()]){
    [x,y]=route[0];boardCar('🚗',2);[x,y]=route[0];
    for(const [a,b] of route.slice(1)){
      let count=0;
      while(Math.hypot(a-x,b-y)>.01){
        const f=Math.min(1,6/Math.hypot(a-x,b-y));
        drive(x+(a-x)*f,y+(b-y)*f);
        if(++count>1000||closestRoad(x,y).distance>.01)return false;
      }
    }
    if(rider!==1)return false;
  }
  return true;
})()`),'F6 or main trail failed');
console.log('PASS: drive() on 3 crossings and main trail in both directions, passenger maintained; all forest trees checked.');

assert(ev(`(()=>{
 for(const {u,z,dx,dy,len} of segments){
  const n=Math.sqrt(len),nx=-dy/n,ny=dx/n
  for(const k of [.25,.5,.75]){
   const a=u+k*dx,b=z+k*dy
   const pair=[1,-1].map(sign=>roadPosition(a+sign*27*nx,b+sign*27*ny))
   if(Math.hypot(pair[0][0]-pair[1][0],pair[0][1]-pair[1][1])<2*carRadius)return false
   for(const [xx,yy] of pair)if(closestRoad(xx,yy).distance+carRadius>54)return false
  }
 }
 x=200;y=415;drive(x,y+12);if(y!==427)return false
 for(let j=0;j<20;j++)drive(x,y+5)
 return Math.abs(y-443)<.01
})()`),'separazione corsie e limite asfalto')

