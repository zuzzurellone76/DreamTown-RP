let heading=0, stride=0, moving=false;
function round(a,b,w,h,color,radius=5,g=ctx){
 g.fillStyle=color;g.beginPath();g.roundRect(a,b,w,h,radius);g.fill()
}
function oval(a,b,w,h,color){
 ctx.fillStyle=color;ctx.beginPath();ctx.ellipse(a,b,w,h,0,0,Math.PI*2);ctx.fill()
}
function glow(a,b,size){
 let q=ctx.createRadialGradient(a,b,0,a,b,size)
 q.addColorStop(0,'#ffecaa99');q.addColorStop(1,'#ffcf7000')
 oval(a,b,size,size,q)
}
function personSkin(n){return n<0?skin:['#ffd4ac','#b57451','#efb68e','#edc59d','#cb875f','#b66f4c','#f5bd91'][n]}
// Piedi fissi nel mondo, le proporzioni interessano soltanto il disegno.
function npcShape(seed){
 const pick=(k,m=3)=>Math.floor(seed/k)%m
 return {height:pick(1),build:pick(3,4),legs:pick(7),muscle:pick(2),face:pick(5),eyes:pick(4),brows:pick(8),nose:pick(1),ears:pick(6),mouth:pick(9),freckles:pick(1,2),iris:pick(3,4),glasses:seed%5===0?1:0,sleeves:pick(4),bottom:pick(4,2)}
}
function doll(g,n=-1,step=0,pose={}){
 const box=(x,y,w,h,c,r=3)=>round(x,y,w,h,c,r,g)
 let player=n<0,top=player?shirt:['#f770a0','#428bea','#a175ea','#39baad','#f29434','#2863ac','#eeeac7'][n],
 h=player?hair:['#733e25','#382627','#422537','#bb7337','#53332f','#492437','#59322c'][n],
 s=personSkin(n),style=player?cut:[2,0,1,1,0,2,0][n]
 const arrangement=player?(pose.arrangement??profile.arrangement??0):0
 const blush=player?(pose.blush??profile.blush??0):0
 const a=pose.shape||(player?profile.shape:npcShape(11+n*17))
 const wide=[.88,1,1.17,1.09][a.build],tall=[.89,1,1.11][a.height],leg=(a.legs-1)*3
 g.save();g.scale(wide,tall);g.translate(0,-Math.abs(step)*.35)
 g.save();g.scale(1,1+leg/17)
 for(let sign of [-1,1]){
  const x=sign*8-6,b=step*sign,fabric=player?pants:'#405782'
  box(x,-17+b,12,19,a.bottom===0?fabric:s)
  if(a.bottom===2)box(x,-17+b,12,10,fabric,2)
  box(x-1,b-2,14,7,player?shoes:'#fff')
  if(fabric==='#178179'&&a.bottom===2)box(x,-10+b,12,2,'#ffec92')
  if(player&&shoes==='#ffad21')box(x+3,b,6,2,'#fff')
  box(x-1,b+3,14,2,'#c4d6e8')
 }
 g.restore();g.translate(0,-leg)
 for(const sign of [-1,1]){
  const b=step*sign,arm=sign*18-5
  g.save();g.translate(sign*18,-31);g.rotate(-sign*(pose.lift||0));g.translate(-sign*18,31)
  box(arm,-33-b*.7,10,22,s)
  const extra=a.muscle+(a.build===3?1:0)
  if(a.sleeves!==3)box(arm-extra*.5,-36-b*.7,10+extra,[8,12,20][a.sleeves],top)
  g.restore()
 }
 box(-14,-38,28,26,top);box(-14,-16,28,4,'#0002')
 g.textAlign='center';g.textBaseline='middle';g.fillStyle='white';g.font='14px system-ui';if(!pose.back){
  if(top==='#176b95')for(let j=0;j<3;j++)box(-14,-34+j*7,28,3,'#ecfbff',1)
  else if(top==='#bb3154'){g.font='12px system-ui';g.fillText('🍒',0,-25)}
  else{if(top==='#41358b')g.fillStyle='#ffdc63';g.fillText(top==='#41358b'?'★':'♥',0,-25)}
 }
 if(a.bottom===1){
  g.fillStyle=player?pants:'#405782';g.beginPath();g.moveTo(-14,-16);g.lineTo(14,-16);g.lineTo(19,-6);g.lineTo(-19,-6);g.fill()
  if(player&&pants==='#ba4776')for(let j=-14;j<=14;j+=7)box(j-1,-12,3,3,'#ffdbe4',2)
 }
 g.translate(pose.look||0,-36);g.scale(1/Math.sqrt(wide),1/Math.sqrt(tall));g.translate(0,36)
 if(arrangement===1)for(const k of [-1,1]){
  box(k*19-7,-62,14,18,h,7);box(k*17-4,-59,8,4,top)
 }
 box(-18,-67,36,33,h,7)
 if(style&&arrangement!==1)for(let a of [-21,15])box(a,-59,6,style===1?34:16,h)
 const iris=['#382637','#356271','#3d6348','#87512e'][a.iris]
 for(const k of [-1,1])box(k*15-2,-49,4+a.ears,5+a.ears*2,s,3)
 box(-15,-58,30,23,s,[4,9,11][a.face])
 if(a.face===2)box(-13,-49,26,15,s,7)
 box(-15,-61,18,6,h)
 if(arrangement===2||(!arrangement&&style===3))for(let i=-16;i<17;i+=8)box(i-5,-65,11,11,h,6)
 for(const k of [-1,1]){
  g.save();g.translate(k*6,-52);g.rotate(k*(a.brows-1)*.23);box(-3,-2,6,1.5,h);g.restore()
  if(a.eyes===2)box(k*6-2.5,-48,5,1.8,iris)
  else {box(k*6-2,-50,4+a.eyes,5+a.eyes,iris);box(k*6-1,-49.6,1.5,1.6,'white')}
  box(k*10-3,-44,6,blush?4:2,['#ed818177','#ee5285cc','#f48442dd','#c376decc'][blush])
  if(a.freckles)for(let j=0;j<3;j++)box(k*(8+j*2),-45+j%2,1.2,1.2,'#783c36ad')
 }
 if(a.nose)box(-a.nose,-46,a.nose*2,a.nose+1,'#873a343d')
 g.strokeStyle='#974a4d';g.lineWidth=1.5
 if(a.mouth===0){g.beginPath();g.arc(0,-43,3.8,0,Math.PI);g.stroke()}
 else if(a.mouth===1)box(-3,-41,6,1.6,'#974a4d')
 else {box(-3.5,-43,7,5,'#863e47');box(-2.5,-43,5,2,'white')}
 if(a.glasses){
  g.strokeStyle=a.glasses===1?'#293954':'#9e4068';g.lineWidth=1.35
  for(const k of [-1,1]){g.beginPath();g.roundRect(k*6.5-5,-52,10,9,a.glasses===1?5:2);g.stroke()}
  box(-2,-49,4,1.4,g.strokeStyle)
 }
 if(pose.back){
  box(-18,-67,36,style===1&&!arrangement?42:33,h,8)
  for(const k of [-12,-5,2,9])box(k,-62,2,15,'#ffffff22')
 }
 const accessory=player?hat:['🌸','🧢','🦋','🎀'][n]
 if(accessory==='🧢'){
  box(-19,-72,38,14,'#347cd2',7);box(-3,-74,6,3,'#25518d')
  box(-20,-61,33,5,'#204b90');box(-3,-68,6,6,'#ffec93')
 }else if(accessory==='👒'){
  box(-16,-73,32,15,'#ffdc86',7);box(-16,-65,32,5,'#ed6887')
  box(-25,-61,50,5,'#f1bc58');box(10,-66,6,6,'#fff6db')
 }else if(accessory==='🎩'){
  box(-16,-77,32,19,'#252640');box(-16,-66,32,6,'#9762cd')
  box(-23,-61,46,5,'#17192b')
 }else if(accessory==='berretto'){
  box(-19,-73,38,17,'#228790',8);box(-5,-80,10,10,'#fff6dc',5)
  box(-21,-63,42,7,'#68d2c8')
  for(let x=-16;x<=16;x+=4)box(x,-62,1,5,'#309fa1')
 }else if(accessory){g.font='24px system-ui';g.fillText(accessory,0,-68)}
 g.restore()
}
function auto(t,model=car,angle=heading,rolling=moving,reversing=false){
 const i=['🚗','🚙','🚕','🛻'].indexOf(model),paint=['#fa535e','#4685ec','#ffc337','#ee8ac7'][i]
 ctx.save();ctx.rotate(angle)
 round(-24,-38,53,85,'#13213744',14)
 for(let k of [-1,1])for(let a of [-29,13]){
  round(k*24-4,a,9,19,'#19243a',4)
  for(let j=0;j<3;j++)rect(k*24-3,a+2+j*5+(rolling?(reversing?4-t/35%4:t/35%4):0),6,1,'#576578')
 }
 round(-24,-43,48,86,paint,12);round(-21,-40,42,12,'#fff3',7)
 round(-20,-26,40,55,'#1c344f',8);round(-17,-23,34,16,'#92d3e6')
 round(-17,15,34,10,'#6093b8');round(-16,-5,32,18,paint)
 if(i===2){round(-11,-3,22,12,'white',3);text('TAXI',0,3,8,'#25283c')}
 if(i===3)round(-18,10,36,26,'#354558')
 for(let k of [-1,1]){
  round(k*25-4,-15,8,7,paint)
  round(k*14-6,-41,12,7,'#fff8c4')
  round(k*14-6,34,12,6,reversing?'#ffffff':'#ac273e')
  if(dark)glow(k*15,-55,38)
 }
 ctx.restore()
}
function tree(a,b,t,layer=0){
 if(layer!==2){
 oval(a+5,b,25,10,'#1c563735');round(a-5,b-36,10,38,'#855639')
 }
 if(layer===1)return
 a+=Math.sin(t/850+b)*1.6
 oval(a,b-42,28,29,'#29825b');oval(a-5,b-49,23,22,'#54b973');oval(a-12,b-56,11,9,'#89d879')
}
function facade(i,name,t){
 let base=i>=18?cottages[i-18][3][0]:['#fff1dd','#f0c797','#e6f4fb','#ade1ed','#d6e2ea','#f6c4df','#ffdbaa','#ffcadd','#accae1','#c4e7ca','#deebae','#ffdad7','#ded6ff','#c6b7e9','#ffcbde','#ebd2b2','#bbede5','#ffdc9c'][i]
 round(-130,-224,280,217,'#193d5033');round(-140,-235,280,215,base,9)
 round(-145,-240,290,24,'#354961');round(-139,-236,278,7,'#688297')
 if(i>=18||[0,3,7,15,17].includes(i)){
  ctx.fillStyle=i>=18?cottages[i-18][3][1]:i===7?'#bf557a':'#506786';ctx.beginPath();ctx.moveTo(-145,-232);ctx.lineTo(0,-277);ctx.lineTo(145,-232);ctx.fill()
 }
 function windowPane(a,b,w,h){
  round(a,b,w,h,'#fff');round(a+4,b+4,w-8,h-8,'#73b5d2',2)
  ctx.save();ctx.globalAlpha=night;round(a+4,b+4,w-8,h-8,'#ffdb8d',2);ctx.restore()
  rect(a+5,b+5,w-10,7,'#ffffff45');rect(a+w/2-1,b,3,h,'white');rect(a,b+h*.55,w,2,'white');round(a-2,b+h,w+4,4,'#61758666')
 }
 for(let a=-122;a<120;a+=51)windowPane(a,-205,40,67)
 round(-134,-126,268,34,'#30445b');text(name,0,-109)
 for(let k of [-1,1]){
  windowPane(k*89-33,-82,66,50)
  if([5,6,10,11,14].includes(i))for(let j=0;j<7;j++)round(k*89-35+j*10,-91,10,17,j%2?'#fff':'#eb657d',3)
  if(i===4)round(k*48-6,-90,12,71,'white')
 }
 if(i===16){round(-24,-273,48,48,'#138977',10);rect(-5,-266,10,34,'white');rect(-17,-254,34,10,'white')}
 if(i===17)text('🐾',0,-249,25)
 if(i===2){rect(-7,-261,14,36,'#ea5164');rect(-18,-250,36,14,'#ea5164')}
 round(-31,-87,62,68,'#30425a');round(-25,-82,50,59,'#8dc6de');rect(-1,-82,3,59,'white')
 for(let a of [-7,7])round(a-1,-55,3,12,'#fff')
 round(-45,-21,90,8,'#e2edf2');round(-55,-13,110,6,'#bacad4')
 text('▼',0,3+Math.sin(t/320)*3,15)
}

