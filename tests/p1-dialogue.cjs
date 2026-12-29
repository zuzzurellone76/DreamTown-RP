const assert=require('node:assert/strict')
const vm=require('node:vm'),fs=require('node:fs'),path=require('node:path')
const scope=vm.createContext({})
vm.runInContext(fs.readFileSync(path.join(__dirname,'..','dialoghi.js'),'utf8'),scope)
const respond=vm.runInContext('Dialoghi.respond',scope)
const base={name:'Lino',id:4,child:true,places:Array.from({length:16},(_,i)=>'Luogo '+i),items:[],here:'Parco',coins:250,room:-1}
for(const text of ['Seguimi','Mi segui?','Mi puoi seguire?','Vieni in macchina','Andiamo al cinema','Vieni a casa','Ti chiamo amico, vieni con me?']){
 const r=respond(text,base);assert.match(r.text,/non seguire gli sconosciuti/);assert.equal(r.actions.length,0)
}
assert.match(respond('Giochiamo a palla?',base).text,/qui al parco/)
assert.match(respond('Mi chiamo Luna',base).text,/qui al parco/)
assert.match(respond('Il tuo telefono?',base).text,/dati personali/)
for(const [id,name,job,word] of [[5,'Nora','polizia','rapporti'],[6,'Elio','supermercato','merce']]){
 const c={...base,child:false,id,name,job,working:true}
 assert.match(respond('Cosa fai al lavoro?',c).text,new RegExp(word))
 assert.match(respond('Vieni con me?',c).text,/al lavoro/)
 assert.match(respond('Vieni con me?',{...c,working:false}).text,/resto qui/)
 assert.equal(respond('Seguimi',c).actions.length,0)
}
console.log('PASS dialoghi minori e lavoratori, protezione dati, nessuna azione implicita')
const police={...base,child:false,id:5,name:'Nora',job:'polizia',working:true}
const shop={...base,child:false,id:6,name:'Elio',job:'supermercato',working:true}
for(const [query,re] of [['Pattuglie',/strisce/],['Ho perso il portafoglio',/oggetti smarriti/],['Indagini',/impronte/],['Informazioni sulla città',/Mappa/]])assert.match(respond(query,police).text,re)
for(const [query,re] of [['Prezzi e offerte?',/5 monete/],['Dove trovo il latte?',/fila superiore/],['Quali prodotti avete?',/fragole/],['Carrello e cassa',/Alla cassa/]])assert.match(respond(query,shop).text,re)
assert.match(respond('Vieni con me a cercare indizi?',police).text,/al lavoro/)
assert.match(respond('Dammi il tuo telefono',shop).text,/dati personali/)
console.log('PASS dialoghi professionali ampliati, senza promesse di incarichi non disponibili')
