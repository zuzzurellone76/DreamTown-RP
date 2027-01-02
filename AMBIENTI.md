# Interazioni e prove di accettazione

Le righe descrivono obiettivi, anche futuri. Per le verifiche eseguite consulta [TESTS.md](TESTS.md).

| Fase | Ambiente | Prima interazione proposta | Evoluzione proposta | Prova di accettazione |
| --- | --- | --- | --- | --- |
| A1 | Scuola | Si siede, apre il libro, segue le righe e gira pagina. | Scrive, dipinge, ripone il libro nello zaino o lo presta. | Alzandosi interrompe la lettura. Il libro resta in un solo posto. |
| A2 | Villa moderna | Si siede e accende la TV. | Mescola in padella, annaffia, dorme. | La TV cambia stato e il divano si libera. |
| A2 | Casa rosa | Si siede al piano e muove le dita sui tasti. | Abbraccia l’orsetto e si pettina allo specchio. | Suono e mani si fermano insieme. |
| A2 | Casa sul mare | Raccoglie una conchiglia e la porta all’orecchio. | Prende la tavola e surfa in spiaggia. | La conchiglia torna al suo posto o nello zaino. |
| A2 | Hotel | Suona il campanello e ritira la chiave. | Apre la camera e riposa sul letto. | La chiave apre solo la camera assegnata. |
| A3 | Supermercato | Prende una mela e la mette nel carrello. | Sceglie prodotti, li toglie e passa alla cassa. | Una mela rimossa torna sullo scaffale. |
| A3 | Pizzeria | Stende la pasta e aggiunge il pomodoro. | Inforna, serve e condivide le fette. | Ogni fetta servita sparisce dal piatto comune. |
| A3 | Gelateria | Forma una pallina e la posa sul cono. | Combina gusti, decora e assaggia. | Il cono mostra i gusti scelti in ordine. |
| A3 | Boutique | Prova un cappello davanti allo specchio. | Abbina vestiti e scarpe e salva il completo. | Annulla ripristina il look iniziale. |
| A3 | Parrucchiera | Pettina i capelli e lega un fiocco. | Lava, taglia e mostra il risultato allo specchio. | Il nuovo taglio rimane solo dopo conferma. |
| A4 | Ospedale | Appoggia lo stetoscopio sul peluche e ascolta. | Visita un amico consenziente e compila la scheda di gioco. | Il peluche permette di giocare anche da soli. |
| A4 | Cuccioli | Si china e accarezza un cucciolo che reagisce. | Dà da mangiare e porta a passeggio. | Solo l’animale scelto segue il personaggio. |
| A4 | Banca | Conta le monete di gioco e le deposita. | Preleva e apre la cassaforte. | Un doppio tocco produce un solo deposito. |
| A4 | Polizia | Esamina un indizio con la lente. | Annota gli indizi e risolve un mistero via radio. | Esaminare due volte lo stesso indizio non raddoppia il punteggio. |
| A4 | Cinema | Consegna il biglietto, si siede e mangia popcorn. | Avvia una proiezione insieme agli amici. | Uscendo libera il posto senza fermare il film degli altri. |
| A4 | Villa segreta | Gira la chiave e scopre un libro nascosto. | Decifra indizi e trova la corona. | Il premio si ottiene una sola volta. |
| A5 | Esterni e veicoli | Sale in auto, afferra il volante e sterza. | Viaggia con amici e scende vicino agli edifici. | Il cambio di zona mantiene i passeggeri al loro posto. |
| A5 | Parco | Si siede e si dondola sull’altalena. | Gioca a palla con un’amica. | L’altalena si libera quando scende. |
| A5 | Spiaggia | Entra in acqua e nuota. | Usa la tavola della casa sul mare. | Sulla sabbia torna a camminare. |
| A5 | Ogni nuovo ambiente | Definire oggetto, gesto, espressione e suono. | Aggiungere alternative e azioni condivise. | Verificare uso singolo, interruzione, inventario e sincronizzazione. |

## Percorso di prova 1.0.0 · partita singola

- A2 · Villa moderna, prova TV, frigo, doccia e fiori. Casa rosa, usa lo specchio. Casa sul mare, riponi la conchiglia e prendi la tavola. Hotel, ritira la chiave e prova prima la 102, poi la 101. L’apertura trasforma la porta in letto nello stesso ambiente.
- A3 · Al supermercato usa il carrello per togliere prodotti e pagare. Condividi quattro fette in pizzeria. Prepara un cono a tre strati. In boutique salva il completo con il pacchetto. Prova e annulla un taglio dal parrucchiere.
- A4 · Gioca con Sofia o il peluche e compila una scheda. Scegli un cucciolo e deposita 10 monete. Cerca impronte e mappa, poi usa la radio. Timbra il biglietto prima di sederti al cinema. Nella villa segreta segui chiave, diario, gemma e corona.
- A5 · Auto permette di scegliere un passeggero virtuale e scendere. Dalla mappa scegli Parco per altalena e palla, Spiaggia per nuotare. Con la tavola nello zaino usa Surfa in acqua. Mantieni aperta la pagina. Un ricaricamento azzera la partita.

## DT-014 · Bosco e guida · 1.1.0

Mappa 6×6 di 2.820 × 2.820 unità. I 20 lotti della città conservano la posizione. Le colonne E e F e la sesta riga formano 16 lotti boschivi senza edifici. La strada collega il lato est della città alla Riviera. Tre raccordi oltrepassano i bordi in entrambi i sensi.

- Mappa → Bosco F2. Verso destra si arriva alla Banca in A2.
- Mappa → Bosco C6. Verso il basso si raggiunge C1.
- Mappa → Bosco F6. In diagonale verso il basso a destra si raggiunge l’incrocio presso la Villa in A1.
- Auto porta il mezzo sulla strada più vicina e guida lungo la mezzeria. Usa Auto → Scendi per esplorare il verde a piedi. Il punto rosa sulla mappa indica la posizione.

### P0 · 1.1.1 pubblicata, PASS generale

Ripetere le tre diramazioni F2–A2, C6–C1 e F6–A1 nei due sensi su iPhone: a ogni passaggio osservare continuità dell’asfalto, bordo solo esterno, mantenimento del passeggero e discesa. I percorsi, le dimensioni delle auto e la guida a mezzeria sono invariati (upgrade P1). Ripetere A2–A5 secondo il percorso di prova sopra. [Test automatici PASS, versione pubblicata](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52274457811).

### 28/12/2026 · P0 chiuso · 1.1.1

🟢 PASS utente generale sul collaudo proposto della 1.1.1, inclusa la correzione BUG-002 (DT-015). Dispositivo, ascolto e singole prove DT-014/A2–A5 non specificati. Supera le precedenti note di attesa per P0. P1 avviato con DT-041 come prima release intermedia.

### 28/12/2026 · P1 · 1.1.3 · BUG-004 / DT-041 / DT-016 / DT-017

🔴 FAIL 1.1.2 su iPhone, riprodotto in Node. Il saluto ammetteva solo alcuni nomi e l’invito richiedeva una meta. Ora la presentazione riceve un saluto senza memorizzare il nome nel contesto. L’invito generico chiede la destinazione e accetta una risposta breve. Il PNG non segue ancora a piedi. Auto al 49% delle dimensioni originarie, partenza laterale e guida libera entro il margine di sicurezza dell’asfalto.

🟢 [PASS Node e Playwright Chromium](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52296951568) su d988548. Chat touch con pseudonimi, negazioni e inviti, regressione ambienti, joystick simulato con puntatore e tastiera. Separazione geometrica di due ingombri su segmenti e curve, senza traffico reale. Ripristino 2f284a1. 👤 Da confermare su iPhone. Prossimo P1 BUG-003.

### DT-043 · Passaggio sotto le chiome · 28/12/2026

Nel bosco, disegnare prima ombre e tronchi, poi il personaggio a piedi e infine le chiome sovrapposte. Il personaggio deve coprire il tronco e passare sotto il fogliame, senza cambiare percorsi o collisioni. Verificare in F1 su iPhone camminando nei due sensi, anche tra alberi fitti. Controllare che il personaggio torni interamente visibile uscendo dalla chioma e che la posizione resti leggibile. Prova da eseguire.


### 1.1.4 · P1 · 28/12/2026 · BUG-003, DT-042 e DT-043

In Auto si può invitare un amico entro 115 unità. Alla discesa resta vicino al giocatore. In Chat, Seguimi e Aspetta qui controllano un accompagnatore. Il seguito si interrompe alla porta, al viaggio rapido o se si perde il contatto. Posizioni in memoria fino al ricaricamento. Nel bosco e in città il tronco resta dietro al giocatore e la chioma davanti, con trasparenza locale. Nessuna modifica alle collisioni degli alberi. Verificare a piedi in F1 e in uscita dal bosco.


### 1.1.5 · 28/12/2026 · P1 · DT-042 e DT-043

Auto mostra solo gli amici entro 115 unità e Solo io. Dopo 30 secondi di gioco attivo senza seguire né viaggiare, ogni amico torna a piedi al punto iniziale aggirando gli edifici. I menu sospendono il conto. Chiome separate anche davanti alle facciate e allineate ai tronchi fra copie della mappa. Verifica manuale in A1 e al confine F1/F6.


### 1.1.6 · P1 · 28/12/2026 · DT-046 e DT-042

In auto tenere premuto Accelera o Maiusc per aumentare la velocità da 285 a 428 unità/s. A piedi torna Salta. Alla discesa il passeggero cammina verso il marciapiede più vicino (banchina fuori città). Solo dopo l’arrivo attende 40 ± 15 secondi di gioco attivo, estratti a ogni sosta fra 25 e 55 inclusi, poi rientra. Anche la fine del seguito usa il nuovo intervallo. I menu sospendono il tempo. Verifica manuale suggerita all’incrocio presso l’ospedale.


### 1.1.7 · P1 · 28/12/2026 · DT-047 e DT-042

Aspetta qui porta gli amici dalla carreggiata al marciapiede prima della sosta di 25–55 secondi. Gesti casuali durante la sosta e nel tempo libero. Al Parco dei sogni Mia palleggia e un bambino alterna corsa e ballo. In Auto, Fai salire mostra gli amici entro 115 unità se il posto è libero. Fai scendere libera il posto senza far uscire il conducente. Scendi resta disponibile. Il bambino sul prato è una comparsa. I palleggi autonomi si sospendono durante la partita.


### 1.1.8 · P1 · 28/12/2026 · DT-042, DT-047 e DT-048

Mia inizia al Parco dei sogni, poi rientra in zona ospedale. Posizione unica per parco, auto e seguito. Nel parco la distanza di invito di Mia arriva a 230 unità per raggiungere la strada, altrove 115. Nora compila rapporti in Polizia ed Elio sistema la merce al supermercato. Dopo il turno escono e rientrano autonomamente. I quattro amici e i due lavoratori alternano uscite a piedi al parco, alla spiaggia e sul prato in ordine casuale. Turni brevi di gioco, senza orologio reale o salvataggio. I lavoratori sono personaggi di ambiente, i quattro amici restano i passeggeri selezionabili.


### 1.1.9 · P1 · 28/12/2026 · BUG-009

B5 · Baia delle stelle. Ogni personaggio nuota in base alla propria posizione, con bracciate alternate e increspature. Corpo immerso nascosto anche per il giocatore. La tavola resta riservata al giocatore. Ripresa della camminata a riva.

🟢 PASS utente · 28/12/2026 · Nuoto e ritorno a riva alla Baia delle stelle. BUG-009 chiuso nella 1.1.9.


### 1.2.0 · P1 · 28/12/2026 · DT-030/037 e DT-045

Orologio e data locali 1:1, alba e tramonto stagionali indicativi per l’Italia senza geolocalizzazione. Illuminazione graduale, lampioni, finestre e fari. Luci consente Automatica, Giorno e Notte. Dormi modifica la luce nella stanza. Traffico di prova con 3 o 4 veicoli su due circuiti urbani, rallentamento e precedenza agli incroci comuni, controlli di distanza da auto e pedoni. Inversione di emergenza per ostacoli persistenti. Percorsi e velocità semplificati, senza simulazione completa di viabilità o orari di lavoro.


### 1.2.1 · P1 · 28/12/2026 · DT-045 · BUG-010

Le auto automatiche mantengono il senso del circuito. Dopo un blocco prolungato arretrano gradualmente fino a 34 unità, con luci bianche e controllo dello spazio posteriore. In coda e in attesa di precedenza restano ferme. Ripartono in avanti quando il passaggio è libero. Rotazione progressiva in curva. Nessun cambio ai comandi del giocatore. Un ostacolo permanente può mantenere ferma la fila.


### 1.2.2 · P1 · 28/12/2026 · DT-045 · BUG-011

Traffico automatico. Se un ostacolo persiste, la coda arretra a partire dall’ultima auto quando possibile. Dopo la retromarcia la prima valuta un sorpasso con rientro di circa 2,35 s o un’inversione ad arco di circa 1,85 s verso la corsia opposta. Controllo del percorso prima della manovra e della distanza durante il moto. Se manca spazio resta in attesa. Comandi del giocatore invariati.


### 1.2.3 · P1 · 28/12/2026 · DT-045 · BUG-012

Ogni veicolo automatico rivaluta il blocco ogni 10 secondi di immobilità nel gioco attivo. Può ripetere la retromarcia, liberare la precedenza o ripercorrere gradualmente una manovra interrotta. Se non c’è spazio attende. Il traffico anticipa il passo dei pedoni consentendo ai mezzi di allontanarsi.

### DT-055 · Coerenza ambientale e contestuale delle attività · 28/12/2026

Richiesta utente: rendere realistiche le attività nei locali attuali e futuri; raccogliere cocchi all'esterno presso le palme della spiaggia, non dentro la casa sul mare. Integra DT-012/025/027/037/053. Proposta P1 priorità alta: revisione delle interazioni esistenti ambiente per ambiente, correggere posizione e menu degli oggetti, animazioni presso oggetto, disponibilità coerente con stato corrente e inventario; raccolta cocchi presso palme, conchiglie sulla spiaggia, uso degli oggetti raccolti negli interni appropriati. P4/P6/P8/P9 estendere coerenza a cucina, sottostanze, orari, servizi e svago. Conservare funzionalità esistenti ricollocandole senza perdita di progressi. Test prossimità, ambiente, disponibilità, inventario, animazioni, interruzione e regressione touch. Complessità media-alta, costo esterno stimato zero. Requisito richiesto, articolazione proposta; implementazione e collaudo non attestati.

### DT-055 · Approvazione 28/12/2026

Utente approva DT-055 e la revisione di tutti gli ambienti esistenti, uno alla volta, a partire da P1 con priorità alta. Verificare coerenza ambientale, prossimità, orari e stato corrente, inventario, animazioni e continuità delle attività; ricollocare la raccolta dei cocchi presso le palme della spiaggia. Conservare funzionalità e progressi, collaudare ogni ambiente e regressione generale. Applicare gli stessi criteri ai futuri cicli P4/P6/P8/P9. Sviluppo autorizzato; implementazione e collaudo da eseguire. Nessuna spesa autorizzata.


### DT-055 · Realismo grafico di oggetti e avatar · 28/12/2026
Richiesta utente: cappelli realmente visibili sulla testa dell'avatar, scelta fra modelli; letti e altri arredi riconoscibili senza riquadri grafici artificiali. P1 revisione ambienti, priorità alta proposta; integra boutique e personalizzazione, animazioni e interazioni contestuali. Proposta: sagome trasparenti, livelli di disegno coerenti, avatar disteso sul letto, seduto su sedie, accessori indossati durante il movimento; mantenere aree interattive invisibili e feedback discreto. Verificare touch, collisioni, leggibilità e prestazioni. Costo esterno stimato zero; implementazione e collaudo da eseguire.


### DT-055 / Boutique · Abbigliamento modulare · 28/12/2026
Richiesta utente: scelta indipendente di jeans, pantaloni, gonne, magliette a maniche lunghe/corte, senza maniche e con motivi differenti (cuore, altre immagini, tinta unita). Accessori e capi realmente visibili sull'avatar, combinabili liberamente senza vincoli di genere; anteprima allo specchio e persistenza del completo. Proposta: integrare revisione grafica P1 e ampliare catalogo boutique nelle successive evoluzioni, priorità alta proposta, costo esterno stimato zero. Test combinazioni, movimento, animazioni, salvataggio e touch. Implementazione e collaudo da eseguire.


### DT-055 · Guardaroba e completi salvati · 28/12/2026
Utente approva la possibilità di salvare più completi nell'armadio di casa e cambiarsi quando desidera. Integra abbigliamento modulare, boutique, inventario e persistenza P2; proposta di nomi personalizzati e anteprima allo specchio. Priorità alta proposta, revisione grafica P1 e persistenza P2; costo esterno stimato zero. Implementazione e collaudo da eseguire.


### DT-055 · Animazioni parrucchiere · 28/12/2026
Utente approva animazioni di lavaggio, taglio e asciugatura dei capelli presso il parrucchiere. Proposta: poltrona, strumenti visibili, colorazione, specchio, interruzione sicura e conferma del risultato; estendere analogamente al centro estetico previa approvazione. Integra revisione ambienti e persistenza avatar P2; priorità alta proposta, costo esterno stimato zero. Sviluppo e collaudo da eseguire.


## Ambienti futuri · consolidamento 28/12/2026

Concetti approvati, ubicazioni da definire, nessuna realizzazione attestata. DT-014: mappa 10×10 con 64 nuovi lotti prevalentemente liberi, bosco e strade ramificate. DT-035: fermate autobus e salita/discesa sicura. DT-058: scuola guida e prove virtuali. DT-059: aeroporto con check-in, bagagli, imbarco e destinazioni originali. DT-060: centro fotografico e album locale. DT-038: palco per danza, concerti e sfilate. DT-023/034: officina con colori, LED e decorazioni veicoli. DT-021/055: boutique con capi adattabili a ogni corporatura. Definire ogni ambiente e collaudarlo separatamente; conservare lotti esistenti e funzionalità.

### Piscina pubblica — DT-038 (28/12/2026)
Nuovo ambiente richiesto, ubicazione da definire in P9: vasca, scivoli, trampolini, lettini e spogliatoi; nuoto individuale e con PNG consenzienti. Animazioni, collisioni, ingresso/uscita sicuri, interruzione, privacy negli spogliatoi e protezioni DT-050. Test touch e regressione; non ancora realizzato.


### DT-061/062 · Studi creativi e palco · 28/12/2026
Proposta P9: studio musicale con microfono, strumenti, prove e registrazione simulata, palco DT-038 con coreografie e pubblico; studio video con scenografie e riprese esclusivamente virtuali. Personaggi e contenuti originali, nessuna acquisizione di immagini reali o condivisione esterna. Ubicazioni da definire; test animazioni, audio, interruzione, persistenza e touch. Non realizzati.

### 1.2.4 · Chat di prossimità e interazioni PNG

- Esterni: quattro amici, Lino al Parco dei sogni e lavoratori in passeggiata; chat entro 150 unità. Lino gioca a palla in pubblico, rifiuta l'accompagnamento e non compare in Auto.
- Polizia / Supermercato: Nora ed Elio sono interlocutori anche durante il turno; avvicinarsi alla postazione e usare Chat o interazione 💬. Rispondono sul lavoro e rifiutano di seguire il giocatore.
- Auto: unica chat disponibile con il passeggero a bordo. Nessuna chat fra ambienti diversi. Le comparse delle animazioni preesistenti non costituiscono ulteriori interlocutori indipendenti.
- Da completare: surf condiviso, equipaggiamento separato, nuove interazioni sociali e revisione ambienti successivi.


### DT-063 · Villa segreta impossibile · approvata 28/12/2026
Esterno invariato, salone e ambienti interni indipendenti dalla superficie esterna; corridoio infinito, portali, antigravità, laboratorio del tempo, foresta interna, città sommersa e mondi originali da sviluppare progressivamente P6/P9 dopo predisposizione P2. Conservare chiave, diario, gemma e corona con premio unico; diario esploratore proposto. Uscita sempre disponibile, ritorno alla porta corretta, nessuna perdita di progressi. Test transizioni, enigmi, salvataggi, collisioni e prestazioni touch. Non ancora realizzata.


### Approvazioni ambienti e interazioni · 28/12/2026
🔵 Approvati DT-061/062 studi musicali/video e palco, DT-038 piscina con scivoli, trampolini e spogliatoi, DT-041/054 amicizie e inviti autonomi, DT-063 diario esploratore nella villa e mondi, DT-024/036 accessori e cura animali a casa e fuori, DT-021/055 corporatura e abiti adattabili, DT-023/034 personalizzazione veicoli in officina. Fasi e criteri secondo IDEAS.md e ROADMAP.md. Ubicazioni da definire; nessuna realizzazione o collaudo attestato.


### DT-064 · Servizi di emergenza (proposta)
Polizia e ospedale come basi operative; caserma pompieri da collocare. Pattuglie, ambulanze e mezzi pompieri con partenze/rientri, interventi animati in città e trasporto simulato quando pertinente. Eventi non traumatici, esito positivo, precedenze e percorsi sicuri. P3/P5/P8; ubicazione caserma da definire, nessuna realizzazione attestata.


### DT-064 · Approvazione 28/12/2026
🔵 Utente approva lo sviluppo delle emergenze cittadine simulate secondo pianificazione: P3 viabilità e precedenze, P5 professioni e interventi giocabili, P8 eventi occasionali e squadre autonome di polizia, ambulanza e pompieri. Priorità alta. Confermati tutti i requisiti registrati, inclusi esiti positivi, assenza di contenuti traumatici, nessuna ricompensa per provocare incidenti, partenza/intervento/rientro coerenti. Ubicazione caserma da definire. Costo esterno stimato zero; nessuna spesa autorizzata. Sviluppo autorizzato, implementazione e collaudo ancora da effettuare.


### DT-065 · Baia delle stelle B5 — proposta 29/12/2026
In acqua: joystick direzionale, Nuota e Schizza; su tavola Surfa; a terra Salta. In spiaggia: paletta/secchiello con castello di sabbia progressivo anche condiviso, pallavolo/racchettoni, raccolta conchiglie e cocchi presso palme, piccoli tesori nella sabbia, riposo su asciugamano, lettura, picnic e merenda; in acqua giochi di spruzzi, gare amichevoli, materassini e surf condiviso. Oggetti e animazioni contestuali, consenso dei PNG, interruzione e rientro sicuro. Rispettare ingombri, progressi e protezione minori. P1 prime attività e comandi, P8/P9 estensioni. Proposta da approvare, non implementata.

### Dialoghi dei lavoratori · DT-041/053 — proposta 29/12/2026
Ampliare temi di Polizia (pattuglie, informazioni città, oggetti smarriti, indagini) e Supermercato (prodotti, prezzi, posizione, offerte); in futuri ruoli già previsti aggiungere Ospedale (visite/assistenza simulata), Pizzeria (ordini, ingredienti, consegne). Non promettere azioni non implementate. Collegare richiesta di aiuto a incarichi P5. Proposta da approvare.


### DT-065 · Baia delle stelle B5 · approvazione 29/12/2026
🔵 Pacchetto approvato integralmente, incluso ampliamento dialoghi lavoratori DT-041/053. P1/P5/P8/P9 secondo roadmap, sviluppo e collaudo da eseguire.

### DT-066 · Bosco · proposta 29/12/2026
Lotti boschivi con sentieri, radure e punti di raccolta: funghi immaginari e fiori, pigne/foglie, osservazione fauna e tracce, foto, tesori naturali e diario, picnic/campeggio, raccolta rifiuti e salvaguardia dell'ambiente. Oggetti raccoglibili visibili, cestino e zaino, animazioni, ricrescita stagionale, rispetto animali, attività condivise su consenso. Nessuna identificazione/consumo di funghi selvatici reali. P9 dopo mappa DT-014 e persistenza P2, nuove estensioni da approvare.


### DT-066 · Bosco: risorse dinamiche · 29/12/2026
🔵 Proposta del bosco approvata; piccoli gruppi di funghi immaginari, fiori, pigne e altre risorse in punti casuali idonei (mai su strade o ostacoli). La raccolta animata rimuove ogni elemento e lo trasferisce nello zaino/cestino una sola volta; gruppo esaurito invisibile, ricomparsa differita in punti idonei anche differenti, con stato persistente. Stagionalità, rarità e intervalli da calibrare, nessuna identificazione/consumo di funghi reali. Implementazione e collaudo P9, preceduti dai sistemi P2/P3.


### DT-025/031/066 · Cucina, dispensa e mercato · proposta 29/12/2026
Cucine delle abitazioni: ricettario, frigorifero/dispensa, ingredienti visibili, lavaggio/taglio/miscelazione/cottura/impiattamento e porzioni da condividere. Supermercato/mercato: acquistare ingredienti e vendere risorse naturali ammesse con quantità/prezzi virtuali. Bosco/spiaggia: raccolta dinamica; casa/picnic: consumare pietanze o decorare con fiori; Pizzeria/scuola: apprendimento e professione cuoco. Solo ingredienti virtuali abilitati alle ricette, risorse non alimentari per decorazioni o commercio; evitare indicazioni su funghi selvatici reali. P2/P4/P5/P8/P9 secondo roadmap, proposta da approvare.


### DT-067 · Bosco, cucina, ospedale · proposta 29/12/2026
Bosco: varianti immaginarie raccoglibili, visivamente distinte soltanto nel gioco. Cucina: ingrediente non idoneo genera piatto non vendibile/condivisibile; eventuale consumo provoca malessere simulato. Ospedale: ambulanza, arrivo, valutazione e cure generiche animate, completa ripresa e dialogo educativo del medico; niente procedure cliniche dettagliate, niente ricompense per provocare malessere. Proposta P9 dopo P4/P8. Sviluppo da approvare.


### DT-050/067 · Educazione contestuale in tutti gli ambienti · proposta 29/12/2026
DT-067 approvata. Estensioni proposte: strada (attraversamenti e precedenze), spiaggia/piscina (aree sicure e bagnino), cucina (igiene e preparazione), casa (riordino e uso responsabile), negozi (budget), scuola (feedback su errori), animali (cura e rispetto), bosco/parchi (riciclo e tutela della natura), città (cortesia, oggetti smarriti, privacy). Feedback contestuale non invasivo, conseguenze reversibili e possibilità di rimediare, protezioni preventive per rischi gravi e nessun premio per incidenti. Da approvare e sviluppare secondo roadmap.


### DT-050 · Approvazione 29/12/2026
🔵 Approvate le estensioni educative contestuali in tutti gli ambienti, incluso diario delle esperienze. Implementazione e collaudo da eseguire nei cicli pertinenti.


### DT-025/031/066 · Approvazione 29/12/2026
🔵 Approvate le interazioni di cucina, dispensa, mercato, apprendimento delle ricette e vendita dei prodotti naturali ammessi, con collegamento ai lotti di raccolta, casa, picnic, scuola e attività professionali. Implementazione e collaudo nei rispettivi cicli; coerenza con DT-050/067.

### B5 · Casa sul mare · Polizia · Supermercato — 1.2.5 candidata
🧪 Nella Baia delle stelle joystick e Nuota/Schizza (tavola: Cavalca), castello con tre fasi visibili, secchiello e paletta animati, palla scambiata con un amico vicino e disponibile, risorse visibili rimosse e trasferite allo zaino al termine dell'animazione. Il movimento interrompe l'azione; gli amici tornano alle routine. In casa sul mare il cocco non viene raccolto: palma da annaffiare e tavola da riporre. Dialoghi lavoratori per pattuglie, indizi, oggetti smarriti, città, prodotti, prezzi, scaffali e cassa; nessun servizio fittizio dichiarato attivo. Stato di sessione, salvataggi P2. Verifica automatica in corso.

🟢 1.2.5: PASS automatico Chromium (Baia delle stelle, Casa sul mare, Polizia e Supermercato) e regressione completa. Corretto BUG-013 nei trasferimenti dei PNG; collaudo iPhone reale da svolgere.


### Accompagnatori · DT-049/042/047 · proposta 29/12/2026
Baia delle stelle: amico al seguito nuota, reagisce a Schizza giocando oppure prendendo distanza, surfa sulla propria tavola e torna a riva. Strada: brevi gesti di attesa (saluto, guardarsi intorno, fischietto discreto) e attesa prolungata al marciapiede; parco/aree verdi/spiaggia: attività e reazioni pertinenti, senza copia meccanica, interazioni con consenso e ripresa del seguito al movimento. Da estendere agli ambienti futuri nei cicli P8/P9. Test mobile e regressione, proposta da approvare.


🔵 29/12/2026: approvazione DT-049/042/047 e sviluppo secondo P1/P2/P8/P9; collaudo da eseguire.

### Accompagnatori · 1.2.6 candidata
🧪 Baia delle stelle: splash di risposta o allontanamento breve, tavola propria con colore individuale e distanza, nuoto e ritorno a terra. Strada: brevi gesti e marciapiede durante l'attesa; fischio non musicale discreto e non ripetitivo (audio già attivo). Parco/prati/bosco/spiaggia: gesti e oggetti virtuali di svago (palla, libro, fiore, conchiglia; nessuna raccolta reale nell'inventario), osservazione e partecipazione esplicita ad attività disponibili. Auto: sguardi, saluti e commenti del passeggero. Interruzioni coerenti con movimento, percorso e modalità. Interazioni negli interni rinviate al motore ambienti/porte P2 e attività successive. Test in corso.

🟢 1.2.6: PASS automatico Chromium (Baia delle stelle, strade, parco, prato, bosco e auto) e regressione completa. Attività interne rinviate ai cicli pertinenti; collaudo utente iPhone e ascolto da effettuare.

### 29/12/2026 · DT-042/049 · Accompagnatori negli interni esistenti
Richiesta utente: mantenere il seguito al passaggio delle porte, nelle 16 stanze esistenti e all'uscita, con gestione chat e attesa individuale. Priorità alta P1; gli ampliamenti strutturali interni restano P2. A B5 correggere il doppio disegno delle braccia durante surf (BUG-014); su tutta la mappa correggere la profondità dei personaggi (BUG-015). Collaudo da effettuare.

### 1.2.7 · Collaudi P1
🟢 B5: surf con un'unica coppia di braccia, tavole e altre attività preservate. Tutti gli ambienti: profondità dei personaggi secondo piedi e separazione a distanza ravvicinata. Tutte le 16 stanze esistenti: amico segue all'ingresso/uscita, si muove fra gli arredi, chat e attesa funzionanti, rientra autonomamente. [CI PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52504322944); prova iPhone aperta. Nessuna nuova stanza o attività aggiunta.


### DT-068 · Approvazione 29/12/2026
🔵 Utente approva sviluppo e pianificazione della navigazione intelligente. Priorità alta. P1 tocco/click su mondo libero, percorso praticabile più breve, ostacoli e annullamento immediato tramite joystick; P2 transizioni reali tra ambienti e porte; P3 itinerari con mezzi disponibili, salita/discesa, parcheggi, corsie e precedenze; P8 integrazione completa accompagnatori consenzienti e routine PNG. I collegamenti e le destinazioni auto devono produrre tragitti reali, non salti istantanei. P9 teletrasporto sbloccabile con animazioni originali, distinto dalla navigazione ordinaria, dettagli e accessi da definire. Confermati criteri di test e dipendenze in IDEAS.md; costi esterni stimati zero, nessuna spesa autorizzata. Sviluppo autorizzato, non ancora implementato né collaudato.

### DT-049/042/047 · Animazioni partecipative negli interni · proposta 29/12/2026
Proposta da approvare: matrice ambiente × attività × ruoli compatibili, con almeno due alternative pertinenti ove sensato, oggetti virtuali e postazioni separate. Ogni riga è un obiettivo di sviluppo, non una funzionalità già disponibile; usare gli oggetti effettivamente presenti, posticipare nuove strutture alle fasi competenti.

| Ambiente | Esempi di azioni dell'accompagnatore |
| --- | --- |
| Villa moderna | Prepara piatti simbolici, porge ingredienti, apparecchia, mescola, mangia insieme, legge o guarda TV; aspetta con discrezione per doccia/riposo. |
| Casa rosa | Suona esercizi musicali originali senza riprodurre musica protetta, disegna, riordina/gioca con peluche, si siede, conversa. |
| Casa sul mare | Prepara una bibita, sistema l'attrezzatura virtuale, osserva conchiglie, si rilassa, propone spiaggia. |
| Scuola | Legge, scrive, disegna, consulta il mappamondo, studia insieme; non risponde al test al posto del giocatore. |
| Ospedale | Attende nell'area consentita, legge, incoraggia, accompagna e rispetta la privacy; non effettua cure. |
| Banca | Attende il turno, consulta informazioni pubbliche, simula di compilare un modulo proprio; nessun accesso al saldo del giocatore. |
| Boutique | Sfoglia abiti, prova accessori propri dove consentito, dà un parere, aspetta il turno. |
| Pizzeria | Aiuta con ingredienti virtuali, apparecchia, mangia insieme, aspetta l'ordinazione; nessuna duplicazione di pasti. |
| Polizia | Guarda il materiale informativo, conversa, attende il personale; niente accessi riservati o uso di equipaggiamento professionale. |
| Cuccioli | Accarezza o gioca con animali disponibili, osserva, aiuta a preparare accessori con consenso. |
| Supermercato | Osserva gli scaffali, porta il proprio cestino virtuale, suggerisce un prodotto, aiuta/attende alla cassa senza acquisti impliciti. |
| Gelateria | Sceglie un gusto, assaggia gelato virtuale proprio, conversa, aspetta il turno. |
| Hotel | Si siede nella hall, legge, aspetta al banco o esplora gli spazi consentiti, rispetta le camere private. |
| Cinema | Si siede in posto libero, guarda il film, mangia popcorn virtuali, ride/applaude se appropriato. |
| Parrucchiera | Sfoglia stili, suggerisce accessori, si osserva allo specchio, aspetta il turno. |
| Villa segreta | Legge indizi, osserva reperti, collabora alle prove consentite senza sbloccare enigmi al posto del giocatore. |

P1 pilot villa/scuola e poi revisione DT-055 una location alla volta. P2/P4/P5/P7/P8/P9 estensioni coerenti con gli oggetti, le postazioni e le meccaniche effettivamente disponibili. Collaudi automatici e utente per ogni ambiente prima del successivo.

### 29/12/2026 · DT-014 e DT-049/042/047 – Priorità approvata
🔴 Anticipato l'ampliamento a 10×10: conservare tutti i 36 lotti esistenti, 64 nuovi prevalentemente liberi, estendere bosco, sentieri/strade e raccordi accessibili, adeguare atlante e bordi. Le nuove location restano soggette alla roadmap; nessuna edificazione automatica. Prima implementare e collaudare la mappa, poi realizzare il motore e le animazioni partecipative degli accompagnatori: 🔵 approvata l'intera matrice dei 16 interni qui sopra, con test e dipendenze già definite. Versione online invariata.

### 29/12/2026 · DT-014 · 1.3.0 candidata
Griglia 10×10 (100 lotti, 64 aggiunti senza edifici), coordinate dei 36 lotti e dei 16 edifici mantenute. Raccordi F2–A2, C6–C1 e F6–A1 conservati e prolungati fino a J2, C10 e J10; nuovo anello boschivo tra il raccordo est, il diagonale e quello sud. Atlante ridimensionato e coordinate dei lotti visibili; rendering degli alberi indicizzato per lotto. Modalità singola, scorciatoie della mappa esistenti, traffico urbano e interazioni mantenuti. DT-068 (navigazione fisica automatica) separata. Nessun servizio o costo esterno. Il nuovo tracciato è una scelta tecnica reversibile. I tre accessi storici restano percorribili; per tornare alla città sui bordi nuovi proseguire fino a J2→A2, C10→C1 o J10→A1. Nuovi accessi dell'atlante I9, J2, C10, J10. Nessun nuovo interno.

🟢 [Collaudo automatico GitHub Actions](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52516232145) completato con successo sulla candidata `504d93c9fd0e63284b25608d56a261a542679f26`: codice e test immutati nel successivo aggiornamento documentale. Collaudo utente non ancora eseguito; deploy da verificare.

### 29/12/2026 · DT-014 · pubblicazione 1.3.0 e patch grafica 1.3.1
🚀 1.3.0 pubblicata (merge `72a7f4b9176ce0c876acc39fdefc280cf127d4fb`, [deploy Pages PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52516562264)). Verifica online in Chrome: avvio, titolo, atlante 100 lotti e accesso J10 con raccordo A1 funzionanti. Nel controllo visivo rilevate quattro etichette duplicate sovrapposte ai codici dei lotti. La candidata 1.3.1 elimina queste scritte ridondanti, mantenendo la legenda dei tre raccordi. Nessun cambiamento a mappa, traffico, collisioni o gioco. Regressione automatica della patch superata; collaudo utente iPhone e prestazioni su dispositivo reale non eseguiti.

🟢 [1.3.1: PASS completo Node e Chromium](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52516957663) sul commit `347029025db4dcfcebe625484c1843d5910f262f`: raster, geometria, 100 lotti, 16 edifici, atlante, raccordi da tastiera, touch, spiaggia, interni, accompagnatori, chat e regressione. Deploy da verificare. Ripristino: 1.3.0 `72a7f4b9176ce0c876acc39fdefc280cf127d4fb`; 1.2.7 `822a4ad64e6e18f2d3efd944167bd8982e30e843`.

### 29/12/2026 · DT-014 · pubblicazione definitiva 1.3.1
🚀 Pubblicata su main, merge `9c74186a3cf671d0e8f38d890af574df85b2c3e3`, [deploy GitHub Pages PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52517258767). Verifica Chrome desktop online: titolo e avvio 1.3.1, apertura menu Mappa, 100 lotti, 16 pulsanti edificio, nuovi accessi e legenda J2↔A2, C10↔C1, J10↔A1; controllo visivo della correzione delle sovrapposizioni delle etichette superato. [Gioco](https://zuzzurellone76.github.io/DreamTown-RP/?v=1.3.1). 👤 Collaudo utente mirato ancora aperto: guida sui tre raccordi nei due sensi, esplorazione nuovo bosco, fluidità su iPhone reale (FPS non misurati), attività e accompagnatori. Prossimo sviluppo DT-068 secondo roadmap P1. Nessuna spesa, multiplayer invariato.

### 29/12/2026 · DT-014 PASS utente e ampliamenti DT-068/069/040/033

🔵 Estensione DT-014/015 (P1 dopo o insieme a DT-068, alta): fuori dal nucleo urbano sostituire i lunghi rettilinei e gli angoli a squadra con tracciati dolci e curve come il bosco originario, conservando tutti gli accessi, i tre raccordi J2–A2, C10–C1, J10–A1 e i 16 edifici, due corsie, collisioni, percorsi e prestazioni. Viabilità urbana squadrata invariata; prevedere l'urbanizzazione graduale in base allo sviluppo lotti, senza rettificare indiscriminatamente il bosco. Ricalcolo su unica geometria disegno/guida/atlante/pathfinding.

🔵 DT-069 — Fattorie e campagna: richiesta di popolare l'area campestre lontana dal centro con fattorie originali, raggiungibili tramite strade curve; P1/P3 collocazione esterna e accessi, senza saturare i lotti. Proposta tecnica (non vincolante): due fattorie pilota nella zona interna sud-est/campagna, ad esempio G8 e H7 se compatibili con percorsi e distanza reale anche attraverso i bordi; posizione e quantità da verificare in sviluppo. Campi, fienile/stalla, recinti e abitazione del contadino come scenografia iniziale; attività di orto e raccolta (DT-025/027/066), allevamento (DT-036), professione e vendita (P4/P5), cura animali (P7) e interazioni complete P9 da pianificare senza introdurre nuove meccaniche non approvate. Complessità media per esterni, alta per simulazione; costo esterno stimato zero.

🔵 DT-040/026/033 — assegnare una residenza effettiva unica a ogni personaggio singolo o a ogni nucleo familiare, senza duplicare case per membri della stessa famiglia. P1/P3 mappa: preservare le abitazioni e gli edifici esistenti, aggiungere case distanziate presso lotti raggiungibili (anche con parcheggi DT-018), distinguere assegnazioni di prova e residenze, roster dei PNG residenti senza contare presenze temporanee come nuovi nuclei. P2 modello dati ID personaggio/nucleo, casa principale e lotto; P6/P8 gestione, routine casa-lavoro e trasferimenti persistenti. Complessità medio-alta, costo esterno stimato zero.

🔵 DT-033 — estensione approvata come obiettivo, P2 schema proprietà/lotto e P6 attuazione: acquisto con monete virtuali di lotti edificabili liberi, costruzione/modifica di abitazione e trasferimento della residenza principale, senza confondere proprietà aggiuntive e casa principale; controllo occupazione, confini, accesso strada, saldo sufficiente, conferma/annulla e persistenza atomica. Proposta: selezionare lotto da atlante, visualizzare stato (libero/occupato/non edificabile), prezzo, anteprima casa e trasferimento; vecchia proprietà resta di proprietà salvo vendita separata. Prezzi, regole edificabili, numero di case, vincoli e design editor da definire prima di implementare l'economia. Nessun costo reale, nessuna cancellazione automatica delle abitazioni esistenti.

Atlante: 🔵 DT-068 (P1, prossima release, priorità alta): integrare direttamente nel prossimo aggiornamento il tap/click su qualunque punto/lotto dell'atlante 10×10, traducendo le coordinate scalate del canvas nel mondo. Selezionare destinazione, chiudere mappa, avviare tragitto fisico più breve praticabile con indicatore e annullamento immediato tramite joystick/tastiera; se edificio, raggiungere ingresso, se auto, destinazione su carreggiata o punto di sosta raggiungibile. Evitare acqua/ostacoli, gestire raccordi toroidali e zoom/dimensioni touch; destinazioni impossibili segnalate senza teletrasporto. Mantenere anche click sul mondo e pulsanti esistenti, integrando questi ultimi nel motore secondo le fasi già approvate. Accompagnatori e mezzi coerenti con disponibilità e fasi DT-068.


## 29/12/2026 · Priorità primaria gruppo PET · DT-020/024/036
🔵 L'utente richiede di anticipare e sviluppare congiuntamente tutti gli aspetti della gestione pet già approvati. Priorità 🔴 primaria, ciclo PET unitario anticipato rispetto a P7: avviare alla prima finestra utile dopo il lavoro già in corso su navigazione/viabilità DT-068 e mappa, senza interrompere un rilascio o saltare prerequisiti indispensabili. Non attendere il completamento integrale di P2–P6: anticipare nel ciclo PET le sole dipendenze necessarie (ID individuali, persistenza versionata e migrazione, inventario, monete virtuali, capacità abitativa, navigazione e interazioni, servizi e qualifiche pertinenti). Conservare il resto della roadmap e riallineare P7 per evitare duplicazioni. Sequenza tecnica interna: (1) adozione presso Cuccioli, specie e identità individuali, capacità per spazio, dati e salvataggi; (2) bisogni, alimentazione, acqua, igiene, riposo, felicità, salute e cure reversibili, accessori domestici/portatili; (3) guinzaglio, libero, richiamo, attesa, movimento sicuro e animazioni specifiche; (4) addestramento positivo, giochi, crescita, riproduzione, gare; (5) veterinario, pensione, pet sitter e professioni correlate già approvate. Sviluppare come sistema integrato con collaudi intermedi, un ambiente alla volta, regressione generale e pubblicazione autorizzata solo dopo test. Nessun peggioramento irreversibile durante assenza, nessuna morte, nessuna spesa reale. Razze/personalizzazione, cataloghi, capacità, prezzi, eventuale maneggio e ulteriori specie/servizi non ancora approvati: dettagli da definire, non estendere automaticamente il perimetro. Coordinare fattorie DT-069 senza confondere animali domestici e allevamento. Test adozione, saldo, inventario, bisogni, cure, animazioni, percorsi, richiamo, capacità, crescita, custodia, migrazione, riapertura e touch. Complessità alta; costo esterno stimato zero. Aggiornamento di pianificazione, nessuna implementazione o test eseguito.


### 29/12/2026 · DT-068 P1 · 1.3.2

In esterno, tocca lo scenario o un punto dell’atlante per partire. La linea tratteggiata indica il tragitto e il cerchio rosa la meta. Un altro tocco cambia destinazione. Joystick, frecce o apertura di un menu interrompono il viaggio. A piedi si raggiunge la porta se si seleziona un edificio. In auto il punto viene proiettato sulla strada. Il traffico può interrompere il tragitto dopo 12 secondi di blocco.

Ricerca A* su griglia periodica a 8 direzioni con semplificazione dei segmenti. La lunghezza è approssimata. Restano le collisioni del gioco, gli alberi scenici, il seguito esistente e i pulsanti di viaggio rapido precedenti. Per partire occorre essere fuori e sulla terraferma. Transizioni interne, conversione delle scorciatoie, gestione completa dei mezzi e dei compagni nelle fasi successive. Segue la priorità PET come da aggiornamento della roadmap. Ripristino della 1.3.1 da ff1c624c067f3dca1e1e167940ecba00a3dfcc2f.

🟢 PASS automatico locale. Verifica online e collaudo utente aperti.


### 29/12/2026 · DT-068 · BUG-016 · 1.3.3
Riscontro utente 1.3.2 su iPhone positivo sulla navigazione, FAIL sui pulsanti delle destinazioni. I 16 edifici, le 7 mete del bosco, Parco e Spiaggia ora avviano un percorso come il tocco sull’atlante. Stessa gestione per libro, chiave e tavola nello zaino e per «Vai in spiaggia» nella Casa sul mare. Da un interno si raggiunge la porta prima di uscire e proseguire. In auto restano veicolo e passeggero, con arrivo sulla strada. La discesa e l’ingresso restano manuali. Dall’acqua tornare prima a riva. Restano i limiti del traffico e del seguito della 1.3.2. Ripristino dal commit 73ff0bd. Priorità successiva PET.

### DT-068 / DT-045 / DT-050 · Navigazione automatica ed educazione stradale · 29/12/2026
🟠 Alta, P3 mobilità ed educazione stradale già approvate. Integrazione dei criteri richiesti. Resta primaria la gestione PET. Nessuna modifica alla guida manuale. Proposta tecnica da confermare prima dello sviluppo dell’estensione.

- Auto del giocatore in automatico sulla corsia destra rispetto al verso di marcia. Calcolare il percorso su corsie direzionate. Raccordare le svolte con curve continue, rallentare prima degli incroci e ripartire gradualmente. Evitare tagli di curva, viaggi sulla mezzeria e svolte istantanee. Mostrare sulla linea guida la traiettoria effettiva. Fermarsi davanti a ostacoli e dare precedenza ai pedoni in attraversamento.
- Pedoni e accompagnatori in automatico lungo i marciapiedi. Collegare porte, parco e spiaggia al marciapiede più vicino. Attraversare in città sulle strisce disegnate anche se il percorso è più lungo, con sosta al bordo e verifica del traffico nei due sensi. Se manca un passaggio sicuro, ricalcolare o avvisare. Mantenere liberi gli spostamenti nei prati e nel bosco. Fuori città prevedere banchine e attraversamenti sicuri dove mancano marciapiedi.
- Usare la stessa geometria per disegno e percorsi. La 1.3.3 calcola la meta auto sull’asse della strada e consente al pedone di tagliare l’asfalto. Fattibilità medio-alta, dipendenze DT-014/015, DT-042, DT-045, DT-068. Nessun servizio esterno, costo aggiuntivo stimato zero.
- Prove previste in B3 come nelle immagini, taxi in senso opposto, svolte a destra e sinistra, strada da attraversare con meta di fronte e strisce distanti, accompagnatore, incrocio occupato, bosco e raccordi ai bordi. Verificare i percorsi da pulsanti, atlante e scenario, interruzione manuale, fluidità su iPhone e regressione Chromium.


### 29/12/2026 · DT-068 / DT-045 / DT-050 · 1.3.4
Estensione approvata dall’utente e implementata nel navigatore automatico del giocatore. In auto il percorso usa corsie direzionate a destra, svolte raccordate, rallentamento e ripresa progressiva. A piedi, avatar e accompagnatore usano marciapiedi, banchine e attraversamenti disegnati sulla stessa rete di percorsi. Sosta al bordo, controllo del traffico, messaggio educativo e precedenza durante il passaggio. Una meta pedonale sull’asfalto viene adattata a un punto vicino fuori dalla carreggiata. Nei prati e nel bosco restano possibili tratti liberi. Guida manuale e routine autonome degli altri personaggi invariate.
PASS locale automatico su f50c428. Da verificare fluidità, code e resa delle svolte su iPhone. Ripristino 1.3.3 da d85365bfd090b3013a86d7b8f285bf67e7619113. Prossimo ciclo prioritario PET.

### 29/12/2026 · PET 1 · 1.4.0

DT-020/024/036 · Tre animali nella casa iniziale e uno in passeggiata, scelta utente. Adozione e cambio solo da Cuccioli. Sei esemplari già presenti, uno per specie con ID stabile, nome di fantasia e coccola interrompibile. Menu Animali con elenco, stato, lascia a casa e percorso verso Cuccioli. Salvataggio locale v1 limitato agli animali in questo browser. Nessun prezzo introdotto.

### 29/12/2026 · PET · 1.5.0

DT-020/036 · Tre varianti grafiche per specie (18 esemplari), adozioni distinte, tre posti e un compagno attivo. Disegni Canvas, guinzaglio, esplorazione libera vicino al giocatore, richiamo, braccio, pappagallo sulla spalla con giro spontaneo o a comando. Gioca e tocca un punto libero vicino per il riporto. Rientro alla Villa moderna con tragitto pedonale e andature diverse oppure volo diretto. Salvataggi v1 letti come variante iniziale, v2 alla modifica. Movimento e rientro simulati in sessione, al riavvio gli animali congedati sono a casa.

### 30/12/2026 · PET · 1.6.0

DT-020/024/036 · In Villa moderna gli animali esplorano la stanza e si fermano evitando i mobili. Tocca il cucciolo o scegli Porta con te sulla sua scheda in Animali. Un solo compagno attivo. Reparto Giochi per animali in Cuccioli e Supermercato, accessibile dal menu Animali o usando gli oggetti dei due negozi. Pallina e frisbee, 5 monete virtuali ciascuno, acquisto unico condiviso tra i cuccioli. Disponibili da Zaino e Animali → Gioca. Salvataggio locale v3 conserva i giochi e legge v1/v2. Saldo e altri oggetti restano di sessione.

### 30/12/2026 · 1.7.0

DT-031/067 · Spesa consapevole. Supermercato, Cuccioli (giochi), pizzeria e gelateria usano il carrello della visita. Ogni articolo costa 5 monete virtuali. Toccare 🛒 per togliere prodotti o raggiungere la cassa a piedi. Compro e Lascio aggiornano il totale e le monete mancanti. Solo a pagamento concluso si ricevono gli articoli scelti e si liberano gli altri. Uscendo dalla porta o con la mappa, il commesso invita con gentilezza a pagare, lasciare tutto o continuare la spesa. Nessuna penalità. I giochi per animali restano acquisti unici salvati in locale v3. Saldo, carrello e alimenti restano di sessione.

### 30/12/2026 · 1.8.0

DT-020/024/036 · PET 2. In Animali apri Bisogni e cure o il messaggio del singolo cucciolo. In Villa moderna puoi anche toccare un residente. Sei indicatori personali e kit gratuito a casa o in passeggiata a piedi. Alimento per specie, acqua, pulizia, riposino, coccole e cura del malessere con animazioni interrompibili nel pannello. Il riporto aumenta la felicità. Ogni 30 secondi di simulazione attiva i bisogni diminuiscono, più lentamente a casa. La salute cala solo con bisogni molto bassi e recupera con le attenzioni. Nessuna morte o penalità permanente. Nessun recupero del tempo trascorso fuori gioco. Salvataggio locale v3 esteso con campo opzionale care, compatibile con v1–3. Nessun acquisto richiesto.


## 30/12/2026 · Priorità post-PET: creazione avatar e salvataggio completo · DT-021/022/031/039/040/044/055
🔵 L'utente autorizza il ciclo integrato AVATAR/SAVE immediatamente dopo conclusione e collaudo del gruppo PET DT-020/024/036, prima di riprendere la roadmap ordinaria. Priorità primaria post-PET. Riutilizzare requisiti già approvati: creazione guidata del personaggio principale, nome di fantasia e soprannome facoltativo, genere M/F/non specificato, ID stabile, altezza/corporatura/proporzioni/muscolatura/forme indipendenti dal genere, viso/occhi/capelli/lentiggini/espressioni secondo opzioni registrate, abiti modulari e accessori adattati al corpo, anteprima, nessun vantaggio o giudizio sul corpo. Dotazione iniziale casa, bicicletta, 200 monete solo per nuova partita, senza duplicazioni o sovrascrittura dei progressi esistenti. Modifiche successive tramite profilo e locali appropriati secondo DT-021/022/055. Predisporre identità multiple e famiglie DT-040 senza anticipare necessariamente l'intera simulazione familiare. Salvataggio locale automatico/manuale dello stato effettivo disponibile: posizione e ambiente/stanza, avatar, saldo, inventario, animali e loro bisogni/progressi, proprietà, veicoli, missioni, relazioni e altre funzioni implementate; schema versionato ed estensibile, migrazione PET v1–3 e successivi formati effettivi senza perdita dati, ripresa in posizione valida, gestione attività interrotte senza duplicare premi/acquisti, nessun peggioramento offline. Backup esportabile/importabile con validazione e protezione da sovrascrittura accidentale; reset con doppia conferma, offerta backup, cancellazione dei soli dati di gioco e ritorno alla creazione. Segnalare limiti della persistenza browser/iPhone e possibilità di cancellazione dei dati sito; niente cloud o servizi esterni. Test Chromium: nuovo profilo, combinazioni grafiche, modifica, salvataggio/riapertura in interni/esterni, saldo e inventario, migrazione PET, backup valido/corrotto, reset/annulla, assenza offline, regressione touch e tastiera; collaudo utente iPhone e deploy secondo AGENTS.md. Anticipare solo dipendenze necessarie P2/P4, riallineare fasi successive senza duplicazioni. Complessità alta, costo esterno stimato zero. Pianificazione autorizzata; nessun codice o test eseguito in questo aggiornamento documentale. Non interrompere il ciclo PET in corso.

### 30/12/2026 · 1.9.0

DT-071 approvata il 30/12/2026, integrazione PET 3 e DT-049. Se ha molta fame, sete, sonno o malessere, il cucciolo chiede cure prima di giocare e può fermarsi al sicuro. La bassa felicità da sola consente ancora il gioco. Guinzaglio di 68 unità con arresto dell’avatar, posizione laterale e profondità corretta. Da libero esplora fino a circa 190 unità e riprende a vagare dopo 3,5 secondi di attesa tra lanci. Pallina e frisbee senza limite numerico di lancio su percorsi liberi. Riporto verso la posizione aggiornata, anche in movimento nello stesso ambiente. Fine gioco attende la consegna se il lancio è in corso. In baia il cane nuota e riporta, il pappagallo vola, gli altri aspettano sulla riva. Fai un giro mantiene il pappagallo in esplorazione tra appoggi vicini fino al richiamo. Con un amico al seguito vicino a piedi su percorso libero, Animali propone coccole e lanci a turno. Salvataggi invariati, nessun servizio a pagamento.

### 30/12/2026 · 1.9.1

DT-071 · 🟢 PASS utente 1.9.0 per le modifiche, con segnalazione sulle chiome. In 1.9.1 il pappagallo in volo o su un appoggio alto viene disegnato dopo le chiome. Le zampe si posano sul bordo superiore in base alla scala dell’albero. Stessa regola per le pause spontanee. Invariati appoggi sui tetti, soste al suolo e profondità degli animali terrestri.

### 30/12/2026 · 1.10.0

DT-020/024/036 · PET 4. Approvati e implementati allenamento positivo, comandi, crescita, gioco di memoria e gare. Aprire Allenamento da Animali con compagno a piedi o toccando un residente in Villa moderna. Due comandi comuni e una specialità per specie. Dopo l’animazione fai i complimenti. Tre stelle per imparare un comando. Una stella per ciascuno apre la Coppa delle zampe, 5 prove di precisione contro Pip, senza timer. Memoria con sequenze da 1 a 5. Crescita con lodi, cure utili, riporto e giochi. Giovane a 8 punti, adulto a 24, aumento visibile della taglia. Nessuna penalità per assenza. Progressi individuali locali v3 opzionali, nessun costo.

### 30/12/2026 · 1.10.1

DT-020/024/036 · PET 4. A tre stelle il comando compare in Animali per il compagno a piedi e nella scheda del residente toccato in villa. Valgono anche le stelle già salvate. Le esibizioni rispettano i bisogni e non assegnano punti. Girati usa otto pose a intervalli di 45° sul posto per le sei specie, anche in allenamento. Vola in cerchio resta distinto.

### 30/12/2026 · 1.11.0

DT-020/024/036 · PET 4. In Villa moderna aprire Animali → Un nuovo cucciolo. Due adulti della stessa specie (24 punti ciascuno), senza bisogni segnalati, rientrati o con il giocatore, un posto libero. Scegliere un nome di fantasia diverso da quelli dei genitori. Un solo piccolo, terza variante disponibile, senza costi. Schiusa per tartaruga e pappagallo. Uscire prima della fine annulla. Genitori nella scheda, dati locali v3 compatibili. Il compagno attivo rimane invariato.

### 30/12/2026 · 1.12.0

DT-072 · In chat locale scrivi «Vuoi adottare Luna?» oppure rispondi all’invito 💬🐾 del PNG. Apri proposta, accetta o proponi un altro animale, rivedi e conferma oppure annulla. Un posto per ciascuno dei sei residenti abilitati, Lino escluso. Animali in viaggio esclusi. Le adozioni definitive liberano spazio, conservano i nomi dei genitori e proteggono il salvataggio locale dalle modifiche concorrenti. I residenti alternano custodia a casa simulata, passeggiata e gioco. Quattro visitatori 🧳 a rotazione, 136 nomi, chat, seguito a piedi in esterni, attesa, gioco e adozione. Partenza definitiva con il piccolo, nessun archivio dei visitatori tra sessioni. Nessun servizio esterno o pagamento.

### 30/12/2026 · 1.12.1

DT-072 · Otto visitatori esterni simultanei anziché quattro, otto punti di partenza. Invariati residenti, nomi, ricambio e adozioni. 

### 30/12/2026 · 1.13.0

DT-020/024/036 · PET 5. Da Animali presso Cuccioli, visita animata del compagno in tre passaggi con scelta degli strumenti e possibilità di interrompere. Alla fine salute al 100%, conteggio visite e indicazione del prossimo bisogno. Pensione con ritiro sul posto senza altro compagno. Pet sitter in Villa moderna per i residenti. Custodia gratuita, progressiva durante la partita, nessuna perdita per assenza. Posti riservati, niente adozione o nido durante la custodia. Salvataggi locali v3 compatibili. DT-072 integrata la patch nomi inclusa Mako Mermaids, 203 nomi e 8 visitatori.

### 30/12/2026 · 1.14.0

PET 5 · Due lotti boschivi senza edifici convertiti mantenendo la griglia 10×10 e le 16 sedi esistenti. Veterinario E1, banco 🩺 per le visite. Pensione animali E2, campanello 🛎️ per affido e ritiro. Entrambi disponibili sulla mappa, nella chat e dal menu Animali nella sede pertinente. Cuccioli B3 conserva adozioni, alimentazione e acquisti. Pet sitter in villa e custodie v3 invariati.


### 30/12/2026 · 1.14.1

Gelateria · Sei preparazioni indipendenti con quattro gusti, massimo tre strati e ciliegia. Ogni ricetta distinta costa 5 monete come il prodotto semplice. Durante la spesa si possono togliere singole varianti. In città gli otto visitatori possono salire con il giocatore, anche ad auto ferma. Se hanno adottato un cucciolo ripartono con lui.


### 30/12/2026 · 1.15.0

Villa moderna e bicicletta iniziali. In strada scegli Auto → Usa la mia bici e pedala con il joystick. Discesa automatica entrando, in acqua e prima dell’auto. Profilo e stile accessibili anche da Boutique e Parrucchiera. Salvataggio degli arredi della villa, degli oggetti posseduti, dei progressi permanenti e della stanza. Al ripristino le azioni in corso si interrompono, gli articoli non pagati tornano sullo scaffale e i passeggeri riprendono le routine.


### 30/12/2026 · 1.15.1

Avatar e accessi all’editor da Boutique e Parrucchiera · Stile → Abito, Maniche e Accessorio per pantaloni corti, canottiera e quattro cappelli. Nessuna modifica ai prezzi o alla cassa.


### 31/12/2026 · 1.16.0

Villa moderna → letto in alto a destra → Entra in cameretta. Usa un oggetto per arredare o avviare un’attività. Letto, specchio, mobile, pianta, pittura, orsetto, cambio look e luce. Anteprima con 4 scelte per ciascuna delle 4 categorie. Salva o annulla. Porta inferiore verso il salotto, poi uscita verso la strada. Durante la navigazione automatica la villa mantiene l’uscita diretta. Cameretta e salotto condividono luci e presenza degli animali. Posizioni fisse con ingombri della villa.

Avatar → I miei personaggi · Per aggiungerne uno, salvare prima il nome di quello attuale. Al cambio si interrompono le azioni e si ricarica la partita scelta. Partita e backup opera solo sulla partita aperta. Conservare una copia per ciascun personaggio prima di cancellare i dati del browser.


### 31/12/2026 · 1.16.1

DT-053/055 · Sostituisce le istruzioni della 1.16.0. Villa moderna, porta a destra tra letto e orsetto. Dalla camera si torna a sinistra. Avvicinarsi allo zerbino e proseguire verso la soglia oppure usare il tasto contestuale. In salotto l’uscita in basso porta in strada. Navigazione automatica in due tappe. La camera resta sullo stesso piano. Nelle tre case restano invariati gli ingombri delle postazioni. Anteprima camera aggiornata.


### Abitazioni · 31/12/2026

Per tutte le abitazioni attuali e future adottare il modello della Villa moderna 1.16.1. Porte visibili dall’alto sul bordo delle stanze, apertura progressiva, attraversamento a piedi o con comando contestuale e ritorno dalla soglia corrispondente. Anche la navigazione automatica segue le porte. Evitare accessi tramite mobili. Mantenere lo stile degli interni con finiture e arredi distinti per casa. Verificare andata e ritorno con joystick, pulsante e percorso automatico, collisioni laterali e ripresa del salvataggio.


### 31/12/2026 · DT-012/055/053 — Azioni fisiche e minigiochi contestuali
🔵 Richiesta utente: evolvere le interazioni affinché il personaggio raggiunga fisicamente l'oggetto, si orienti alla postazione e compia azioni visibili e controllabili; ogni azione pertinente offre un minigioco contestuale. Integrare nel macrogruppo Abitazioni attualmente prioritario, dopo struttura residenze/proprietari/lotti, con pilota specchio della Villa moderna: riflesso coerente con avatar, guardarsi, pettinarsi, scegliere acconciature, lavarsi il viso presso lavandino e trucco con anteprima/conferma; rispettare distinzione fra cura domestica e servizi di boutique/parrucchiere. Riutilizzare navigazione DT-068, editor avatar, animazioni, inventario e salvataggi. Estendere progressivamente a bagno, armadio, letto, cucina e altre postazioni, poi agli altri ambienti uno alla volta nella revisione DT-055 e ai lavori P5. Proposte attuative da calibrare: doccia, lavatrice, rifare letto, modalità rapida facoltativa con animazione breve; nessuna penalità per rinuncia. Privacy nelle cure personali, niente nudità, accompagnatori attendono fuori se necessario. Minigiochi brevi, touch, feedback visivo, oggetti impugnati, effetti coerenti, interruzione tramite joystick/annulla, niente duplicazioni o premi indebiti. Test percorso e orientamento, riflesso, animazioni, conferma/annulla, persistenza, collisioni, porte 1.16.1, privacy, prestazioni e regressione. Priorità alta nel gruppo Abitazioni, complessità alta, costo esterno stimato zero. Pianificazione registrata, nessun codice o test eseguito.


### 31/12/2026 · Approvazione DT-012/055/053 — azioni fisiche e minigiochi
🔵 Utente approva la pianificazione sopra registrata, inclusa modalità rapida facoltativa con animazione breve. Priorità alta nel macrogruppo Abitazioni, dopo struttura residenze/proprietari/lotti; pilota specchio Villa moderna, poi oggetti domestici e altri ambienti uno alla volta. Sviluppo autorizzato, test intermedi e regressione prima del deploy secondo AGENTS.md. Nessun costo esterno autorizzato. Nessuna implementazione o collaudo attestati da questa registrazione.


### 31/12/2026 · 1.17.0

Villa moderna A1 del giocatore, Casa rosa D2 di Sofia, Casa sul mare D1 di Leo. Quattro lotti prima boschivi ospitano Casa Glicine G2 di Mia, Casa Limone I2 di Emma, Casa Felce E8 di Nora con Lino e Casa Corallo G8 di Elio. Rimangono 74 lotti boschivi. Le quattro nuove case hanno ciascuna un ambiente con sei postazioni, finiture e disposizione proprie, ingresso sul bordo e parcheggio segnalato graficamente. Visitatori esclusi dal registro.


### 31/12/2026 · 1.18.0

Villa moderna · Cameretta. La postazione centrale superiore unisce specchio e lavabo. Il percorso usa la griglia della stanza, con arrivo a (270,218) rivolto allo specchio. Nessun cambio del taglio o del colore dei capelli. Piega naturale, codini o onde. Trucco rosa, pesca o lilla. Il lavaggio rimuove il trucco. Anteprima del solo giocatore, senza spogliare il personaggio. Non vengono assegnati premi né consumati oggetti. La conferma è effettiva al termine della breve animazione, interrompibile col joystick. Tornare al gioco prima della conferma scarta le prove.


### 31/12/2026 · 1.19.0

Bagno della Villa moderna. Porta progressiva sulla parete sinistra del salotto, ritorno dalla parete destra del bagno. Il comando contestuale e l’attraversamento a piedi seguono la stessa soglia. Il percorso automatico verso una meta esterna passa dal salotto. Il cesto mantiene il comando per raggiungere la doccia a piedi. Ogni postazione ha accesso touch e percorso verso la posizione di utilizzo. Doccia a fasi dietro un pannello con avatar vestito, animazione finale interrompibile, nessuna spesa o premio. Il trucco viene rimosso solo al termine. Le altre sette postazioni offrono azioni brevi per lavarsi mani e denti, mettere la crema, piegare teli, riordinare saponi, annaffiare e comandare la luce della Villa. Chat, accompagnatori e animali restano fuori dal bagno. Si salva la stanza, senza riprendere una doccia interrotta.


🟢 31/12/2026 · PASS utente 1.19.0 · Collaudo del bagno e della doccia interattiva della Villa moderna chiuso.


### 31/12/2026 · 1.20.0

Villa moderna → Cameretta → tocca l’armadio oppure Usa → Apri armadio. L’avatar si avvicina. Prova e salva un completo o scegli Indossa. La tenda protegge il cambio, interrompibile con il movimento. I preferiti conservano gli abiti senza modificare viso e capelli. Boutique → Usa → Collezione → cassa. I capi pagati compaiono nella scheda Boutique dell’armadio.

### 31/12/2026 · Riscontro 1.20.0

DT-055 / DT-021 · Boutique più realistica. 💡 Proposta per la fase negozi, priorità 🟡 normale. Scegliere i capi dagli espositori, andare in camerino con tenda e specchio, provare gli abbinamenti e decidere cosa riporre o portare alla cassa. Solo i capi pagati entrano nell’armadio. Conservare prove gratuite, acquisti e preferiti. Fattibile riusando percorsi interni, anteprima, carrello e salvataggi. Impegno medio, nessun costo esterno previsto. Sviluppo da approvare.


### 31/12/2026 · 1.21.0

Villa moderna → Cameretta → tocca il letto oppure Usa → Dormi. Il personaggio si avvicina, si sdraia, dorme sotto la coperta e si risveglia. Ferma o movimento interrompono il riposo conservando il recupero già ottenuto. Rifai il letto propone cuscino, lenzuolo e coperta in ordine. Un errore dà un suggerimento. Se si abbandona prima della fine il letto resta disfatto e la sequenza ricomincia. Colori e motivi seguono l’arredamento.


### 31/12/2026 · 1.21.1

Villa moderna · Spazio libero in salotto a destra della TV. Il letto interattivo rimane in cameretta. Invariata la possibilità di personalizzare il mobile a sinistra della TV.


### 31/12/2026 · Villa moderna

💡 DT-026 · Integrare in futuro lo spazio a destra della TV nella personalizzazione del salotto. Lasciarlo libero fino alla scelta di un arredo. Possibile opzione, una libreria interattiva. Preservare il passaggio verso la cameretta. Fattibile con arredi, collisioni e salvataggi per profilo. Priorità proposta 🟡 normale, nessun costo esterno previsto. Sviluppo da approvare.


DT-026 · Preferenza confermata per lo spazio personalizzabile a destra della TV. Il giocatore potrà lasciarlo libero oppure scegliere e sostituire un mobile acquistato. Nessun arredo fisso. Intervento futuro nella fase Arredamento.


### 31/12/2026 · 1.22.0

Villa moderna → salotto → tocca i fornelli o il frigorifero, oppure usa il pulsante vicino al mobile. Il ricettario consulta prima il frigo e poi lo zaino. Mela verde e rossa sono intercambiabili. Scegli gli ingredienti e segui i tre gesti. A fine preparazione puoi mangiare, portare il piatto nello zaino o andare al frigo per conservarlo. L’interruzione prima del completamento lascia gli ingredienti al loro posto. Le nuove opzioni del supermercato sono disponibili dai menu degli scaffali.


### 01/01/2027 · DT-025/031/066/041/054/056 — Apprendimento progressivo delle ricette
💡 Estensione senza nuovo ID duplicato. Richiesta utente: apprendere ricette leggendo libri dedicati in libreria, praticando lavori in ristoranti/pizzerie/bar, tramite chat libera con amici (es. «Conosci qualche ricetta nuova?», «Sai come si fa la torta di mele?») e proposte spontanee dei PNG, con risposte variabili ma coerenti. Motore locale di intenti e sinonimi, riconoscimento nome ricetta, conoscenze individuali stabili per PNG, professione e relazione; non inventare conoscenze o ingredienti, offrire alternativa pertinente, consenso prima di insegnare, evitare ripetizioni e pulsanti dedicati all'avvio del dialogo. Proposte aggiuntive da approvare: corsi pratici, viaggi, libri in regalo, sperimentazione di ingredienti virtuali compatibili, tradizioni familiari; stati scoperta/appresa/sperimentata/padroneggiata, fonte di apprendimento e progressi persistenti per profilo. Preservare le cinque ricette iniziali della 1.22.0 e progressi esistenti, sbloccare nuove ricette senza duplicazioni; solo ingredienti virtuali abilitati, nessuna sperimentazione pericolosa. Collocazione proposta: dopo completamento e collaudo cucina domestica (tavola/riordino), predisporre catalogo, libri e chat nel gruppo cucina/abitazioni, collegare pratica a P5 professioni, iniziativa sociale a P8 e viaggi a P9. Libreria domestica opzionale DT-026, eventuale nuova sede commerciale da definire, nessun edificio automatico. Priorità alta proposta per base, normale per estensioni. Complessità medio-alta, costo esterno stimato zero. Test libri, chat libera con varianti/ricette sconosciute, proposte spontanee, apprendimento professionale, salvataggio per profilo, migrazione, assenza duplicati, ricette e inventario, regressione touch. Proposte e pianificazione da confermare; nessun codice o test eseguito.


### 01/01/2027 · Approvazione apprendimento ricette DT-025/031/066/041/054/056
🔵 L'utente approva tutte le modalità registrate: libri, pratica lavorativa, chat libera, iniziativa PNG, corsi, viaggi, regali, sperimentazione sicura e tradizioni familiari; quattro livelli scoperta/appresa/sperimentata/padroneggiata e provenienza persistente per profilo. Approvata pianificazione: dopo collaudo cucina domestica e tavola/riordino, base catalogo/libri/chat a priorità alta, P5 professioni e corsi, P8 socialità e regali, P9 viaggi. Conservare cinque ricette iniziali e progressi; dialoghi coerenti con conoscenze PNG, niente duplicazioni. Ubicazione libreria e soglie esperienza da definire. Nessun costo esterno autorizzato. Test e deploy secondo AGENTS.md. Registrazione approvazione, non implementazione o collaudo.


### 01/01/2027 · DT-025/066/041/054 — Cucina creativa e valutazioni
🔵 Utente approva cucina creativa: ingredienti virtuali idonei da frigo/zaino, preparazione e metodo di cottura interattivi, scoperta di ricette note tramite corrispondenza al catalogo; combinazioni non corrispondenti producono piatti originali riusciti o poco riusciti, nominabili, salvabili, condivisibili e insegnabili ai PNG. Ogni assaggio effettivo da altro personaggio genera voto 1–5 stelle, media aritmetica cumulativa e numero assaggi visibili nel ricettario; nessun voto iniziale inventato, nessun autovoto, nessun doppio conteggio dello stesso evento, nuovi assaggi effettivi contano anche se stesso PNG. Valutazione PNG coerente con gusti individuali, compatibilità, preparazione e cottura, commenti variabili costruttivi; distinguere qualità gustativa da sicurezza, bloccare condivisione di piatti non idonei. Persistenza per profilo con ID ricetta/assaggio e somma voti/conteggio, consumo porzione una volta, migrazione e backup. Proposta attuativa: varianti con ID e valutazioni separate, da confermare. Inserire nel ciclo ricettario dopo cucina domestica, assaggi PNG e insegnamento collegati a socialità P8; predisporre schema per futuri voti di altri giocatori, senza attivare multiplayer (in pausa). Priorità alta nel ricettario, complessità medio-alta, costo esterno stimato zero. Test scoperta, piatti buoni/cattivi, assaggi e media, ripetizioni legittime, deduplicazione eventi, salvataggi, porzioni, sicurezza e regressione. Nessun codice o test eseguito.


### 01/01/2027 · Approvazione varianti ricette DT-025/066
🔵 Utente approva anche le varianti delle ricette originali con ID, ingredienti/procedimento, storico e media delle valutazioni separati. Conservare la ricetta precedente e i suoi voti; nuova variante senza voti iniziali, ogni assaggio effettivo aggiorna soltanto la variante assaggiata. Integrare nel ciclo ricettario già approvato, priorità alta, persistenza per profilo, test isolamento voti e migrazione. Multiplayer in pausa, nessun costo esterno. Nessun codice o test eseguito.


### 01/01/2027 · 1.23.0

Villa moderna · Porta in alto a destra nel salotto, ritorno dalla soglia inferiore della cucina. Cottura e frigorifero trasferiti dal salotto. Zona pranzo a quattro posti separata da divisorio con passaggio in basso. Si può servire un piatto per volta. Gli accompagnatori attendono fuori come per il bagno. La farina e il cornetto vanno in dispensa, gli ingredienti freschi e i piatti in frigo. Lo zaino resta disponibile. Al supermercato aggiunti farina, formaggio e carne al prezzo unitario corrente.

🟢 PASS utente · 01/01/2027 · 1.23.0 · Collaudo della cucina e sala da pranzo della Villa moderna completato.


### 01/01/2027 · 1.24.0

Villa moderna · Il tavolo ha quattro posti. In basso a destra si trova la credenza e vicino al forno il lavello. Si prende un servizio completo per ogni commensale. Con Servi a tavola il personaggio prepara un coperto se occorre. Invita dal tavolo un amico entrato in Villa, attendi che si sieda e servi una porzione per persona. Dopo il pasto puoi salutare gli ospiti, sparecchiare, lavare, asciugare e riporre. I servizi inutilizzati tornano puliti in credenza. I coperti sono salvati per profilo, gli inviti valgono per la visita in cucina.


### 01/01/2027 · 1.24.1

Villa moderna · Seguimi include i visitatori esterni. Chi è in ritardo raggiunge la porta a piedi. In cucina usare il tavolo per invitare gli ospiti entrati in Villa. Il visitatore conserva nome e aspetto durante il pasto. Aspetta qui prima dell’ingresso lo lascia all’esterno.


### 01/01/2027 · 1.24.2

Villa moderna e criterio per le prossime abitazioni · In cucina gli amici al seguito entrano dalla porta e possono aspettare vicino alla preparazione. Invito separato per sedersi. Il bagno rimane privato.


### 01/01/2027 · 1.25.0

Cucina della Villa · Ciotola → Sperimenta. Da 2 a 3 ingredienti virtuali distinti, farina solo al forno, niente carne nelle prove libere. Stessi ingredienti e metodo ritrovano la ricetta esistente. Scheda sotto al piatto per varianti, fonte e media. Assaggi degli ospiti a fine pasto, senza voto del giocatore. Libri a scuola e nella libreria opzionale della cameretta. Chat libera con consenso e proposta in cucina da amici. Un nuovo piatto si impara infornando in pizzeria.


### 02/01/2027 · DT-075 · Sedi per corsi e lavori di cucina

Proposta DT-075 · Tre nuovi lotti per Accademia con reception, aula, banchi e docente, ristorante con sala, pass e cucina, caffetteria con vetrina e laboratorio dolci. Riorganizzare pizzeria e gelateria mantenendo i minigiochi. Porte sul bordo, percorsi fisici tra scorte, preparazione, servizio e lavaggio. Verificare su touch ingresso, interruzione, ripresa, apprendimento per profilo e accredito singolo del compenso. Conservare la possibilità di cucinare a casa senza attestato.


### 02/01/2027 · 1.26.0

DT-076 · Villa moderna invariata come modello. Le porte laterali collegano ogni ingresso a due stanze. Ogni stanza offre una postazione centrale e cinque arredi di contesto. I servizi esistenti restano disponibili. Le attività professionali complete seguiranno per singola sede.

| Edificio | Sinistra | Destra |
|---|---|---|
| 🏫 Scuola | Biblioteca | Atelier |
| 🏥 Ospedale | Sala visite | Lavanderia |
| 🏖️ Casa sul mare | Cabina | Veranda |
| 🏦 Banca | Archivio | Sala consulenze |
| 👗 Boutique | Camerino | Sartoria |
| 🍕 Pizzeria | Forno | Sala clienti |
| 🏠 Casa rosa | Sala musica | Guardaroba |
| 🚓 Polizia | Sala radio | Indagini |
| 🐾 Cuccioli | Toelettatura | Area giochi |
| 🛒 Supermercato | Magazzino | Ortofrutta |
| 🍦 Gelateria | Laboratorio | Saletta |
| 🏨 Hotel | Sala relax | Guardaroba |
| 🎬 Cinema | Proiezione | Foyer |
| 💇 Parrucchiera | Lavaggio | Acconciature |
| 🏰 Villa segreta | Osservatorio | Sala comandi |
| 🩺 Veterinario | Ambulatorio | Sala igiene |
| 🧸 Pensione animali | Accoglienza | Cucce |
| Casa Glicine | Studio | Atelier |
| Casa Limone | Veranda | Sala musica |
| Casa Felce | Serra | Studio |
| Casa Corallo | Sala marina | Laboratorio |

Lotti convertiti dal bosco con accesso chiuso e versione indicativa sulla porta. E3 Accademia di cucina (accoglienza, aula, laboratorio, degustazione), E4 Ristorante (sala, cucina, banco), F4 Caffetteria (banco, pasticceria, sala da tè).


### 02/01/2027 · 1.27.0

DT-075 · E3 aperta. All’ingresso scegli uno dei cinque corsi. Porta sinistra per l’aula, destra per il laboratorio. Dal laboratorio a destra si accede alla sala degustazione. Le postazioni centrali si raggiungono a piedi o con un tocco. Rientro dalle stesse porte. Errori ripetibili senza penalità. La scuola fornisce i materiali. La degustazione registra una sola preparazione, preservando la fonte di una ricetta già nota. Il piatto didattico non viene aggiunto allo zaino.


### 02/01/2027 · DT-076/075/053 — Edifici modulari, multipiano e accessi misti
🔵 Utente approva struttura interna modulare, stanze/corridoi/porte, livelli collegati da scale/ascensori, terrazze/seminterrati dove pertinenti, arredi interattivi, accessi pubblici/privati/riservati e routine PNG. Ogni stanza è modulo autonomo con ID stabile, geometria, arredi, collisioni, postazioni, porte e piano; piantina completa composta da moduli con collegamenti bidirezionali e percorsi reali DT-068. Moduli misti: sala clienti e bancone visibili nello stesso ambiente, ma retrobancone riservato, raggiungibile esclusivamente da porta laterale attraverso stanza filtro autorizzata; niente attraversamento del bancone o teletrasporto. Controllo accessi per ruolo, turno, autorizzazione e invito ove pertinente; stessa regola per giocatore, PNG, follower, navigazione automatica e ripresa salvataggio; uscita sempre possibile. Prototipo concettuale caffetteria/pasticceria F4: sala clienti, banco, filtro, laboratorio, dispensa, spogliatoio e servizi; eventuale piano superiore corsi/ufficio/magazzino con corridoio e accessi distinti. Nome Dolce Sogno e pianta illustrativa non definitivi; numero livelli e locali da calibrare per sede. Applicare standard DT-076 prima e durante DT-075, mantenendo sequenza Accademia E3, Pizzeria, Ristorante E4, Caffetteria F4, Gelateria, una sede alla volta. Priorità alta, complessità alta, costo esterno stimato zero. Test porte, percorsi autorizzati/negati, cambio piano, ritorno, salvataggio, follower, collisioni, touch e regressione. Nessun codice o test eseguito.


### 02/01/2027 · 1.27.1

E3 · Piantina al banco. Reception pubblica con bancone invalicabile, percorso di servizio filtro ↔ retrobancone riservato. L’addetto si sposta dietro al banco e si ritira nel filtro. Il filtro non ha ancora un interno giocabile né un turno di lavoro selezionabile. Gli accompagnatori attendono al piano terra. Scale → Aula → Laboratorio → Degustazione al piano superiore. Le porte a sinistra garantiscono il ritorno anche a corso concluso. Le postazioni di lezione mantengono gli ID 1–3.


### 02/01/2027 · 1.27.2

E3 · Vicino al centro del banco, Chat apre il dialogo con Giada. Domande su corsi, costi, ingredienti, lezioni e percorso. Per iscriversi indicare la ricetta e confermare la proposta. Il cambio richiede una conferma separata. Conversazione locale temporanea, contatti vicini selezionabili. I comandi del banco rimangono disponibili.
