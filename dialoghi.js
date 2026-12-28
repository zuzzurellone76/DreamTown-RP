// DT-041. Solo fatti di gioco, nessuna rete. Il testo libero resta nella chat di sessione.
const Dialoghi=(()=>{
 const profili=['leggere e dipingere','fare un giro in auto','giocare a palla','provare nuovi vestiti']
 function locale(input,c){
  const t=input.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,' ').trim()
  const has=re=>re.test(t)
  const reply=(text,topic=null)=>({text,topic,actions:[]})
  if(/[@]|https?:|www\.|(?:\d\D*){5}/i.test(input)||has(/\b(indirizzo|telefono|password|cognome|email|cellulare|numero|whatsapp)\b/))
   return reply('Teniamo per noi i dati personali. Possiamo parlare dei luoghi di DreamTown!')
  const places=c.places.concat(['Parco','Spiaggia'])
  const aliases=['villa moderna|villa','scuola|squola|scula','ospedale|dottore','casa sul mare','banca|salvadanaio','boutique|vestiti','pizzeria|pizza|piza|pizzza','casa rosa','polizia','cuccioli|animali','supermercato|spesa','gelateria|gelato|gelati|gelatto|gelto','hotel|albergo','cinema|film','parrucchiera|capelli','villa segreta|corona','parco|parko|altalena','spiaggia|spiagia|mare']
  const matches=aliases.map((a,i)=>({i,m:t.match(new RegExp('\\b('+a+')\\b'))})).filter(o=>o.m)
  matches.sort((a,b)=>a.m.index-b.m.index||b.m[0].length-a.m[0].length)
  const last=c.topic
  if(has(/\b(no|non|mai|basta|invece)\b/)&&!has(/non so/)){
   const alt=matches.find(o=>o.m.index>t.lastIndexOf(' ma ')+3&&t.includes(' ma '))
   if(alt)return reply('Va bene! Sulla Mappa scegli '+places[alt.i]+'.',alt.i)
   return reply('Va bene, cambiamo idea. Che cosa preferisci fare?')
  }
  if(has(/\b(come ti chiami|chi sei)\b/))return reply('Sono '+c.name+', un personaggio di DreamTown!')
  if(has(/\b(come stai|come va|tutto bene)\b/))return reply('Sto bene, grazie! E tu come stai?')
  if(has(/\b(triste|male|sola|solo triste)\b/))return reply('Mi dispiace. Ti va di raccontarmi come ti senti?')
  if(has(/\b(quanto ho|quante monete|saldo|soldi)\b/))return reply('Hai '+c.coins+' monete nel portafoglio.')
  if(has(/\b(dove sono|dove siamo)\b/))return reply('Ora ti trovi qui: '+c.here+'.')
  if(has(/\b(dove sei|dove ti trovo)\b/))return reply(c.riding?'Sono in auto con te!':'Mi trovi vicino a '+places[c.id]+'.')
  if(has(/\b(zaino|inventario)\b/))return reply(c.items.length?'Nel tuo zaino vedo '+c.items.join(' ')+'.':'Il tuo zaino è vuoto.')
  if(has(/\b(cosa ti piace|cosa preferisci|cosa ami)\b/))return reply('Mi piace '+profili[c.id]+'. E a te?')
  // Nessun nome estratto dalla presentazione.
  if(has(/^(?:(?:ciao+|salve|ehi|buongiorno) )?(?:io )?(?:mi chiamo|sono|il mio nome e) (?:la |il )?[a-z]+$/)&&!matches.length&&!has(/\b(in|al|qui|felice|bene|stanco|stanca|pronto|pronta|a|con)\b/))
   return reply('Piacere di conoscerti! Sono '+c.name+'. Ti va di giocare insieme?','play')
  const invite=has(/\b(vieni con me|vieni anche tu|mi accompagni|vuoi venire|andiamo insieme|giochiamo insieme|mi segui|vuoi giocare|ti va di giocare|vieni|giochiamo|andiamo)\b/)
  const yes=has(/^(si+|ok|va bene|certo|volentieri)$/)
  const carTalk=has(/\b(auto|macchina|passaggio)\b/)
  if(!matches.length&&!carTalk&&(invite||(last==='play'&&yes))){
   if(c.riding)return reply('Sono già in auto con te! Dove andiamo?','destination')
   if(Number.isInteger(last))return reply('Vuoi andare qui: '+places[last]+'? Per portarmi in auto scegli Auto e poi '+c.name+'.',last)
   return reply('Volentieri! Dove andiamo?','destination')
  }
  if(last==='destination'&&!matches.length&&!carTalk&&has(/^(si+|ok|dove|non so|decidi tu|scegli tu|dove vuoi andare|come)$/))
   return reply('Che ne dici del Parco? Possiamo scegliere l’altalena!',16)
  const id=matches[0]?.i??(has(/^(si|ok|va bene|certo|dove|come|e poi|come ci arrivo|cosa facciamo li|ci andiamo|dove si trova)$/)?last:null)
  if(Number.isInteger(id)&&places[id]){
   const place=places[id]
   const tips=['accendere la TV','leggere un libro','curare un peluche','prendere la tavola','contare le monete','provare un vestito','preparare una pizza','suonare il piano','cercare indizi','accarezzare un cucciolo','riempire il carrello','scegliere tre gusti','ritirare la chiave','timbrare il biglietto','provare un taglio','cercare la chiave','andare sull’altalena','nuotare']
   const route=c.room===id?'Sei già qui!':('Apri Mappa e scegli '+place+'.'+(id<16?' Poi premi Entra.':''))
   if(last==='destination'&&!has(/\bdove\b/)){
    const ride=c.riding?'Sono già a bordo!':(c.room>=0?'Esci, poi apri Auto':'Apri Auto')+', scegli un veicolo e poi '+c.name+'.'
    return reply('Bella idea! '+place+'! '+ride,id)
   }
   if(has(/\b(dove|arrivo|raggiungo)\b/))return reply(route,id)
   if(has(/\b(andiamo|vieni|vuoi|facciamo|prendiamo|giochiamo)\b/))return reply('Bella idea! '+route+' Puoi '+tips[id]+'.',id)
   return reply(place+'! Puoi '+tips[id]+'. '+route,id)
  }
  if(has(/\b(auto|macchina|passaggio)\b/))return reply(c.riding?'Sono già a bordo!':c.room>=0?'Prima esci dall’edificio, poi apri Auto.':'Apri Auto, scegli un veicolo e poi il mio nome.')
  if(has(/\b(grazie|grazie mille)\b/))return reply('Prego!',last)
  if(has(/\b(a presto|arrivederci|buonanotte)\b/))return reply('A presto! 👋')
  if(has(/^(ciao+|ciaoo|cia|salve|buongiorno|ehi)( sofia| leo| mia| emma)?$/))return reply('Ciao! Sono '+c.name+'. Oggi mi va di '+profili[c.id]+'.')
  return reply('Non ho capito bene. Puoi dirlo con altre parole o indicarmi un posto sulla mappa?')
 }
 // Un futuro adattatore dovrà rispettare questo contratto. Nessuna azione è abilitata.
 return Object.freeze({respond(input,context){
  const result=locale(input,context)
  return {text:result.text,topic:result.topic,actions:[]}
 }})
})()
