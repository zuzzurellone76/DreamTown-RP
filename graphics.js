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
function doll(g,n=-1,step=0,pose={}){
 const box=(x,y,w,h,c,r=3)=>round(x,y,w,h,c,r,g)
 let player=n<0,top=player?shirt:['#f770a0','#428bea','#a175ea','#39baad','#f29434','#2863ac','#eeeac7'][n],
 h=player?hair:['#733e25','#382627','#422537','#bb7337','#53332f','#492437','#59322c'][n],
 s=personSkin(n),style=player?cut:[2,0,1,1,0,2,0][n]
 g.save();g.translate(0,-Math.abs(step)*.35)
 for(let sign of [-1,1]){
  let a=sign*8-6,b=step*sign
  box(a,-17+b,12,19,player?pants:'#405782')
  box(a-1,b-2,14,7,'#fff')
  box(a-1,b+3,14,2,'#c4d6e8')
  let arm=sign*18-5
  g.save();g.translate(sign*18,-31);g.rotate(-sign*(pose.lift||0));g.translate(-sign*18,31)
  box(arm,-33-b*.7,10,22,s)
  box(arm,-36-b*.7,10,12,top);g.restore()
 }
 box(-14,-38,28,26,top);box(-14,-16,28,4,'#0002')
 g.textAlign='center';g.textBaseline='middle';g.fillStyle='white';g.font='14px system-ui';g.fillText('♥',0,-25)
 g.translate(pose.look||0,0)
 box(-18,-67,36,33,h,7)
 if(style)for(let a of [-21,15])box(a,-59,6,style===1?34:16,h)
 box(-15,-58,30,23,s,5);box(-15,-61,18,6,h)
 for(let k of [-1,1]){box(k*6-1.6,-50,3.2,5,'#352438');box(k*10-2,-44,5,2,'#ed818177')}
 g.strokeStyle='#974a4d';g.lineWidth=1.6;g.beginPath();g.arc(0,-45,4,0,Math.PI);g.stroke()
 g.font='24px system-ui';if(n<4)g.fillText(player?hat:['🌸','🧢','🦋','🎀','🟠'][n],0,-68);g.restore()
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
 let base=['#fff1dd','#f0c797','#e6f4fb','#ade1ed','#d6e2ea','#f6c4df','#ffdbaa','#ffcadd','#accae1','#c4e7ca','#deebae','#ffdad7','#ded6ff','#c6b7e9','#ffcbde','#ebd2b2','#bbede5','#ffdc9c'][i]
 round(-130,-224,280,217,'#193d5033');round(-140,-235,280,215,base,9)
 round(-145,-240,290,24,'#354961');round(-139,-236,278,7,'#688297')
 if([0,3,7,15,17].includes(i)){
  ctx.fillStyle=i===7?'#bf557a':'#506786';ctx.beginPath();ctx.moveTo(-145,-232);ctx.lineTo(0,-277);ctx.lineTo(145,-232);ctx.fill()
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

