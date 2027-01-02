// DT-041. Solo fatti di gioco, nessuna rete. Il testo libero resta nella chat di sessione.
const Dialoghi=(()=>{
 const profili=['leggere e dipingere','fare un giro in auto','giocare a palla','provare nuovi vestiti','giocare al parco','aiutare in città','sistemare i prodotti']
 function locale(input,c){
  const t=input.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,' ').trim()
  const has=re=>re.test(t)
  const reply=(text,topic=null)=>({text,topic,actions:[]})
  if(/[@]|https?:|www\.|(?:\d\D*){5}/i.test(input)||has(/\b(indirizzo|telefono|password|cognome|email|cellulare|numero|whatsapp)\b/))
   return reply('Teniamo per noi i dati personali. Possiamo parlare dei luoghi di DreamTown!')
  if(c.residence!==undefined){
   const follow=c.topic==='home'&&/^(e )?(dove|dov e|dove e|dove si trova|in che zona|vicino a cosa|vicino a che cosa|vicino a dove|vicino a quale posto|in quale lotto)$/.test(t)
   const near=t.match(/^(?:(?:abiti|vivi|sei|e|la tua casa e|casa tua e) )?vicino (?:a|al|alla|all|allo|ad) (.+)$/)
   const ask=/^(?:(?:mi dici|posso sapere|sai|e tu|tu) )?(?:(?:dove|in che zona|in quale lotto) (?:abiti|vivi|stai di casa|hai casa)(?: tu)?|(?:dov e|dove e|dove si trova|qual e|quale e) (?:casa tua|la tua casa)|in (?:che|quale) casa (?:abiti|vivi))$/.test(t)
   if(ask||follow||near){
    if(c.child)return reply('Preferisco non dire dove abito. Giochiamo qui al parco?')
    const home=c.residence
    if(!home)return reply('Sono di passaggio, non abito a DreamTown!')
    const sayHome=s=>reply(s,'home')
    const location=p=>{
     const from=/^(Casa|Villa|Scuola|Banca|Boutique|Pizzeria|Polizia|Gelateria|Parrucchiera|Pensione|Spiaggia)/.test(p.name)?'dalla ':
      /^(Ospedale|Hotel)/.test(p.name)?"dall’":p.name==='Cuccioli'?'dal negozio ':'dal '
     const span=p.blocks===1?'un isolato':p.blocks+' isolati'
     return home.name+' si trova nel lotto '+home.lot+', a '+span+' '+from+p.name+'.'
    }
    if(near&&!follow){
     const key=near[1].replace(/^(la |il |l )/,'')
     const p=home.landmarks.find(p=>p.name.toLowerCase()===key)
     if(!p)return sayHome('Non riconosco quel posto. Abito a '+home.name+', lotto '+home.lot+'.')
     return sayHome((p.blocks<=2?'Sì! ':'Non proprio. ')+location(p))
    }
    if(follow||has(/casa tua|tua casa|zona|lotto/))return sayHome(location(home.landmarks[0]))
    return sayHome('Abito a '+home.name+'!')
   }
  }
  // Il bambino può giocare in pubblico, ma non segue né sale in auto.
  if(c.child){
   if(has(/\b(segui|seguimi|seguire|vieni|venire|accompagni|accompagnami|accompagnare|andiamo|auto|macchina|passaggio|casa|hotel|bosco|spiaggia|cinema|pizzeria|gelateria|solo|segreto)\b/))
    return reply('La mia mamma mi ha detto di non seguire gli sconosciuti. Possiamo giocare qui al parco.')
   if(has(/\b(gioca|giocare|giochiamo|palla|amici|amicizia)\b/))
    return reply('Possiamo giocare qui al parco! Scegli Giochiamo a palla.')
  }
  if(c.job){
   if(has(/\b(segui|seguimi|vieni|venire|accompagni|accompagnami|andiamo|auto|macchina|passaggio|giocare|giochiamo)\b/))
    return reply(c.working?'Ora sono al lavoro, magari quando finisco il turno!':'Per ora resto qui, grazie del pensiero!')
   if(c.job==='polizia'){
    if(has(/\b(smarrit[ioae]|pers[ioae]|trovato|ritrovato|oggetti|portafoglio)\b/))
     return reply('Gli oggetti smarriti vanno affidati a un adulto o alla polizia. In centrale puoi archiviare gli indizi.','job-lost')
    if(has(/\b(indagin[ei]|indizi|impronte|mistero|detective)\b/))
     return reply('In centrale trovi la lente per cercare impronte e i documenti per archiviare gli indizi.','job-case')
    if(has(/\b(pattuglia|pattuglie|controlli|sicurezza|traffico|strada|precedenza|semaforo|strisce|attraversare)\b/))
     return reply('La polizia si occupa della sicurezza. Attraversa sulle strisce e aspetta che i veicoli si fermino. Puoi provare la radio in centrale.','job-road')
    if(has(/\b(informazioni|citta|quartiere|mappa|indicazioni)\b/))
     return reply('Apri Mappa per trovare i luoghi di DreamTown. In centrale puoi anche consultare il computer.','job-map')
   }else{
    if(has(/\b(prezzo|prezzi|costa|costano|quanto|sconto|sconti|offerta|offerte|pagare|pago|cassa|carrello)\b/))
     return reply('Al supermercato i prodotti costano 5 monete ciascuno. Controlla il totale nel carrello e scegli Alla cassa quando hai finito. Per ora non ci sono offerte speciali.','job-price')
    if(has(/\b(scaffale|scaffali|dove|trovo|reparto|posizione)\b/)&&has(/\b(mela|mele|frutta|latte|fragola|fragole|cornetti|pane|anguria|prodotti|scaffale|scaffali|reparto)\b/))
     return reply('Mele, cornetti e anguria sono nella fila superiore; latte e fragole in quella inferiore, con il carrello vicino.','job-shelf')
    if(has(/\b(prodotti|merce|spesa|frutta|mele|latte|fragole|anguria|cornetti|pane)\b/))
     return reply('Sugli scaffali trovi mele, cornetti, anguria, latte e fragole. Avvicinati a un prodotto per metterlo nel carrello.','job-stock')
   }
   if(has(/\b(lavoro|lavori|lavorare|mestiere|turno|cosa fai|aiuto|servizio)\b/))
    return reply(c.job==='polizia'?'Mi occupo dei rapporti e della sicurezza del quartiere. Puoi chiedermi di pattuglie, indizi, oggetti smarriti e informazioni.':'Sistemo la merce e aiuto i clienti del supermercato. Puoi chiedermi di prodotti, prezzi, scaffali e cassa.')
  }
  const places=c.places.concat(['Parco','Spiaggia'])
  const aliases=['villa moderna|villa','scuola|squola|scula','ospedale|dottore','casa sul mare','banca|salvadanaio','boutique|vestiti','pizzeria|pizza|piza|pizzza','casa rosa','polizia','cuccioli|animali','supermercato|spesa','gelateria|gelato|gelati|gelatto|gelto','hotel|albergo','cinema|film','parrucchiera|capelli','villa segreta|corona','parco|parko|altalena','spiaggia|spiagia|mare']
  if(c.places.length>=18)aliases.splice(16,0,'veterinario|veterinaria|ambulatorio','pensione animali|pensione')
  if(c.places.length>=22)aliases.splice(18,0,'casa glicine','casa limone','casa felce','casa corallo')
  if(c.places.length>=25)aliases.splice(22,0,'accademia di cucina|accademia','ristorante','caffetteria|pasticceria')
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
  if(has(/\b(dove sei|dove ti trovo)\b/))return reply(c.riding?'Sono in auto con te!':'Sono qui vicino a te: '+c.here+'.')
  if(has(/\b(zaino|inventario)\b/))return reply(c.items.length?'Nel tuo zaino vedo '+c.items.join(' ')+'.':'Il tuo zaino è vuoto.')
  if(has(/\b(cosa ti piace|cosa preferisci|cosa ami)\b/))return reply('Mi piace '+profili[c.id]+'. E a te?')
  // Nessun nome estratto dalla presentazione.
  if(has(/^(?:(?:ciao+|salve|ehi|buongiorno) )?(?:io )?(?:mi chiamo|sono|il mio nome e) (?:la |il )?[a-z]+$/)&&!matches.length&&!has(/\b(in|al|qui|felice|bene|stanco|stanca|pronto|pronta|a|con)\b/))
   return reply(c.child?'Piacere! Sono '+c.name+'. Possiamo giocare qui al parco.':c.job?'Piacere! Sono '+c.name+'.': 'Piacere di conoscerti! Sono '+c.name+'. Ti va di giocare insieme?',c.child||c.job?null:'play')
  const invite=has(/\b(vieni con me|vieni anche tu|mi accompagni|vuoi venire|andiamo insieme|giochiamo insieme|mi segui|vuoi giocare|ti va di giocare|vieni|giochiamo|andiamo)\b/)
  const yes=has(/^(si+|ok|va bene|certo|volentieri)$/)
  const carTalk=has(/\b(auto|macchina|passaggio)\b/)
  if(!matches.length&&!carTalk&&(invite||(last==='play'&&yes))){
   if(c.riding)return reply('Sono già in auto con te! Dove andiamo?','destination')
   if(Number.isInteger(last)&&!c.child&&!c.job)return reply('Vuoi andare qui: '+places[last]+'? Per portarmi in auto scegli Auto e poi '+c.name+'.',last)
   return reply('Volentieri! Dove andiamo?','destination')
  }
  if(last==='destination'&&!matches.length&&!carTalk&&has(/^(si+|ok|dove|non so|decidi tu|scegli tu|dove vuoi andare|come)$/))
   return reply('Che ne dici del Parco? Possiamo scegliere l’altalena!',c.places.length)
  const id=matches[0]?.i??(has(/^(si|ok|va bene|certo|dove|come|e poi|come ci arrivo|cosa facciamo li|ci andiamo|dove si trova)$/)?last:null)
  if(Number.isInteger(id)&&places[id]){
   const place=places[id]
   if(c.places.length>=25&&id>22&&id<=24)return reply(place+' aprirà a breve! Sulla porta trovi la versione prevista.')
   const tips=['accendere la TV','leggere un libro','curare un peluche','prendere la tavola','contare le monete','provare un vestito','preparare una pizza','suonare il piano','cercare indizi','accarezzare un cucciolo','riempire il carrello','scegliere tre gusti','ritirare la chiave','timbrare il biglietto','provare un taglio','cercare la chiave','andare sull’altalena','nuotare']
   if(c.places.length>=18)tips.splice(16,0,'fare una visita al tuo cucciolo','affidare o ritirare il tuo animale')
   if(c.places.length>=22)tips.splice(18,0,...Array(4).fill('suonare il piano'))
   if(c.places.length>=25)tips.splice(22,0,'frequentare un corso di cucina',null,null)
   const route=c.room===id?'Sei già qui!':('Apri Mappa e scegli '+place+'.'+(id<c.places.length?' Poi premi Entra.':''))
   if(last==='destination'&&!has(/\bdove\b/)&&!c.child&&!c.job){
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
  if(has(/^(ciao+|ciaoo|cia|salve|buongiorno|ehi)( sofia| leo| mia| emma| lino| nora| elio)?$/))return reply('Ciao! Sono '+c.name+'. Oggi mi va di '+profili[c.id]+'.')
  return reply('Non ho capito bene. Puoi dirlo con altre parole o indicarmi un posto sulla mappa?')
 }
 // Un futuro adattatore dovrà rispettare questo contratto. Nessuna azione è abilitata.
 return Object.freeze({respond(input,context){
  const result=locale(input,context)
  return {text:result.text,topic:result.topic,actions:[]}
 }})
})()

