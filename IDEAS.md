# Idee di DreamTown RP

| ID | Idea | Stato | Obiettivo | Da chiarire o verificare | Priorità |
| --- | --- | --- | --- | --- | --- |
| DT-001 | Stanze private | In pausa | Creare una stanza o entrare con un codice. Conservare il gioco singolo. | Definire chi crea le stanze e quando scade il codice. | Da valutare |
| DT-002 | Accessi e sicurezza | Approvata · sviluppo in pausa | Solo invito, elenco autorizzati, approvazione e revoca da parte di un genitore. | Verificare lato server che link o codice da soli non bastino e che la revoca interrompa la sessione. | Da valutare |
| DT-003 | Identità e presenze | In pausa | Nickname di fantasia, avatar e lista dei presenti nella stanza. | Decidere se consentire ospiti e come gestire disconnessioni. | Da valutare |
| DT-004 | Movimento condiviso | In pausa | Vedere gli altri giocatori anche attraversando i bordi della mappa. | Provare cambi di direzione e passaggi in diagonale su due dispositivi. | Da valutare |
| DT-005 | Interni condivisi | In pausa | Visitare insieme case, banca e negozi. | Decidere quali oggetti e arredi si possono modificare insieme. | Da valutare |
| DT-006 | Veicoli | In pausa | Viaggiare insieme nella stessa auto. | Definire conducente, passeggeri e uscita dal veicolo. | Da valutare |
| DT-007 | Chat protetta | In pausa | Proposta di frasi predefinite ed emoji tra giocatori autorizzati. | Tenere separata la chat simulata. Decidere moderazione e conservazione. | Da valutare |
| DT-008 | Progressi | In pausa | Salvare avatar, monete e animali per giocatore. | Scegliere dati da mantenere, durata e modalità di cancellazione. | Da valutare |
| DT-009 | Regali | In pausa | Scambiare oggetti tra amici. | Evitare duplicati e richiedere conferma dello scambio. | Da valutare |
| DT-010 | Consumi e limiti | In pausa | Valutare Firebase Spark e misurare il traffico. Limite proposto di 10 per stanza. | Stimare tutte le stanze insieme e mantenere il gioco singolo se manca la rete. | Da valutare |
| DT-011 | Partita ospitata da chi invita | In pausa | Link univoco per stanza. Il browser di chi invita gestisce la partita via WebRTC. Nessuna app da installare. | Valutare segnalazione, costi TURN, conferma degli accessi e sospensione su iPad. | Da valutare |
| DT-012 | Interazioni animate | A2–A5 · Collaudo utente · A6 in pausa | Menu per oggetto, gesti di 3–6 secondi, oggetti in mano, espressioni, suoni e inventario. | Movimento interrompibile. Sincronizzare in stanza privata. Vedi Ambienti. | Da valutare |
| DT-013 | Effetti sonori distinti per azione | 💡 Idea | Differenziare timbro, ritmo e durata in base al gesto di DT-012. | Riconoscere a occhi chiusi pagina sfogliata, acqua e monete. Verificare su telefono che il suono si interrompa con il gesto. | 🟡 Normale (proposta) |
| DT-014 | Mappa 10×10 e bosco (ampliamento del 6×6) | 🚀 1.3.1 pubblicata · 🟢 PASS utente | 100 lotti, conservare i 36 attuali; 64 nuovi prevalentemente liberi. Estendere bosco e viabilità, preservare la raggiungibilità dei raccordi. Auto solo sulla carreggiata, pedoni anche nel verde. | Raccordi, bordi, atlante, navigazione, traffico, collisioni, accesso a piedi, prestazioni mobile e regressione. | 🔴 Urgente / priorità primaria |
| DT-015 | Continuità dei raccordi | 🚀 Pubblicata 1.1.1 · PASS utente | Unire l’asfalto urbano e forestale senza bordi trasversali. Vedi BUG-002. | Verificare visivamente tutti i raccordi di DT-014 nei due sensi, anche oltre i bordi. | 🟠 Alta |
| DT-016 | Auto più piccole | 💡 Idea | Ridurre grafica e ingombro fisico per occupare una sola corsia con margine. | Due auto affiancate restano sull’asfalto anche in curva. Passeggeri leggibili. | 🟠 Alta |
| DT-017 | Guida libera sulla carreggiata | 💡 Idea | Sterzare e scegliere la posizione laterale senza aggancio alla mezzeria. Mantenere il limite dell’asfalto. | Con DT-016 simulare due auto in senso opposto su rettilinei, curve e raccordi senza incastri. Provare touch e tastiera. | 🟠 Alta |
| DT-018 | Parcheggi residenziali | 💡 Idea | Una piazzola accessibile dalla strada in ogni lotto con abitazione. Lasciare l’auto e riprenderla sul posto. | Con DT-017 entrare e uscire dal parcheggio, visitare la casa e ritrovare il mezzo senza bloccare strada o ingresso. | 🟡 Normale |
| DT-019 | Concessionario | 💡 Idea | Ritiro e cambio auto solo presso il concessionario. Altrove si sale solo vicino al mezzo lasciato sul posto. | Con DT-018 verificare che menu e viaggi via mappa non creino, spostino o duplichino l’auto. Sede da definire. | 🟡 Normale |
| DT-020 | Adozione e cambio presso Cuccioli | 💡 Idea | Prendere o cambiare animale solo di persona presso Cuccioli. Eliminare la comparsa a distanza. | Il cucciolo scelto segue il personaggio. Nessun cambio a distanza o duplicato dopo uno spostamento. | 🟡 Normale |
| DT-021 | Personalizzare il personaggio nei locali dedicati | 💡 Idea | Dopo la creazione iniziale, abiti e scarpe in Boutique, taglio e colore dalla Parrucchiera, accessori in un reparto dedicato. Il menu Avatar mostra il look e indica dove cambiarlo. | Anteprima, conferma e annullamento per reparto. Cambiare completo non modifica i capelli. Verificare anche i comandi degli specchi. | 🟡 Normale (proposta) |

### DT-021 · Brainstorming del 27/12/2026

Fattibilità alta riutilizzando i camerini e gli specchi di A3. Separare le opzioni dell’editor e i dati salvati per categoria. Costo esterno stimato 0 € con i locali attuali. Da decidere se consentire il cambio dei capi già posseduti nell’armadio di casa e dove collocare gli accessori. Eventuale conservazione tra partite collegata a DT-008. Nessuno sviluppo autorizzato.

### Proposte del 27/12/2026

DT-015 e DT-016 sono modifiche grafiche e geometriche di complessità contenuta. DT-017 richiede di rivedere guida e collisioni di DT-014. Usare una seconda auto simulata per le prove locali. DT-006 e multiplayer restano in pausa. DT-018 e DT-019 richiedono posizione e identità del veicolo durante la partita. DT-020 può riutilizzare Cuccioli e richiede di rivedere il menu Animali. Per tutti e sei gli upgrade il costo esterno stimato è 0 € in modalità singola. Priorità proposte, sviluppo da autorizzare. Salvataggi fra sessioni da valutare separatamente con DT-008.

DT-014 · Versione 1.1.0. Bosco a est e a sud con strada dalla Casa sul mare alla zona tra Parco e Spiaggia. Raccordi bidirezionali sui bordi. C6–C1 proposto come secondo passaggio. Nessun servizio esterno o costo aggiunto.

DT-013 appare fattibile con sintesi audio locale collegata agli eventi delle animazioni. Costo esterno stimato di 0 € con questa soluzione. Sviluppo da autorizzare.

Per DT-012 consulta le [proposte per ambiente](AMBIENTI.md).

### Brainstorming integrativo · 27/12/2026

Tutte le seguenti proposte sono idee, non autorizzazioni allo sviluppo. Costi esterni indicativamente nulli con risorse locali; fattibilità da verificare rispetto agli ambienti esistenti.

| ID | Idea | Obiettivo e dipendenze | Priorità proposta |
| --- | --- | --- | --- |
| DT-022 | Guardaroba domestico | Conservare e cambiare abiti posseduti; integra DT-021, inventario e salvataggi. | Normale |
| DT-023 | Servizi auto | Garage, personalizzazione e autolavaggio; dipende da DT-018/019. | Bassa |
| DT-024 | Cura animali | Veterinario, cibo, cucce e giochi; integra DT-020 senza penalità. | Normale |
| DT-025 | Spesa e cucina | Acquistare ingredienti, conservarli e preparare ricette; inventario e DT-012. | Normale |
| DT-026 | Arredamento | Acquistare e posizionare mobili; persistenza e collisioni. | Normale |
| DT-027 | Giardinaggio e campeggio | Coltivare, montare tende e fare picnic; interazioni e mappa DT-014. | Normale |
| DT-028 | Professioni | Attività facoltative per guadagnare monete; economia e DT-012. | Normale |
| DT-029 | Telefono avatar | Mappa, inventario e appuntamenti; nessuna comunicazione esterna. | Bassa |
| DT-030 | Città dinamica | Giorno/notte, meteo, luci, festività e NPC; verificare prestazioni mobile. | Bassa |

Nessun obbligo quotidiano o penalità per assenza dal gioco. Riutilizzare locali e interazioni esistenti ove possibile; nessun nuovo lotto edificato senza approvazione.

### DT-031 · Economia di simulazione – decisione utente 27/12/2026

Modalità B approvata come scelta progettuale: guadagnare monete lavorando e spenderle per beni virtuali. Sviluppo non autorizzato. Integra DT-028 e DT-019/020/021/022/025/026. Professioni intercambiabili presso i luoghi di lavoro: insegnante, medico, cuoco, cassiere, parrucchiere, veterinario, giardiniere, tassista, meccanico, corriere. Compensi proposti 10–50 monete per attività; prezzi indicativi 5–2000 monete secondo categoria, da bilanciare. Nessun denaro reale, debito o penalità per inattività. Fattibilità buona in singolo con economia locale, inventario e persistenza; costo esterno stimato 0 euro. Priorità proposta alta. Da definire capitale iniziale, proprietà iniziali e accesso alle professioni.

### DT-031 · Ulteriori decisioni approvate

Dotazione iniziale: casa semplice e bicicletta; capitale iniziale 200 monete. Accesso alle professioni mediante esperienza e formazione.

### DT-032 · Formazione e carriera

Stato: idea. Priorità proposta alta. Quattro livelli proposti: principiante, apprendista, professionista, esperto. Corsi interattivi presso la scuola, diplomi multipli, cambio professione libero, progressione tramite esperienza, nessuna bocciatura punitiva. Compensi indicativi per attività: corriere 10, giardiniere 15, cassiere 20, parrucchiere 25, cuoco 30, meccanico 35, insegnante 40, veterinario 45, medico 50 monete. Dipendenze DT-012, DT-028, DT-031 e persistenza delle qualifiche. Fattibilità da verificare riutilizzando scuola e interazioni esistenti; costo esterno stimato zero in singolo. Sviluppo non autorizzato.

### DT-033 · Patrimonio immobiliare e costruzioni

Scelte progettuali approvate: più proprietà anche affittabili, personalizzazione completa, costruzione e ampliamento. Integra DT-026 e DT-031. Proposte da valutare: agenzia immobiliare, impresa edile, vivaio, affitti da NPC e banca senza debiti. Dipendenze: lotti, editor edilizio, collisioni, persistenza, economia. Complessità alta; priorità proposta normale; costo esterno stimato zero in singolo. Nessuna edificazione o sviluppo autorizzati.

### DT-034 · Parco veicoli e mercato usato

Scelta progettuale approvata: possedere più veicoli con compravendita dell'usato. Integra DT-016–019, DT-023 e DT-031. Proposte: bicicletta, monopattino, motorino, auto, camper, barca; differenze di velocità, capacità, prezzo e parcheggio. Dipendenze: identità e posizione persistenti, inventario veicoli, guida e collisioni, eventuale navigazione. Complessità medio-alta; priorità proposta normale; costo esterno stimato zero in singolo. Sviluppo non autorizzato.

### DT-035 · Circolazione e trasporto pubblico

Scelte progettuali approvate: regole stradali con multe, rifornimenti e ricariche, danni estetici riparabili, autobus e taxi. Proposta: vigile urbano come professione, multe in monete virtuali senza debiti. Dipendenze DT-016–019, DT-023, DT-031, DT-034; segnaletica, collisioni, energia, percorsi NPC. Complessità medio-alta, priorità proposta normale, costo esterno stimato zero in singolo. Sviluppo non autorizzato.

### DT-036 · Specie animali e interazioni

Idea: integra DT-020/024 con nome e comportamenti individuali, cani, gatti, conigli, criceti, pappagalli, pesci, tartarughe e cavalli. Proposta maneggio ed equitazione nel bosco. Dipendenze: animazioni, inventario, persistenza, navigazione e mappa DT-014. Fattibilità da verificare per specie; complessità medio-alta, priorità proposta normale, costo esterno stimato zero in singolo. Nessuna nuova edificazione o sviluppo autorizzati.

### DT-036 · Decisioni approvate sugli animali

Numero proporzionato allo spazio disponibile; bisogni e malattie curabili; crescita e riproduzione; addestramento, gare e concorsi; anche pensione e pet sitter. Proposte professionali: allevatore, addestratore, pet sitter. Proposta di sicurezza: nessuna morte o conseguenza irreversibile per inattività.

### DT-037 · Bisogni e vita quotidiana avatar

Idea: fame, sete, energia, igiene, felicità e salute; interazioni con alimentazione, riposo, bagno, svago e medico. Integra DT-012/025/031. Definire effetti, tempo e persistenza; evitare penalità durante assenza. Complessità media, priorità proposta normale, costo esterno stimato zero in singolo.

### DT-038 · Tempo libero, sport e arti

Idea: piscina, palestra, musica, danza, cinema con contenuti originali, parco, spiaggia, bosco, teatro, luna park; abilità, gare e premi virtuali. Integra DT-012/027/032. Riutilizzare ambienti esistenti, nuovi edifici solo dopo approvazione. Complessità medio-alta, priorità proposta normale, costo esterno stimato zero salvo eventuali asset da valutare. Nessuno sviluppo autorizzato.

### DT-037/038 · Decisioni approvate sulla vita quotidiana

Tutti i bisogni avatar, inclusi salute e felicità; orologio reale; crescita progressiva; amicizie, inviti, feste e regali; festività, compleanni, mercatini, spettacoli e competizioni. Proposta da valutare: separare età biologica dall'orologio reale, con fasi bambino, adolescente, giovane, adulto e sblocchi progressivi. Nessuno sviluppo autorizzato.

### DT-039 · Persistenza completa della simulazione

Idea: estendere DT-008 mantenendo distinta la modalità singola dal multiplayer in pausa. Salvare avatar, bisogni, posizione, economia, transazioni, immobili, affitti, arredi, veicoli, animali, qualifiche, relazioni, trofei e collezioni. Dipendenze trasversali DT-031–038; schema versionato e migrazione dei salvataggi esistenti da valutare. Priorità proposta alta, complessità alta; costo esterno stimato zero con salvataggi locali, eventuale sincronizzazione cloud da valutare separatamente. Nessuno sviluppo autorizzato.

### DT-039 · Decisioni approvate

Più personaggi nella stessa città e famiglie; salvataggi automatici, manuali e backup; tempo reale durante assenza senza peggioramento; crescita tramite esperienza e traguardi; missioni facoltative anche giornaliere e settimanali, senza penalità per mancata partecipazione.

### DT-040 · Famiglie e personaggi multipli

Idea attuativa della scelta approvata: nuclei familiari, cambio personaggio controllato, abitazioni e beni condivisi, camere assegnabili, feste, animali familiari, percorsi individuali, trasferimento in altra abitazione. Definire portafogli, autonomia NPC, limiti e proprietà. Dipendenze DT-031/033/036/037/039. Complessità alta, priorità proposta alta per il modello dati; costo esterno stimato zero in singolo. Nessuno sviluppo autorizzato; multiplayer in pausa.

### DT-040 · Decisioni approvate

Portafogli individuali e conto familiare condiviso; autonomia dei personaggi anche per scuola, lavoro e appuntamenti; matrimoni, adozioni, nascite e nuovi nuclei. Rappresentazione adatta ai bambini. Brainstorming principale concluso; sviluppo da autorizzare.

### DT-041 · Dialoghi contestuali dei PNG

Segnalazione di Chiara: risposte apparentemente casuali rispetto al testo scritto. Proposta: motore locale di intenti, sinonimi, tolleranza a refusi, contesto dei turni, personalità e conoscenza dello stato del gioco; richiesta di chiarimento quando non comprende. Memoria di fatti di gioco non sensibili, niente invio esterno. Integra DT-029/030/037/040; distinta dalla chat multiplayer DT-007 in pausa. Priorità proposta alta, inserimento anticipato P1 da approvare; complessità media, costo esterno stimato zero. Criteri: risposte pertinenti a saluti, domande, inviti, negazioni e riferimenti ai turni precedenti; fallback non casuale, test italiano e touch. IA generativa locale o online da valutare separatamente per prestazioni, sicurezza e costi. Stato idea, sviluppo non autorizzato.

### DT-041 · Approvazione 28/12/2026

Priorità alta, ciclo P1 (1.2.0), sviluppo autorizzato. Predisporre interfaccia separata del motore dialoghi (input, contesto, risposta e azioni validate), implementazione locale predefinita e adattatore futuro IA disattivato. Nessuna chiamata esterna, credenziale o costo autorizzato. Test di pertinenza, memoria, negazioni, refusi, fallback, sicurezza e regressione. Le azioni condivise devono essere validate dal gioco e non inventare capacità non implementate.

### DT-042 · Mobilità autonoma e routine dei PNG

Segnalazione utente 28/12/2026: PNG statici e ritorno istantaneo alla posizione iniziale dopo discesa dall'auto. Integra DT-030/035/037/040/041 senza duplicarli. Identità e posizione individuali, salita/discesa coerente, percorso navigabile fino alla destinazione, routine casa-lavoro/scuola con orari e attività variabili (spesa, parco, spiaggia, passeggiata con cane), preferenze e disponibilità. Inviti interrompono o ripianificano la routine; niente teletrasporto visibile. Proposta: correzione posizione e navigazione base in P1, persistenza P2, trasporti P3, routine completa P8. Simulazione semplificata fuori vista e nessun peggioramento offline. Dipendenze navigazione, collisioni, orologio, salvataggi e dialoghi. Complessità alta, priorità proposta alta, costo esterno stimato zero in singolo. Test discesa in lotti diversi, percorso e ostacoli, variazione giornaliera, inviti, rientro e prestazioni iPhone. Stato idea, sviluppo specifico da approvare.

### DT-042 · Approvazione 28/12/2026

Priorità alta; sviluppo autorizzato: P1 correzione BUG-003, posizione e navigazione base; P2 persistenza di posizioni e impegni; P3 trasporti autonomi; P8 routine casa-lavoro/scuola e attività variabili, appuntamenti e integrazione DT-041. Nessun teletrasporto visibile; test intermedi e prestazioni iPhone. Multiplayer in pausa.

### DT-011 · Predisposizione P2P approvata 28/12/2026

Autorizzata esclusivamente la predisposizione architetturale: P1 separare comandi e logica di simulazione; P2 identificativi stabili, stato serializzabile/versionato, validazione comandi e separazione dati personali/stanza; P3 movimento e veicoli predisposti alla sincronizzazione, autorità e gestione conflitti. P3.1: prototipo WebRTC a due dispositivi, da autorizzare separatamente, con verifica segnalazione/STUN/TURN, accessi parentali, disconnessione host, sospensione iPhone e costi. P4–P9 mantenere compatibilità architetturale. P10/A6 e multiplayer effettivo restano in pausa. Nessun servizio esterno, connessione multiplayer o spesa autorizzati. Test locali di serializzazione, comandi e regressione single player nei cicli P1–P3.

### DT-039 · Salvataggio locale e reset approvati 28/12/2026

Richiesta utente: continuità del gioco singolo mediante salvataggio locale e possibilità di reset. Anticipare un salvataggio di base in P1, prima della persistenza completa P2; schema versionato e migrabile, autosalvataggio di avatar, monete, inventario, posizione, veicolo, animale e progressi effettivamente disponibili. Memoria dialoghi limitata a fatti virtuali non sensibili quando disponibile. Reset esplicito nelle impostazioni con doppia conferma, possibilità di esportare backup prima della cancellazione, ripristino dello stato iniziale senza cancellare dati estranei al gioco. Nessuna sincronizzazione esterna. Test ricaricamento, chiusura/riapertura, reset, annullamento, dati corrotti e migrazione P2; verificare Safari iPhone e limiti di conservazione browser. Priorità alta proposta per anticipazione; sviluppo richiesto; autorizzazione permanente al deploy automatico delle attività approvate dal 28/12/2026. P0 resta primo.

### DT-015 · Sviluppo P0 28/12/2026

Correzione grafica candidata 1.1.1, [PR #1](https://github.com/zuzzurellone76/DreamTown-RP/pull/1). Tutti gli strati delle strade vengono disegnati sulle copie visibili del mondo prima di passare allo strato successivo; mappa e visuale di gioco coerenti. Geometria, guida e lotti invariati. PASS test geometrici e Chromium; pubblicata il 28/12/2026 (f78192c). Collaudo utente DT-014 e A2–A5 in attesa; DT-016/017 restano P1.

### 28/12/2026 · P0 chiuso · 1.1.1

🟢 PASS utente generale sul collaudo proposto della 1.1.1, inclusa la correzione BUG-002 (DT-015). Dispositivo, ascolto e singole prove DT-014/A2–A5 non specificati. Supera le precedenti note di attesa per P0. P1 avviato con DT-041 come prima release intermedia.

### P1 · 1.1.2 · DT-041 · 28/12/2026

[CI Chromium e Node PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52286557294) su c8fd4d8. Risposte locali con contesto per amico, luoghi, alcuni refusi, negazioni e chiarimenti. Prove touch simulate di chat, saldo, cambio amico, dati personali e testo HTML, regressione P0. Nessuna IA esterna o azione automatica. Memoria di sessione. Ripristino dal commit 85a5796. Collaudo utente aperto. Restano guida, audio, mobilità PNG, salvataggi e separazione comandi P1.

### 28/12/2026 · P1 · 1.1.3 · BUG-004 / DT-041 / DT-016 / DT-017

🔴 FAIL 1.1.2 su iPhone, riprodotto in Node. Il saluto ammetteva solo alcuni nomi e l’invito richiedeva una meta. Ora la presentazione riceve un saluto senza memorizzare il nome nel contesto. L’invito generico chiede la destinazione e accetta una risposta breve. Il PNG non segue ancora a piedi. Auto al 49% delle dimensioni originarie, partenza laterale e guida libera entro il margine di sicurezza dell’asfalto.

🟢 [PASS Node e Playwright Chromium](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52296951568) su d988548. Chat touch con pseudonimi, negazioni e inviti, regressione ambienti, joystick simulato con puntatore e tastiera. Separazione geometrica di due ingombri su segmenti e curve, senza traffico reale. Ripristino 2f284a1. 👤 Da confermare su iPhone. Prossimo P1 BUG-003.

### DT-043 · Passaggio sotto le chiome · 28/12/2026

💡 Patch richiesta per il prossimo aggiornamento P1. Priorità proposta 🟡 normale. Nel bosco, disegnare prima ombre e tronchi, poi il personaggio a piedi e infine le chiome sovrapposte. Il personaggio deve coprire il tronco e passare sotto il fogliame, senza cambiare percorsi o collisioni. Fattibilità alta, separando il disegno di tree in graphics.js e coordinando i livelli con il rendering esterno e DT-042. Nessun costo esterno previsto. Prova di accettazione in AMBIENTI.md.

### DT-044 · Nome e soprannome del personaggio

28/12/2026: richiesta utente di scegliere il nome all'inizio del gioco, modificarlo successivamente e impostare un soprannome facoltativo. Integra DT-003 (identità multiplayer in pausa), DT-039/040 (persistenza e personaggi multipli) e DT-041 (dialoghi). Proposta P1, priorità alta: schermata iniziale per nuovo salvataggio, modifica nelle impostazioni/profilo, nome di fantasia e soprannome opzionale usato dai PNG, identificativo interno stabile indipendente dal nome; migrazione salvataggi esistenti senza perdita di progressi. Validazione lunghezza e caratteri, invito a non usare dati personali, nessuna trasmissione esterna. Fattibilità alta, complessità bassa-media, costo esterno stimato zero. Test creazione, modifica, riapertura, reset e dialoghi. Stato idea, sviluppo specifico da approvare.

### DT-044 · Approvazione e appellativi relazionali · 28/12/2026

Approvata con priorità alta in P1, integrata con DT-039/041. Gli amici usano il soprannome se impostato, altrimenti il nome; i conoscenti usano il nome; gli sconosciuti usano appellativi generici (es. «Scusi, signora/signore», oppure formule neutre appropriate), senza conoscere automaticamente il nome. Predisporre livello di conoscenza per coppia di personaggi e aggiornamento tramite presentazioni e amicizie; non dedurre appellativi di genere dal nome. Persistenza locale e identificativo stabile. Test dei tre livelli, assenza soprannome, cambio nome e ricaricamento. Sviluppo autorizzato, non ancora implementato; multiplayer in pausa.

### DT-042 · Accompagnamento e passeggeri · 28/12/2026

Requisito utente: invitare un PNG a salire in auto solo se fisicamente vicino al giocatore/veicolo; alla discesa del giocatore il passeggero scende insieme a lui in posizione sicura, rimane vicino e può essere invitato a seguirlo. Nessun teletrasporto alla sede originaria (BUG-003). Proposta attuativa: invito contestuale, consenso del PNG, modalità attesa/accompagnamento, comando termina accompagnamento e ripresa della routine dalla posizione corrente; percorso con collisioni, distanza di seguito e gestione porte. P1 posizione, prossimità, discesa e seguito base; P2 persistenza; P3 posti disponibili e integrazione veicoli; P8 compatibilità impegni e routine. Priorità alta già approvata per DT-042; requisito integrativo richiesto, costo esterno stimato zero, complessità media-alta. Test vicino/lontano, salita/discesa, ostacoli, interruzione e regressione. Nessun multiplayer attivato.

### DT-045 · Traffico veicolare realistico

28/12/2026: richiesta utente di traffico con veicoli casuali e veicoli dei PNG identificabili durante gli spostamenti programmati, senza sovrapposizione o attraversamento reciproco. Integra DT-016/017/035/042. Proposta P1: collisioni e precedenze base, traffico leggero di prova; P3: corsie, incroci, distanza, arresto, ripartenza, parcheggi e veicoli autonomi; P8: tragitti effettivi legati alle routine dei PNG. Veicoli ambientali con percorsi variabili coerenti, generazione fuori vista, densità moderata variabile per orario; nessun attraversamento di veicoli o pedoni, niente blocchi permanenti, risoluzione ingorghi senza teletrasporto visibile. Compatibilità futura P2P, test incroci, senso opposto, code, collisioni, prestazioni iPhone. Priorità proposta alta, complessità alta, costo esterno stimato zero. Sviluppo richiesto; articolazione dei cicli proposta da confermare.

### DT-045 · Approvazione 28/12/2026

Priorità alta, sviluppo autorizzato nei cicli P1 (collisioni, precedenze base e traffico di prova), P3 (circolazione autonoma, corsie, incroci, code, parcheggi, traffico ambientale), P8 (tragitti dei PNG coerenti con routine e impegni). Integra DT-035/042 e predisposizione P2P DT-011. Nessuna sovrapposizione o attraversamento di veicoli/pedoni; densità moderata variabile, evitare blocchi permanenti e teletrasporto visibile. Test intermedi e regressione, prestazioni iPhone da verificare. Se P1 già parzialmente sviluppato, integrare nel residuo del ciclo prima della sua chiusura. Multiplayer in pausa; nessuna spesa autorizzata. Questa registrazione non attesta implementazione o collaudo di DT-045.

### DT-030 / DT-037 · Orologio reale e ciclo giorno-notte · 28/12/2026

Requisito utente confermato: ora e data di gioco corrispondono all'ora locale del dispositivo (rapporto 1:1, nessuna accelerazione); quando fuori è notte anche la città è notturna. Proposta tecnica: alba/tramonto stagionali indicativi senza geolocalizzazione obbligatoria, illuminazione graduale, luci stradali e finestre, orari di negozi, routine PNG e traffico coerenti. Anticipazione proposta del ciclo visivo in P1, integrazione persistenza P2 e quotidianità completa P8; nessuna penalità per assenza e mantenere attività ludiche accessibili la sera. Test cambio giorno, fuso, ora legale e riapertura. Nessun servizio esterno o costo previsto. Requisito confermato, anticipazione P1 da approvare; nessuna implementazione attestata.

### DT-030 / DT-037 · Anticipazione approvata 28/12/2026

Utente autorizza orologio reale 1:1 e ciclo giorno-notte in P1 (1.2.0), illuminazione progressiva e luci coerenti con ora locale; P2 persistenza, P8 routine e attività sincronizzate. Nessuna penalità offline, attività serali accessibili. Alba/tramonto stagionali indicativi senza geolocalizzazione obbligatoria; verificare cambio giorno, fuso, ora legale e riapertura. Priorità alta. Nessun servizio esterno o costo autorizzato. Implementazione e collaudo da eseguire; multiplayer in pausa.


### 1.1.4 · P1 · 28/12/2026 · BUG-003, DT-042 e DT-043

In Auto si può invitare un amico entro 115 unità. Alla discesa resta vicino al giocatore. In Chat, Seguimi e Aspetta qui controllano un accompagnatore. Il seguito si interrompe alla porta, al viaggio rapido o se si perde il contatto. Posizioni in memoria fino al ricaricamento. Nel bosco e in città il tronco resta dietro al giocatore e la chioma davanti, con trasparenza locale. Nessuna modifica alle collisioni degli alberi. 👤 Collaudo utente. Restano le estensioni dei cicli successivi.

### DT-044 · Genere facoltativo avatar · 28/12/2026

Requisito utente: schermata iniziale con genere M/F oppure non specificato, senza condizionare il gioco e rispettando le differenze. Proposta: non specificato come default, modificabile nel profilo, nessun vincolo estetico, professionale, economico o sociale; dialoghi neutri se non specificato, nessuna inferenza da nome/aspetto, scelta riferita esclusivamente all'avatar. Persistenza locale associata a ID stabile, compatibilità con salvataggi precedenti (default non specificato). P1 integrazione DT-044/041, P2 persistenza completa; priorità alta come DT-044, costo esterno zero previsto, complessità bassa-media. Test tutte le opzioni, modifica e riapertura, parità funzionale. Requisito richiesto; implementazione e collaudo non attestati.


### 1.1.5 · 28/12/2026 · P1 · DT-042 e DT-043

Auto mostra solo gli amici entro 115 unità e Solo io. Dopo 30 secondi di gioco attivo senza seguire né viaggiare, ogni amico torna a piedi al punto iniziale aggirando gli edifici. I menu sospendono il conto. Chiome separate anche davanti alle facciate e allineate ai tronchi fra copie della mappa. Estensioni DT-042/043, priorità alta, costo esterno zero. Routine programmate in P8.


### 1.1.6 · P1 · 28/12/2026 · DT-046 e DT-042

DT-046 · Acceleratore contestuale collegato a DT-017. Estensione DT-042 per discesa e attesa. Priorità proposta alta, nessun costo esterno. 👤 Collaudo utente. In auto tenere premuto Accelera o Maiusc per aumentare la velocità da 285 a 428 unità/s. A piedi torna Salta. Alla discesa il passeggero cammina verso il marciapiede più vicino (banchina fuori città). Solo dopo l’arrivo attende 40 ± 15 secondi di gioco attivo, estratti a ogni sosta fra 25 e 55 inclusi, poi rientra. Anche la fine del seguito usa il nuovo intervallo. I menu sospendono il tempo.


### 1.1.7 · P1 · 28/12/2026 · DT-047 e DT-042

DT-047 · Animazioni spontanee e in attesa. Estensioni DT-042 per fermata e salita. Priorità proposta alta, nessun costo esterno. 👤 Collaudo utente. Aspetta qui porta gli amici dalla carreggiata al marciapiede prima della sosta di 25–55 secondi. Gesti casuali durante la sosta e nel tempo libero. Al Parco dei sogni Mia palleggia e un bambino alterna corsa e ballo. In Auto, Fai salire mostra gli amici entro 115 unità se il posto è libero. Fai scendere libera il posto senza far uscire il conducente. Scendi resta disponibile.


### 1.1.8 · P1 · 28/12/2026 · DT-042, DT-047 e DT-048

DT-048 · Prima routine autonoma di lavoro e svago collegata a DT-042/047. Priorità proposta alta, nessun servizio esterno. 👤 Collaudo utente. Mia inizia al Parco dei sogni, poi rientra in zona ospedale. Posizione unica per parco, auto e seguito. Nel parco la distanza di invito di Mia arriva a 230 unità per raggiungere la strada, altrove 115. Nora compila rapporti in Polizia ed Elio sistema la merce al supermercato. Dopo il turno escono e rientrano autonomamente. I quattro amici e i due lavoratori alternano uscite a piedi al parco, alla spiaggia e sul prato in ordine casuale. Turni brevi di gioco, senza orologio reale o salvataggio. I lavoratori sono personaggi di ambiente, i quattro amici restano i passeggeri selezionabili.


### 1.2.0 · P1 · 28/12/2026 · DT-030/037 e DT-045

Orologio e data locali 1:1, alba e tramonto stagionali indicativi per l’Italia senza geolocalizzazione. Illuminazione graduale, lampioni, finestre e fari. Luci consente Automatica, Giorno e Notte. Dormi modifica la luce nella stanza. Traffico di prova con 3 o 4 veicoli su due circuiti urbani, rallentamento e precedenza agli incroci comuni, controlli di distanza da auto e pedoni. Inversione di emergenza per ostacoli persistenti. Percorsi e velocità semplificati, senza simulazione completa di viabilità o orari di lavoro. 👤 Collaudo utente. Nessun servizio esterno.


### 1.2.2 · P1 · 28/12/2026 · DT-045 · BUG-011

Traffico automatico. Se un ostacolo persiste, la coda arretra a partire dall’ultima auto quando possibile. Dopo la retromarcia la prima valuta un sorpasso con rientro di circa 2,35 s o un’inversione ad arco di circa 1,85 s verso la corsia opposta. Controllo del percorso prima della manovra e della distanza durante il moto. Se manca spazio resta in attesa. Comandi del giocatore invariati. Estensione DT-045, nessun servizio esterno.

### DT-049 · Attività condivise e inventario PNG; estensione DT-041/042/047 · 28/12/2026

Richiesta utente: accompagnatori fanno surf insieme al giocatore, assumendo zaino proprio; possibilità di unirsi al gioco con palla dei PNG al parco; chat solo a portata di voce. P1 residuo, priorità alta: chat di prossimità DT-041 con filtro dinamico per distanza e stesso ambiente, chiusura quando fuori portata; surf condiviso DT-042 con tavola individuale, nuoto e ritorno a riva; gioco a palla DT-047 con invito e passaggi animati, interruzione sicura. P1 equipaggiamento PNG semplificato senza sottrarre oggetti al giocatore; P2 inventario individuale persistente DT-039; P8/P9 estensione attività condivise DT-038/048, priorità normale. Distanza vocale da calibrare in collaudo, nessuna chat remota implicita. Dipendenze: posizione unica PNG, animazioni, collisioni, stato attività e inventario. Complessità media-alta, costo esterno stimato zero. Test vicino/lontano, ambienti separati, surf e rientro, passaggi palla, interruzione, inventari separati e regressione iPhone. Richiesta di inserimento in roadmap, sviluppo da eseguire; multiplayer in pausa.

### DT-050 · Interazioni universali ed educazione alla vita quotidiana · 28/12/2026

Richiesta utente: tutti i PNG interagibili, incluso bambino al parco con gioco condiviso; il bambino non segue il giocatore sconosciuto e risponde «La mia mamma mi ha detto di non seguire gli sconosciuti». P1 priorità alta: integra DT-041/042/049, chat di prossimità e attività pubbliche appropriate, menu per età/contesto/relazione, rifiuto rispettoso. Protezione proposta: PNG minori non accompagnabili da giocatore estraneo, né trasportabili o invitabili in luoghi isolati; semplice amicizia non sblocca tali azioni, nessuna ricompensa per aggirare rifiuti. P3 educazione stradale, P7 cura animali, P8/P9 educazione sociale e quotidiana (turni, cortesia, rispetto del no, restituzione oggetti, privacy), priorità normale proposta. Apprendimento tramite gioco, senza prediche o penalità sproporzionate. Dipendenze DT-035/036/041/042/044/049; complessità media-alta, costo esterno stimato zero. Test tutti i PNG, gioco pubblico, rifiuto e tentativi ripetuti, prossimità e regressione. Requisito P1 richiesto, estensioni educative proposte da approvare; multiplayer in pausa. Nessuna implementazione attestata.

### DT-051 · Test scolastici variabili e progressivi · 28/12/2026

Richiesta utente: maggiore differenziazione e variabilità dei test scolastici. Integra DT-012/032/050. P1 residuo, priorità alta proposta: ampliare domande per matematica, italiano, geografia, scienze, storia, inglese, musica, educazione civica; estrazione senza duplicati nella sessione, ordine risposte variabile, operazioni generate con soluzioni verificate, feedback esplicativo, contenuti adatti ai bambini. P2 memorizzare storico recente; P5 livelli progressivi, tipologie multiple (vero/falso, associazioni, completamenti), competenze e attestati; nessuna perdita di monete per errori. Complessità media, costo esterno stimato zero, nessun servizio esterno. Test correttezza, varietà, ripetizioni, accessibilità touch, regressione scuola. Richiesta registrata, collocazione e ampliamenti proposti; implementazione non attestata.

### DT-050 · Approvazione 28/12/2026

Utente approva tutte le estensioni educative: P1 interazioni universali e protezione minori (alta), P3 educazione stradale, P7 cura animali, P8 educazione sociale, P9 attività ludico-educative (normale). Sviluppo autorizzato, test da eseguire.

### DT-052 · Variabilità test scolastici

Richiesta utente: test scolastici differenziati e variabili. Integra DT-032/050. Proposta P1 banca quesiti, P5 progressione didattica: matematica, italiano, geografia, scienze, logica; quesiti e opzioni variabili, evitare ripetizioni ravvicinate, difficoltà progressiva, feedback educativo. Test correttezza, varietà e regressione. Priorità proposta normale, complessità media, costo esterno stimato zero; non implementato.

### DT-052 · Approvazione 28/12/2026

Utente approva DT-052 e pianificazione proposta: P1 ampliamento e diversificazione dei test scolastici, P5 percorso scolastico e progressione didattica individuale. Priorità normale. Materie matematica, italiano, geografia, scienze, logica ed educazione civica; quesiti casuali, ordine risposte variabile, difficoltà progressiva, riduzione ripetizioni, spiegazione errori. Nessuna penalità economica per errori. Costo esterno stimato zero. Sviluppo autorizzato; implementazione e collaudo da eseguire.

### DT-053 · Sottostanze e interazioni con lavoratori · 28/12/2026

Richiesta utente: ambienti interni distinti nelle case e hotel; chiave hotel abilita accesso a camera dedicata; interagire anche con PNG al lavoro. Integra DT-012/026/033/041/042/048/050. Proposta P1 priorità alta: dialoghi contestuali con tutti i lavoratori, servizi e rifiuto temporaneo di accompagnamento durante turno; P2 priorità alta: struttura ambienti/porte con ID, accessi e chiavi persistenti, prototipo camera hotel; P6 priorità normale: sottostanze abitazioni, hotel completo, arredi e accessi coerenti con proprietà. P8 routine e disponibilità lavoratori. Ambienti dedicati con oggetti interattivi, transizioni e ritorno alla porta corretta; rispetto privacy e accessi, nessuna duplicazione PNG. Dipendenze inventario, navigazione, salvataggi, collisioni e servizi. Test chiave valida/non valida, ingresso/uscita, salvataggio, interazioni lavoratori e regressione. Complessità alta, costo esterno stimato zero. Pianificazione proposta, implementazione da eseguire.

### DT-053 · Approvazione 28/12/2026

Utente approva DT-053 e la pianificazione proposta: P1 interazioni contestuali con tutti i PNG al lavoro (priorità alta); P2 sottostanze, porte, chiavi persistenti e prima camera hotel (alta); P6 abitazioni e hotel esplorabili e arredabili (normale); P8 orari e disponibilità dei lavoratori (normale). Sviluppo autorizzato, implementazione e collaudo da eseguire. Multiplayer in pausa; nessun costo esterno autorizzato.

### DT-054 · Iniziativa sociale e visite spontanee · 28/12/2026

Utente approva il concetto di visite spontanee dei PNG con campanello. Integra DT-038/040/041/042/050/053: inviti reciproci, appuntamenti, regali virtuali, memoria esperienze e disponibilità. Visite con consenso, possibilità di rifiutare o rimandare senza penalità, protezioni minori invariate. Proposta P8, priorità normale; dipende da routine, relazioni persistenti, accessi alle abitazioni e dialoghi. Complessità media-alta, costo esterno stimato zero. Test consenso, rifiuto, orari, accessi e assenza di visite ripetitive. Concetto approvato, pianificazione e sviluppo specifico da confermare.

### DT-054 · Estensione trasporto sociale · 28/12/2026

Richiesta utente: dopo accettazione invito, PNG raggiunge il giocatore in auto, lo fa salire come passeggero e guida verso destinazione concordata (es. cinema), parcheggia e partecipa all'attività; possibile ritorno a casa. Consenso esplicito, interruzione e discesa sicura, protezioni minori DT-050. Integra DT-042/045/034/035/038/054: P3 predisporre guida autonoma con passeggero, P8 inviti e tragitti programmati, P9 destinazioni ludiche disponibili e approvate. Nessuna nuova edificazione autorizzata. Priorità proposta normale, complessità alta, costo esterno stimato zero. Test invito, rifiuto, arrivo, guida, parcheggio, discesa e regressione. Pianificazione proposta, non implementato.

### DT-054 · Approvazione 28/12/2026

Utente approva integralmente DT-054 e tutte le estensioni: P3 guida autonoma PNG con giocatore passeggero; P8 iniziativa sociale, visite spontanee, inviti, appuntamenti, regali e passaggi in auto; P9 integrazione con cinema e altre attività ricreative approvate. Priorità normale, consenso esplicito, rifiuto senza penalità, discesa sicura e protezioni minori DT-050. Sviluppo autorizzato; implementazione e collaudo da eseguire. Nessuna nuova edificazione o spesa autorizzata; multiplayer in pausa.

### DT-055 · Coerenza ambientale e contestuale delle attività · 28/12/2026

Richiesta utente: rendere realistiche le attività nei locali attuali e futuri; raccogliere cocchi all'esterno presso le palme della spiaggia, non dentro la casa sul mare. Integra DT-012/025/027/037/053. Proposta P1 priorità alta: revisione delle interazioni esistenti ambiente per ambiente, correggere posizione e menu degli oggetti, animazioni presso oggetto, disponibilità coerente con stato corrente e inventario; raccolta cocchi presso palme, conchiglie sulla spiaggia, uso degli oggetti raccolti negli interni appropriati. P4/P6/P8/P9 estendere coerenza a cucina, sottostanze, orari, servizi e svago. Conservare funzionalità esistenti ricollocandole senza perdita di progressi. Test prossimità, ambiente, disponibilità, inventario, animazioni, interruzione e regressione touch. Complessità media-alta, costo esterno stimato zero. Requisito richiesto, articolazione proposta; implementazione e collaudo non attestati.

### DT-055 · Approvazione 28/12/2026

Utente approva DT-055 e la revisione di tutti gli ambienti esistenti, uno alla volta, a partire da P1 con priorità alta. Verificare coerenza ambientale, prossimità, orari e stato corrente, inventario, animazioni e continuità delle attività; ricollocare la raccolta dei cocchi presso le palme della spiaggia. Conservare funzionalità e progressi, collaudare ogni ambiente e regressione generale. Applicare gli stessi criteri ai futuri cicli P4/P6/P8/P9. Sviluppo autorizzato; implementazione e collaudo da eseguire. Nessuna spesa autorizzata.

### DT-056 · Assunzioni e minigiochi professionali · 28/12/2026

Richiesta utente: candidarsi direttamente presso il responsabile del locale (es. supermercato), essere assunti, svolgere animazioni e minigiochi pertinenti; alcune professioni richiedono prove di ingresso (bar: equilibrio del vassoio; banca: conteggio e calcolo). Estende DT-028/031/032/052/053/055 senza sostituirli. Proposta P5 priorità alta: candidatura, requisiti differenziati, prove ripetibili con feedback, assunzione, mansioni, compensi virtuali ed esperienza; supermercato scaffali/cassa/resto, bar ordinazioni/equilibrio, banca conteggio/importi, cucina ricette, parrucchiere acconciature, meccanico attrezzi, veterinario cura simulata, giardiniere piante. P2 predisposizione persistenza qualifiche e impiego; P8 eventuali turni e routine. Nessuna penalità per insuccesso o assenza; formazione per professioni qualificate, accessibilità touch, contenuti adatti ai bambini. Dipendenze economia, inventario, dialoghi, scuola e animazioni. Test candidatura, requisiti, prova PASS/FAIL, ripetizione, compenso non duplicabile, salvataggio e regressione. Complessità alta, costo esterno stimato zero. Pianificazione proposta, non implementato.

### DT-056 · Approvazione 28/12/2026

Utente approva DT-056 e pianificazione proposta: P2 persistenza impieghi e qualifiche; P5 candidature, selezione, assunzione, apprendistato, prove pratiche ripetibili, minigiochi professionali, clienti PNG con richieste contestuali, compensi ed esperienza; P8 turni e organizzazione lavorativa. Priorità alta, integrazione DT-028/031/032/052/053/055, nessuna penalità per insuccesso o assenza. Sviluppo autorizzato; implementazione e collaudo da eseguire. Costo esterno stimato zero, nessuna spesa autorizzata.


### DT-036 · Guinzaglio, autonomia e addestramento · 28/12/2026
Richiesta utente: modalità al guinzaglio con vicinanza e animazione visibile; libero con esplorazione autonoma, annusare, correre e giocare; resta qui e richiamo. Evitare ostacoli e traffico, rispettare aree adatte e differenze di specie. Utente favorevole a minigiochi di addestramento: comandi progressivi (seduto, resta, vieni, riporta), premi e rinforzo positivo, nessuna punizione. P7, priorità alta proposta, integrazione DT-020/024/036/050; persistenza dei progressi P2, navigazione e collisioni. Test distanza relativa, cambio modalità, richiamo, ostacoli, progressione e salvataggio. Complessità media-alta, costo esterno stimato zero. Dettagli e priorità da confermare prima dello sviluppo; nessuna implementazione.


### DT-024 / DT-036 · Bisogni quotidiani degli animali · 28/12/2026
Integrare in P7 la richiesta di mangiare e bere con animazioni contestuali e ciotole interattive. Estensioni proposte: riposo, igiene, gioco, affetto, salute; autonomia nell'uso delle risorse disponibili, esigenze per specie, nessuna conseguenza irreversibile per assenza. Dipendenze inventario, ambienti, persistenza e navigazione. Priorità alta proposta, costo esterno stimato zero; test di consumo, animazioni, autonomia e salvataggio. Estensioni da confermare; nessuna implementazione.


### DT-024 / DT-036 · Accessori per animali · 28/12/2026
Utente favorevole all'acquisto presso il negozio animali di cucce, ciotole e giocattoli e al loro posizionamento in casa. P7, integrazione con inventario, economia, arredamento P6 e persistenza P2. Proposta: accessori riutilizzabili e spostabili, cibo consumabile, utilizzo autonomo da parte dell'animale, animazioni coerenti e verifica compatibilità per specie. Priorità alta proposta, costo esterno stimato zero; dettagli da confermare, implementazione e test non eseguiti.


### DT-024 / DT-036 · Cura portatile degli animali · 28/12/2026
Utente approva accessori acquistabili e posizionabili in casa e richiede trasporto nello zaino di cibo, acqua, ciotole portatili e accessori per nutrire e abbeverare il cane durante le uscite. P7, integrazione inventario e persistenza P2; consumo effettivo delle risorse, animazioni contestuali, accessori riutilizzabili, rispetto delle esigenze per specie. Priorità alta proposta, costo esterno stimato zero; implementazione e test da eseguire.


### DT-014 · Espansione modulare della mappa · 28/12/2026
Utente propone ulteriore ampliamento per nuovi ambienti. Proposta da valutare: 8×8 (64 lotti rispetto a 36, +28), conservare lotti e coordinate esistenti, aggiungere aree ai bordi, lasciare nuovi lotti prevalentemente liberi; quartieri sport, natura, commercio, svago e animali secondo idee già approvate. Proposta priorità normale, fase da concordare dopo verifica viabilità P1 e prima delle espansioni ambientali; dipendenze navigazione PNG, traffico, salvataggi, rendering e prestazioni iPhone. Verificare bordi, raccordi, collisioni, migrazione e regressioni. Costo esterno stimato zero, complessità media-alta. Nessuna nuova edificazione o sviluppo autorizzati.


### DT-014 · Scelta dimensione 10×10 · 28/12/2026
Utente sceglie 10×10 anziché 8×8: 100 lotti totali, 64 aggiuntivi rispetto a 6×6, prevalentemente liberi. Conservare città, bosco e strade esistenti; estendere il bosco con strade immerse nel verde, incroci e diramazioni coerenti, senza edificare automaticamente. Priorità normale proposta, dopo stabilizzazione viabilità; verificare rendering selettivo, navigazione, traffico, salvataggi e prestazioni mobile. Dimensione approvata; tracciato e calendario da definire, implementazione e collaudo non eseguiti. Costo esterno stimato zero.


### DT-055 · Realismo grafico di oggetti e avatar · 28/12/2026
Richiesta utente: cappelli realmente visibili sulla testa dell'avatar, scelta fra modelli; letti e altri arredi riconoscibili senza riquadri grafici artificiali. P1 revisione ambienti, priorità alta proposta; integra boutique e personalizzazione, animazioni e interazioni contestuali. Proposta: sagome trasparenti, livelli di disegno coerenti, avatar disteso sul letto, seduto su sedie, accessori indossati durante il movimento; mantenere aree interattive invisibili e feedback discreto. Verificare touch, collisioni, leggibilità e prestazioni. Costo esterno stimato zero; implementazione e collaudo da eseguire.


### DT-055 / Boutique · Abbigliamento modulare · 28/12/2026
Richiesta utente: scelta indipendente di jeans, pantaloni, gonne, magliette a maniche lunghe/corte, senza maniche e con motivi differenti (cuore, altre immagini, tinta unita). Accessori e capi realmente visibili sull'avatar, combinabili liberamente senza vincoli di genere; anteprima allo specchio e persistenza del completo. Proposta: integrare revisione grafica P1 e ampliare catalogo boutique nelle successive evoluzioni, priorità alta proposta, costo esterno stimato zero. Test combinazioni, movimento, animazioni, salvataggio e touch. Implementazione e collaudo da eseguire.


### DT-055 · Guardaroba e completi salvati · 28/12/2026
Utente approva la possibilità di salvare più completi nell'armadio di casa e cambiarsi quando desidera. Integra abbigliamento modulare, boutique, inventario e persistenza P2; proposta di nomi personalizzati e anteprima allo specchio. Priorità alta proposta, revisione grafica P1 e persistenza P2; costo esterno stimato zero. Implementazione e collaudo da eseguire.


### DT-056 / DT-054 · Professioni autonome dei PNG · 28/12/2026
Utente approva dipendenti riconoscibili con professioni assegnate automaticamente dal gioco, non dal giocatore. Proposta: assegnazioni stabili, turni e sostituzioni, spostamenti casa-lavoro e tempo libero, solo personaggi adulti per i lavori. Integra P8 routine e P5 lavoro, persistenza P2; priorità alta proposta, costo esterno zero stimato. Test coerenza turni, copertura servizi e salvataggi.

### DT-055 · Personalizzazione camera · 28/12/2026
Utente approva scelta di letto, mobili, colori delle pareti e decorazioni della camera. Proposta: posizionamento con collisioni, anteprima e salvataggio, integrazione revisione ambienti e P2. Priorità normale proposta, costo esterno zero stimato. Entrambe le estensioni da sviluppare e collaudare.


### DT-030 · Temi stagionali e festività automatiche · 28/12/2026
Richiesta utente: città tematizzata automaticamente secondo stagione e festività reali, usando la data locale già prevista. Proposte: Natale con luci e alberi, primavera con fiori, estate con spiaggia e attività all'aperto, autunno con foglie e Halloween, inverno con decorazioni e neve scenografica facoltativa. Eventi e abbigliamento a tema, senza perdere oggetti o progressi. P8 proposta, priorità normale, costo esterno stimato zero; dipendenze rendering e calendario DT-030/037. Test cambio date, riapertura, prestazioni mobile. Sviluppo e collaudo da eseguire.


### DT-030 · Compleanni avatar e PNG · 28/12/2026
Utente approva compleanni nel gioco con inviti, regali e candeline. Proposta: data di fantasia per avatar, feste PNG con inviti, decorazioni, torta e animazioni, fotografie virtuali locali facoltative; nessun dato anagrafico reale necessario. Integra calendario, relazioni e inventario P8/P2; priorità normale proposta, costo esterno stimato zero. Sviluppo e collaudo da eseguire.


### DT-055 / DT-030 · Ricerca abbigliamento per tema · 28/12/2026
Utente richiede ricerca dei capi avatar per temi Natale, Halloween, primavera e altre stagioni. Integra catalogo boutique, abbigliamento modulare e guardaroba: filtri per tema, capi visibili e combinabili, conservazione e uso anche fuori stagione proposti. Dipendenze P2 persistenza e P8 calendario; priorità normale proposta, costo esterno stimato zero. Sviluppo e collaudo da eseguire.


### DT-055 / DT-030 · Acconciature e cosmetici a tema · 28/12/2026
Utente approva acconciature, trucchi e smalti coordinati ai temi stagionali. Proposta: personalizzazione presso parrucchiere e centro estetico, anteprima, colori e motivi liberamente combinabili, persistenza P2 e temi P8, senza vincoli di genere. Priorità normale proposta, costo esterno stimato zero. Sviluppo e collaudo da eseguire.


### DT-055 · Animazioni parrucchiere · 28/12/2026
Utente approva animazioni di lavaggio, taglio e asciugatura dei capelli presso il parrucchiere. Proposta: poltrona, strumenti visibili, colorazione, specchio, interruzione sicura e conferma del risultato; estendere analogamente al centro estetico previa approvazione. Integra revisione ambienti e persistenza avatar P2; priorità alta proposta, costo esterno stimato zero. Sviluppo e collaudo da eseguire.


### DT-055 · Animazione zaino non ripetitiva · 28/12/2026
Richiesta utente: riporre surf e altri oggetti nello zaino con una sola sequenza animata per azione, senza ripetizioni automatiche. Proposta: bloccare input duplicati durante la transizione, aggiornare inventario una sola volta, estrazione analoga, interruzione coerente. Priorità alta proposta, revisione interazioni P1 e inventario P2. Test tap ripetuti, fine animazione, assenza duplicazioni e regressioni. Costo esterno zero stimato; sviluppo e collaudo da eseguire.


### Attività spontanee e scoperta della città · 28/12/2026
Utente approva tutte e tre le proposte: DT-054 attività spontanee dei PNG (partite al parco, picnic, feste in spiaggia) con adesione facoltativa, P8/P9; DT-027 esplorazione bosco, campeggio, sentieri e caccia ai tesori della natura, dipendenza DT-014 mappa 10×10; DT-057 nuova bacheca cittadina con inviti, oggetti smarriti e piccoli incarichi gentili, solo contenuti di gioco, P8/P9. Priorità normale proposta, complessità media, costo esterno stimato zero. Test partecipazione/rifiuto, raggiungibilità, inventario, assenza ripetizioni e persistenza. Concetti approvati, sviluppo e collaudo da eseguire; nessuna nuova edificazione autorizzata.


## Consolidamento brainstorming · 28/12/2026

Decisioni di prodotto confermate dall'utente; collocazione tecnica e priorità qui proposte. Nessuna implementazione o prova attestata. Tutte le funzioni sono locali, con costo esterno stimato 0 € (fattibilità e prestazioni da verificare); nessuna spesa o servizio esterno autorizzato.

### DT-021 / DT-044 / DT-055 · Personalizzazione avatar
🔵 Requisito richiesto. P1 resa grafica, P2 persistenza, P4 catalogo completo. Priorità alta proposta. Corporatura, altezza, proporzioni, muscolatura e forme liberamente combinabili indipendentemente dal genere; viso, occhi, lentiggini ed espressioni come opzioni proposte. Vestiti adattati alla corporatura, nessun vantaggio/svantaggio o giudizio sul corpo. Integra capi modulari, temi, guardaroba e parrucchiere. Complessità alta; test combinazioni, animazioni, abiti, salvataggio e mobile.

### DT-023 / DT-034 · Personalizzazione veicoli
🔵 Requisito richiesto. P3 base e P9 officina evoluta, priorità normale proposta. Colori scelti dal giocatore, LED decorativi, decorazioni anteriori e posteriori, senza oscurare vetri, fari o segnalazioni; anteprima presso officina/concessionario, salvataggio per veicolo. Complessità media; dipende da proprietà, rendering ed economia. Test visibilità, guida, collisioni, persistenza.

### DT-035 · Autobus giocabile
🔵 Concetto approvato. P3, priorità normale proposta. Fermate, orari, biglietti virtuali, salita e discesa a fermate sicure, altri passeggeri e visuale durante il tragitto; P8 routine PNG. Dipende da mappa, traffico, percorsi e salvataggi. Complessità alta; test percorso, attesa, pagamento unico, discesa e regressione.

### DT-058 · Scuola guida e patente virtuale
🔵 Concetto approvato. P3, priorità normale proposta. Lezioni e prova pratica/teorica ludica ripetibile, segnaletica, precedenze e parcheggio; patente virtuale persistente, feedback educativo senza penalità sproporzionate. Integra DT-035/050/052. Complessità media-alta; test prove, ripetizione, attestato e guida. Regole di accesso alla guida esistente da definire senza regressioni.

### DT-059 · Viaggi, vacanze e aeroporto
🔵 Concetto approvato. P9 dopo mappa DT-014, trasporti P3, hotel DT-053 e inventario P2. Priorità normale proposta. Preparare valigia, acquistare biglietti virtuali, check-in, imbarco, volo simulato, arrivo in destinazioni originali, soggiorno e ritorno; aeroporto richiesto, ubicazione e dimensioni da definire. Complessità alta; test bagagli, biglietti, transizioni, ritorno, salvataggio e prestazioni. Nessun servizio di viaggio reale.

### DT-060 · Centro fotografico e album virtuale
🔵 Concetto approvato. P9, priorità normale proposta. Foto di scena con avatar e amici PNG, pose, album e fotografie esponibili in camera. Integra DT-026/039/054; solo immagini del gioco, locali, senza fotocamera reale o condivisione esterna. Complessità media; test scatto, salvataggio, esposizione, cancellazione e spazio locale.

### DT-038 · Spettacoli interattivi
🔵 Concetto approvato. P9, priorità normale proposta. Concerti, saggi di danza, sfilate, costumi, musica originale, scenografie, inviti e pubblico PNG; integra DT-054/055. Complessità alta; test partecipazione, animazioni, audio, inviti e interruzione.

### Consolidamento DT-051 / DT-052
Un unico filone di sviluppo scolastico sotto DT-052, con DT-051 mantenuto come riferimento storico collegato (non cancellato). Conservare tutte le materie e tipologie già proposte, distinguendo quelle approvate dalle estensioni ancora da confermare; P1 varietà, P2 storico, P5 progressione. Nessun doppio sviluppo.

### DT-038 · Piscina pubblica — integrazione 28/12/2026
Richiesta utente: piscina con nuoto condiviso; proposta di scivoli, trampolini, lettini e spogliatoi, animazioni e accessi coerenti. P9, priorità normale proposta, complessità media-alta, costo esterno stimato zero; dipendenze DT-014/055/049. Test ingresso/uscita, nuoto, collisioni, interruzione e touch. Ubicazione da definire; sviluppo non autorizzato da questa registrazione.

### DT-041/054 · Amicizie e inviti autonomi — integrazione 28/12/2026
Richiesta utente: i PNG decidono autonomamente se accettare amicizia e inviti a giocare; risposte contestuali sì/no/più tardi o alternativa, iniziativa reciproca e crescita della relazione attraverso attività condivise. Rispetto del rifiuto senza penalità o pressione, protezioni DT-050 invariate. P8, priorità alta proposta, complessità media-alta, costo esterno stimato zero; dipendenze dialoghi, routine e persistenza P2. Test accettazione/rifiuto, impegni, alternative, inviti spontanei, salvataggio e regressione. Sviluppo da pianificare e collaudare.


### DT-061 · Carriera musicale originale · 28/12/2026
💡 Richiesta utente: professione cantante, gruppi immaginari, creazione del proprio gruppo, prove, coreografie, registrazione di brani originali e concerti. Integra DT-028/038/056, senza duplicare gli spettacoli. P5 formazione e professione, P9 studio e palco; priorità normale proposta, complessità alta, costo esterno stimato zero con contenuti originali locali. Test prove, esibizione, animazioni, audio, progressione e salvataggio.

### DT-062 · Creatori di video virtuali · 28/12/2026
💡 Richiesta utente: YouTuber immaginari e professione di creatore di video, studio, registrazione di scene virtuali e popolarità esclusivamente nel gioco. Integra DT-056/060; P5 professione, P9 studio, priorità normale proposta, complessità media-alta, costo esterno stimato zero. Nessuna videocamera reale, piattaforma esterna o pubblicazione reale. Test registrazione simulata, salvataggio locale e privacy.

Regola confermata dall'utente per entrambe: nomi, identità, grafica, abiti, musica, coreografie e contenuti originali; non riprodurre artisti, gruppi o creator reali, né usare nomi o marchi reali come identità dei PNG. Eventuali nomi di fantasia da verificare prima dell'uso definitivo. Registrazione idee, non autorizzazione allo sviluppo specifico.

### DT-049/050/053 · Avanzamento 1.2.4 · 28/12/2026

Prima tranche P1 implementata e collaudata automaticamente: voce entro 150 unità nello stesso ambiente, dialoghi con sette PNG (quattro amici, Lino e due lavoratori), rifiuto del bambino agli inviti di accompagnamento e gioco pubblico animato con Lino, interazioni sul lavoro contestuali. In auto chat solo con il passeggero. Non ancora implementati surf in compagnia, equipaggiamento individuale, relazioni persistenti, sottostanze o nuovi lavori. I lavoratori per ora non sono selezionabili come accompagnatori neppure a turno concluso. Stato: 👤 collaudo utente della tranche. Nessun costo esterno.


### DT-063 · Villa segreta e geometrie impossibili · 28/12/2026
💡 Richiesta utente: interni fantascientifici molto più grandi dell'edificio esterno e accessi a luoghi improbabili. Proposte da valutare: corridoio infinito, porte/portali verso isole sospese e pianeti, antigravità, laboratorio del tempo con scenari alternativi, foresta interna e città sommersa; esplorazione non spaventosa, enigmi e sblocco progressivo. Conservare missione chiave/diario/gemma/corona e premio unico. P2 predisposizione ambienti indipendenti e transizioni con ID (DT-053), P6 proposta prototipo villa, P9 mondi aggiuntivi; priorità normale proposta, complessità alta, costo esterno stimato zero con grafica e contenuti originali locali. Uscita sempre disponibile, ritorno alla porta corretta, nessuna perdita di inventario o progressi, caricamento selettivo e prestazioni mobile. Test transizioni, ritorno, salvataggio, enigmi, premio unico e regressione. Idee e pianificazione da approvare; nessuno sviluppo avviato.


### DT-063 · Approvazione 28/12/2026
🔵 Utente approva sviluppo e pianificazione P2/P6/P9 della villa impossibile, priorità normale. Conservare missione esistente, prevedere portali, mondi originali e ritorno sicuro. Diario dell'esploratore proposto come estensione per mappe, indizi, creature e scoperte persistenti; dettagli da definire. Nessuna spesa autorizzata; implementazione e test da eseguire.


### DT-056 · Incarichi professionali esterni · 28/12/2026
💡 Richiesta utente: polizia con indagini esterne e consegna pizze a domicilio. Integra DT-028/029/035/056/057 senza duplicati. Proposte: pattuglie, indizi, testimoni, misteri non violenti; preparazione, trasporto e consegna pizze; estensione a soccorritore, vigile del fuoco, corriere, tassista, giardiniere, meccanico e fotografo. Incarichi variabili, telefono virtuale, destinazione su mappa, azioni contestuali, compenso unico e annullamento senza penalità. P5 priorità alta proposta, P8 routine e richieste autonome; dipendenze P2 persistenza, P3 mobilità, P4 economia. Complessità alta, costo esterno stimato zero. Test generazione, percorsi, completamento, annullamento, premi non duplicabili e regressione. Estensioni e pianificazione da approvare; nessuna implementazione.


### DT-056 · Approvazione incarichi professionali esterni · 28/12/2026
🔵 Utente approva polizia con indagini non violente, consegne pizze, professioni esterne aggiuntive e sistema di incarichi dinamici descritti nel registro IDEAS.md. Priorità alta; P5 incarichi, P8 richieste e routine autonome. Dipendenze P2 persistenza, P3 mobilità, P4 economia. Telefono virtuale, destinazioni, azioni contestuali, compenso unico e annullamento senza penalità. Sviluppo autorizzato secondo roadmap, non ancora implementato né collaudato. Costo esterno stimato zero, nessuna spesa autorizzata.


## Approvazione cumulativa di otto proposte · 28/12/2026
🔵 L'utente autorizza esplicitamente lo sviluppo delle seguenti estensioni secondo la roadmap, mantenendo requisiti, priorità e dipendenze già registrati:
- DT-061: carriera musicale, gruppi immaginari, prove, brani e coreografie originali, concerti; P5/P9, normale.
- DT-062: creatori video immaginari, studio e contenuti virtuali esclusivamente locali; P5/P9, normale.
- DT-038: piscina pubblica con scivoli, trampolini, lettini, spogliatoi e nuoto condiviso; P9, normale.
- DT-041/054: amicizie, consenso, inviti autonomi e alternative dei PNG; persistenza P2, P8, alta.
- DT-063: diario dell'esploratore con mappe, indizi, creature e scoperte persistenti; predisposizione P2, attivazione P6/P9, normale.
- DT-024/036: cura, accessori, guinzaglio, autonomia, addestramento positivo e cura portatile degli animali; P7 con inventario P2.
- DT-021/055: personalizzazione avanzata della corporatura, indipendente dal genere, abiti adattabili, nessun vantaggio o giudizio sul corpo; P1/P2/P4, alta.
- DT-023/034: colori, LED e decorazioni estetiche dei veicoli, anteprima e persistenza individuale; P3/P9, normale.
Questa approvazione prevale sui precedenti stati di proposta per il perimetro elencato. Nessuna nuova implementazione o prova attestata. Rispettare collaudi intermedi, sicurezza minori, originalità, modalità singola e autorizzazione permanente al deploy dopo test. Costi esterni stimati zero; nessuna spesa, servizio esterno, multiplayer o prototipo P3.1 autorizzati. Ubicazioni e dettagli tecnici ancora da definire secondo roadmap.


### DT-064 · Emergenze cittadine simulate · 28/12/2026
💡 Richiesta utente: pattuglie di polizia e controlli, ambulanze per incidenti, investimenti simulati e infortuni al parco, pompieri per recupero gatti e piccoli incendi; eventi autonomi e professioni giocabili. Integra DT-035/045/056/057 senza duplicare gli incarichi. Proposta: eventi occasionali non traumatici, nessun sangue, decesso o danno permanente, esito positivo, partenza dalla sede, sirene/lampeggianti, precedenza sicura, arrivo, intervento animato, eventuale trasporto e rientro; niente ricompense per provocare incidenti. P3 viabilità e precedenze, P5 incarichi giocabili, P8 eventi e squadre autonome. Priorità alta proposta, complessità alta, costo esterno stimato zero. Dipendenze navigazione, collisioni, ospedale, polizia, caserma, persistenza, economia. Test frequenza, dispatch, percorsi, precedenza, arrivo/rientro, interventi, assenza di blocchi, premi unici e regressione mobile. Sviluppo specifico da approvare.


### DT-064 · Approvazione 28/12/2026
🔵 Utente approva lo sviluppo delle emergenze cittadine simulate secondo pianificazione: P3 viabilità e precedenze, P5 professioni e interventi giocabili, P8 eventi occasionali e squadre autonome di polizia, ambulanza e pompieri. Priorità alta. Confermati tutti i requisiti registrati, inclusi esiti positivi, assenza di contenuti traumatici, nessuna ricompensa per provocare incidenti, partenza/intervento/rientro coerenti. Ubicazione caserma da definire. Costo esterno stimato zero; nessuna spesa autorizzata. Sviluppo autorizzato, implementazione e collaudo ancora da effettuare.


### DT-041 / DT-053 · Ampliamento dialoghi professionali · 29/12/2026
Richiesta utente a seguito del PASS generale 1.2.4: ampliare gli argomenti dei PNG lavoratori. Proposta P1, priorità alta: ruolo, mansione attuale e turni, informazioni specifiche del luogo e servizi disponibili, domande pertinenti e sinonimi/refusi, risposte variabili senza inventare servizi giocabili. Polizia: pattugliamenti, indicazioni città, oggetti smarriti e indagini; supermercato: prodotti, prezzi, posizione articoli e offerte; futuri lavoratori ospedale e pizzeria: visite/assistenza simulata e ordini/ingredienti/consegne. In P5 collegare «Posso aiutarti?» alle missioni DT-056, in P8 ai turni effettivi. Dipendenze DT-041/053/056/064; complessità media, costo esterno stimato zero. Test pertinenza, varietà, disponibilità e fallback, privacy, distanza e regressione. Requisito richiesto; proposta di estensione da approvare, non implementato.

### DT-065 · Baia delle stelle B5: comandi e attività contestuali · 29/12/2026
Richiesta utente: sostituire Salta in acqua con Nuota e/o Schizza; giocare con altri PNG e costruire castelli di sabbia. Integra DT-046 (comando contestuale), DT-049 (attività condivise), DT-055 (coerenza ambientale), DT-038 (svago) e DT-050 (consenso e protezioni minori). Proposta P1 alta: mantenere joystick direzionale, Salta a terra, Nuota (bracciate/accelerazione) e Schizza (animazione di spruzzi) in acqua, Surfa su tavola, senza conflitti con veicoli e interazioni; castello di sabbia in più stadi usando secchiello/paletta, gioco condiviso con PNG vicini previo consenso, raccogliere conchiglie e cocchi presso palme DT-055, senza sottrarre inventario altrui. P8/P9 normale: beach volley, racchettoni, ricerca tesori, picnic/lettura/relax su asciugamano, gelato e merenda, gare di nuoto amichevoli, materassini e surf condiviso, inviti spontanei dei PNG secondo DT-054. Attività coerenti con spazio del lotto, oggetti visibili, animazioni, interruzione sicura, ritorno a riva e protezioni minori. Espansioni di strutture non autorizzate. Complessità media-alta, costo esterno stimato zero. Test transizione terra/acqua/tavola, comandi joystick/touch, spruzzi, castello progressivo, consenso e attività condivise, inventario senza duplicati, ritorno a riva, regressione mobile. Requisiti richiesti e proposte aggiuntive da approvare; sviluppo non avviato.


### DT-041/053 e DT-065 · Approvazione 29/12/2026
🔵 L'utente approva l'intero pacchetto del 29/12/2026: ampliamento dialoghi professionali, controlli contestuali Nuota/Schizza/Surfa, castelli di sabbia, attività condivise e tutte le proposte aggiuntive per la Baia delle stelle (beach volley, racchettoni, esplorazione, picnic/relax, giochi in acqua e inviti spontanei). P1 priorità alta, P5 incarichi professionali, P8/P9 estensioni secondo roadmap. Nessuna spesa o multiplayer autorizzati. Sviluppo autorizzato; implementazione e collaudo da eseguire.

### DT-066 · Bosco: raccolta, natura ed esplorazione · 29/12/2026
💡 Richiesta utente: raccolta di funghi e fiori e ulteriori attività nel bosco. Integra DT-027 (esplorazione, campeggio e picnic), DT-014 (mappa 10×10), DT-030 (stagioni), DT-049/054 (attività sociali), DT-063 (diario esploratore), DT-055 (coerenza ambientale). Proposte: funghi esclusivamente immaginari del gioco, raccolta in cestino con animazione, senza identificazione o consumo di funghi selvatici reali; in-game fiori raccoglibili e bouquet decorativi, pigne e foglie; osservazione di uccelli e altri animali senza disturbarli, seguire tracce, passeggiate e sentieri con bivii, caccia ai tesori naturali, fotografare animali e piante, completare diario/album, picnic e campeggio, raccogliere rifiuti simulati e riportarli nei cestini. Variazioni stagionali e ricrescita non istantanea; attività individuali o con PNG consenzienti, protezioni minori invariate. P3 predisposizione sentieri nella mappa, P2 inventario/diario, P9 realizzazione (P8 inviti/routine), priorità normale proposta; complessità media-alta, costo esterno stimato zero. Test raccolta per prossimità, animazione, inventario senza duplicati, ricrescita, stagioni, navigazione/collisioni, ritorno sicuro, diario e regressione mobile. Nuovi dettagli da approvare; gioco invariato, nessuna nuova edificazione autorizzata.


### DT-066 · Approvazione e generazione dinamica delle risorse · 29/12/2026
🔵 L'utente approva la proposta del bosco e richiede piccoli gruppi di funghi immaginari in posizioni selezionate casualmente, che scompaiono dopo la raccolta; stesso comportamento per fiori e altri elementi naturali raccoglibili. Criteri proposti: punti idonei nei lotti boschivi (radure/sottobosco, mai su carreggiate, ostacoli o edifici), gruppi di quantità variabile; raccolta per prossimità con animazione, aggiunta all'inventario individuale una sola volta e rimozione dell'elemento raccolto; il gruppo scompare quando esaurito. Ricomparsa dopo intervallo variabile, eventualmente in un diverso punto idoneo, secondo disponibilità e stagione; persistenza locale dello stato e dei tempi per impedire duplicazioni con ricaricamento. Frequenza, quantità e rarità da calibrare; mantenere prestazioni mobile, navigazione e protezioni minori. Estendere lo stesso sistema a fiori, pigne, foglie, conchiglie e tesori dove coerenti. P2 schema dati e inventario, P3 mappa/sentieri, P9 raccolta dinamica; priorità normale, costo esterno stimato zero. Test casualità controllata, punti validi, raccolta parziale/totale, scomparsa, ricomparsa, persistenza/riprova, inventario senza duplicati e regressione. Sviluppo del perimetro approvato autorizzato secondo roadmap; implementazione e collaudo non avviati.


### DT-025 / DT-031 / DT-066 · Filiera raccolta, commercio e cucina con ricettario · 29/12/2026
L'utente conferma la proposta DT-066 e propone di poter vendere o cucinare il raccolto, sviluppando un sistema di preparazione dei pasti con ricette da imparare e ingredienti da reperire. Integra i filoni DT-025 (spesa/cucina), DT-031 (economia), DT-027 (coltivazione), DT-055 (coerenza/animazioni), DT-056 (professioni) e DT-066, senza nuovo ID duplicato. Proposta: ingredienti acquistati al supermercato, coltivati nell'orto o raccolti in punti naturali raggiungibili; ogni ricetta ha quantità, utensili e passaggi, ricettario con stato conosciuta/da imparare, ricette apprese da libri, scuola, cuoco o PNG, livelli semplici e feedback senza penalità. Cucina interattiva (lavare, tagliare, mescolare, impastare, cuocere, impiattare) con animazioni e oggetti impugnati; prima di iniziare verifica ingredienti, consumo una sola volta e produzione porzioni, annullamento senza duplicazioni; frigo/dispensa, conservazione e condivisione/picnic, possibilità di consumo o vendita a negozio/mercato virtuale con prezzo e credito trasparenti, vendere quantità selezionate e no denaro reale. Materiali non alimentari (fiori/pigne/foglie) possono essere scambiati con bottega o usati come decorazioni, non cucinati. Funghi e risorse inventati esclusivamente nel mondo di gioco: solo ingredienti virtuali espressamente abilitati alle ricette, nessuna identificazione, raccolta o consumo di funghi selvatici reali. Esempi di ricette virtuali: pizza, insalata di frutta, zuppa ai funghi fantastici. P2 inventario, ricettario, transazioni e persistenza; P4 commercio/cucina domestica e ingredienti comprati; P5 professione cuoco e apprendimento; P8 pasti condivisi/routine; P9 integrazione con risorse del bosco e della spiaggia DT-066/065. Priorità alta proposta per base P4, normale per estensioni, complessità alta, costo esterno stimato zero. Test reperimento, sblocco ricetta, quantità e saldo coerenti, animazioni/interruzione, ricetta completata una sola volta, vendita, conservazione/ripristino, accessibilità touch e regressione. Proposta nuova da approvare; nessuna modifica al gioco.


### DT-067 · Educazione alla sicurezza alimentare: funghi immaginari ed emergenza simulata · 29/12/2026
💡 Richiesta utente: funghi tossici visibilmente diversi da quelli buoni, malessere se utilizzati in ricette e poi consumati o mangiati direttamente, ambulanza e assistenza ospedaliera; nessun avviso automatico preventivo, apprendimento dall'esperienza. Integra DT-066, DT-025/031, DT-050 e DT-064. Proposta: specie interamente inventate, distinguibili come oggetti del gioco, senza associazione fra colori/forme e commestibilità di funghi reali; ricettario o dialogo facoltativo con esperto del gioco, nessun alert invasivo al momento della raccolta. Un ingrediente virtuale non idoneo rende il piatto non idoneo; malessere al consumo, non alla raccolta o cottura. Piatto non vendibile né distribuibile ai PNG; nessun premio per assaggiare/provocare malessere. Evento non traumatico: avatar si sente male, ambulanza simulata con percorso e trasporto, valutazione del medico e cure animate generiche, ripresa completa senza conseguenze permanenti. L'utente ha menzionato la lavanda gastrica: proporre cura stabilita dal medico virtuale senza mostrare procedura clinica né renderla automatica. Dopo l'evento, dialogo educativo del medico e nota nel diario: nella realtà non assaggiare funghi selvatici e non riconoscerli dall'aspetto; chiedere a un adulto/esperto qualificato. Eventuali nuovi tentativi non danno vantaggi, nessuna penalità sproporzionata. P2 stato ingredienti/ricette e diario; P4 cucina e tracciabilità; P8 emergenze DT-064; P9 bosco. Priorità normale proposta, complessità alta, costo esterno stimato zero. Test raccolta, ingrediente idoneo/non idoneo, cottura senza consumo, consumo accidentale, blocco vendita/condivisione, dispatch ambulanza, arrivo, cura generica, ripresa e persistenza senza duplicazioni/regressione. Proposta da approvare, non implementato.


### DT-067 · Approvazione 29/12/2026
🔵 L'utente approva la proposta su sicurezza alimentare e soccorso simulato nel bosco con specie interamente immaginarie, cure generiche non traumatiche, feedback educativo e nessun incentivo a provocare malessere. P2/P4/P8/P9 secondo roadmap e dipendenze; sviluppo autorizzato nel perimetro approvato, non ancora implementato o collaudato.

### DT-050 · Estensione: apprendimento dalle conseguenze quotidiane · 29/12/2026
Richiesta utente: estendere il modello educativo DT-067 alle altre azioni. Integra DT-050 già approvata, DT-035/045/058 (viabilità), DT-064 (soccorsi), DT-025 (cucina), DT-024/036 (animali), DT-027/066 (natura), DT-031 (economia), DT-041/054 (relazioni e privacy), DT-030/037 (routine). Proposte: attraversamento in sicurezza e rispetto precedenze/limiti (veicoli rallentano e vigile spiega, niente incidenti incentivati); spiaggia/piscina (rispetto aree balneabili, bagnino invita a rientrare senza simulazioni pericolose); cucina (ordinare, igiene, piatti bruciati come errore reversibile, fornello spento automaticamente in situazioni rischiose); animali (cura, guinzaglio e bisogni, animale si allontana gentilmente se non vuole giocare); ambiente (rifiuti nei cestini, riciclo, raccolta responsabile, cura piante); economia (scelta acquisti nei limiti del budget virtuale, nessun debito); relazioni (cortesia, rispetto del no, turni, restituzione oggetti smarriti, privacy e scelta di non condividere dati personali); casa (riordinare, spegnere luci inutili, preparare zaino, responsabilità senza punizioni); scuola (errori con spiegazione e tentativi illimitati, nessuna penalità economica). Motore riutilizzabile: regola contestuale, azione, conseguenza reversibile/non traumatica, feedback breve da PNG o diario, opportunità di rimediare; rinforzo positivo per azioni sicure, nessun premio per provocare incidenti, nessuna incentivazione a sperimentare rischi reali, nessuna procedura pericolosa. Niente popup inutili nelle normali attività, protezioni preventive per rischi gravi. P2 storico di apprendimento locale opzionale, P3 mobilità, P4 cucina/economia, P5 scuola/lavoro, P7 animali, P8/P9 relazioni, ambiente, vita quotidiana e svago. Priorità normale proposta; alta per protezioni minori già approvate. Complessità medio-alta, costo esterno stimato zero. Test feedback contestuale, rifiuto, correzione, ripetizioni, prevenzione incidenti, nessuna penalità sproporzionata, nessun vantaggio per provocare rischio e regressione. Nuove proposte da approvare; nessuna modifica al gioco.


### DT-050 · Approvazione estensione educativa 29/12/2026
🔵 L'utente approva integralmente l'estensione educativa trasversale, compreso diario delle esperienze locale, apprendimento mediante conseguenze reversibili, rinforzo positivo, feedback contestuale e protezioni preventive per rischi gravi. P2/P3/P4/P5/P7/P8/P9 secondo roadmap e dipendenze; nessun costo esterno. Sviluppo autorizzato nel perimetro approvato; implementazione e collaudo da eseguire.


### DT-025/031/066 · Approvazione pacchetto cucina, ricette e commercio · 29/12/2026
🔵 L'utente approva il pacchetto completo: vendita delle risorse ammesse raccolte nel bosco e negli altri ambienti, ingredienti reperibili mediante raccolta, coltivazione e acquisti, ricettario con apprendimento progressivo, dispensa/frigorifero, preparazione animata dei pasti e consumo/condivisione delle pietanze idonee. Integrati DT-067 e DT-050 per la sicurezza alimentare e l'apprendimento contestuale. P2/P4/P5/P8/P9 secondo dipendenze; priorità alta P4, normale per le successive estensioni; costo esterno stimato zero. Implementazione e collaudo ancora da eseguire.

### DT-065/055/041/053 · 1.2.5 candidata
🧪 Implementata prima tranche P1: acqua, castello di sabbia, gioco a palla con amici disponibili, cocco/conchiglia esterni e conversazioni dei lavoratori. Prove in corso; altre attività di spiaggia, missioni professionali e salvataggio persistente rimangono nei cicli approvati.

🟢 1.2.5: prima tranche DT-065/055/041/053 collaudata automaticamente. Collaudo utente ed estensioni successive ancora aperti. BUG-013 corretto e verificato in CI.


### DT-049/042/047 · Accompagnatori reattivi al contesto · 29/12/2026
💡 Segnalazione e richiesta utente dopo PASS 1.2.5: mentre seguono il giocatore, i PNG non devono restare immobili quando il giocatore si ferma o intraprende attività; in acqua rispondere agli spruzzi con spruzzi giocosi o allontanarsi leggermente, fare surf insieme, sulla strada fischiettare o compiere gesti spontanei. Integra DT-049 (surf condiviso e attrezzatura autonoma già previsto), DT-042/047 (seguito e animazioni), DT-065 (spiaggia), DT-055 (coerenza), DT-050/054 (consenso e autonomia). Proposta P1, priorità alta: stato reattivo del solo accompagnatore effettivo, variazione fra imitazione, iniziativa autonoma e rifiuto gentile; acqua: nuoto, schizzo di risposta con intervallo oppure allontanamento breve sempre in area valida, surf su tavola individuale con rientro a riva e ritorno al nuoto; terra: durante sosta guarda intorno, saluta, stira, fischietta con effetto non musicale discreto/non ripetitivo oppure altro gesto adeguato (solo marciapiede per attività prolungate, libera carreggiata senza perdere seguito). Spiaggia/parco/prato: gesti e giochi pertinenti e partecipazione alle attività disponibili previo consenso, senza modificare inventario/saldo del giocatore né duplicare PNG. Interrompere all'avvio del movimento, cambio attività, «Aspetta qui», auto, porta/viaggio rapido o perdita di contatto; rispettare collisioni, distanze, comportamento individuale, nessun pericolo o azione fuori contesto. P2 inventari individuali persistenti; P8/P9 estensione a spazi e attività nuove già approvate. Complessità medio-alta, costo esterno stimato zero. Criteri test: tutti e quattro gli amici, schizzo/reazione/rifiuto con variabilità, nessun effetto fuori acqua, tavole distinte, rientro, attesa attiva, cambio contesto e interruzione, traffico, collisioni, inventari e regressione touch. Proposta integrativa da approvare; nessun nuovo codice DT necessario per evitare duplicati.


### DT-049/042/047 · Approvazione accompagnatori reattivi · 29/12/2026
🔵 Approvato il pacchetto completo proposto: risposta contestuale autonoma agli spruzzi, surf con tavola individuale, gesti spontanei e attesa attiva, partecipazione alle attività disponibili con autonomia e consenso. P1 priorità alta, prima dell'ampliamento scuola; P2 inventari persistenti, P8/P9 estensioni ambientali e sociali. Nessun costo esterno. Collaudi da eseguire.

### DT-049/042/047 · Avanzamento candidata 1.2.6
🧪 Implementazione P1 delle reazioni contestuali e del surf individuale, attesa attiva, gesti e commenti passeggero; non modifica inventario/saldo. Collaudi da concludere. Per gli accompagnatori negli interni e per inventari e attività future restano le dipendenze P2/P8/P9.

🟢 Prima tranche DT-049/042/047 1.2.6: collaudo automatico superato; collaudo utente e ulteriori estensioni P2/P8/P9 aperti.

### DT-042/049 · Seguito negli edifici · 29/12/2026
🔵 Richiesta esplicita nel collaudo 1.2.6: l'amico che segue deve accompagnare il giocatore anche attraverso le porte, negli interni delle 16 location già presenti e all'uscita. Integra DT-042/049 senza duplicare ID; patch P1, priorità alta, prima di scuola. Camminata con ostacoli e distanza, unico PNG e chat nello stesso locale, «Aspetta qui» e rientro autonomo in sicurezza. Viaggio rapido separato dalle porte reali; sottostanze, inventari individuali persistenti e nuove attività interne restano P2/P8/P9. Complessità media, nessun servizio o costo esterno. Collaudi porte, movimento, collisioni, chat, rientro e regressione.

### DT-042/049 · 1.2.7 · Seguito negli interni
🟢 Prima implementazione su tutte le 16 stanze esistenti, [test automatici PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52504322944). Un solo amico, stesso stato tra porta/interior/uscita, camminata con ostacoli per corsie, «Aspetta qui» e rientro, chat per luogo. Viaggio rapido mantiene interruzione, sottostanze e ampliamenti futuri restano P2/P8/P9. Collaudo utente da eseguire.


### DT-068 · Navigazione intelligente mediante tocco e destinazione · 29/12/2026
💡 Richiesta utente: click/tocco su area libera del mondo (non pulsanti) per raggiungere il punto lungo il percorso praticabile più breve; collegamenti fra ambienti e destinazioni auto comportano spostamento reale con accompagnatori e mezzi disponibili. Integra DT-017/035/042/045/053/063. Proposta P1 priorità alta: navigazione pedonale con grafo/A*, ostacoli, destinazione irraggiungibile segnalata, joystick e annullamento immediato, distinzione tap da trascinamento/interazioni; P2 transizioni porte e ambienti; P3 itinerari multimodali, salita/discesa, posti disponibili, parcheggi, corsie e precedenze, ricalcolo se bloccato; P8 routine e accompagnatori consenzienti. Nessun salto istantaneo ordinario. P9 proposta separata: teletrasporto sbloccabile mediante tecnologia originale della Villa segreta, animazioni partenza/arrivo, destinazioni valide e regole accompagnatori da definire, senza aggirare accessi o missioni. Complessità alta, costo esterno stimato zero. Test touch, mouse, joystick, ostacoli, porte, destinazioni non raggiungibili, accompagnatori, traffico, annullamento e regressione mobile. Pianificazione e sviluppo da approvare; nessuna implementazione.


### DT-068 · Approvazione 29/12/2026
🔵 Utente approva sviluppo e pianificazione della navigazione intelligente. Priorità alta. P1 tocco/click su mondo libero, percorso praticabile più breve, ostacoli e annullamento immediato tramite joystick; P2 transizioni reali tra ambienti e porte; P3 itinerari con mezzi disponibili, salita/discesa, parcheggi, corsie e precedenze; P8 integrazione completa accompagnatori consenzienti e routine PNG. I collegamenti e le destinazioni auto devono produrre tragitti reali, non salti istantanei. P9 teletrasporto sbloccabile con animazioni originali, distinto dalla navigazione ordinaria, dettagli e accessi da definire. Confermati criteri di test e dipendenze in IDEAS.md; costi esterni stimati zero, nessuna spesa autorizzata. Sviluppo autorizzato, non ancora implementato né collaudato.

### DT-049/042/047 · Partecipazione contestuale degli accompagnatori negli interni · 29/12/2026
💡 Richiesta utente (screenshot villa 1.2.7: giocatore prepara la colazione, Sofia rimane vicina senza partecipare): programmare la partecipazione dei PNG agli eventi interni con animazioni variabili e adatte al contesto. Estensione di DT-049/042/047, collegata a DT-055 (coerenza), DT-054 (iniziativa sociale), DT-050 (consenso e privacy), DT-068 (navigazione). Nessun nuovo codice duplicato. Proposta priorità alta in P1: motore riutilizzabile per eventi di attività del giocatore (inizio, progresso, completamento, interruzione), scelta di un ruolo contestuale fra collaborazione, partecipazione parallela, osservazione/commento, attività autonoma pertinente o attesa/rifiuto; variazione per personaggio, contesto e azioni recenti, tempi sfalsati e alternanza, evitando sincronizzazione e ripetizione. Passaggio graduale alla postazione raggiungibile libera tramite percorsi esistenti, distanza e orientamento coerenti, profondità ordinata ai piedi, due braccia, props virtuali distinti e gesti animati; senza alterare denaro, inventari o progressi del giocatore. Proporre collaborazione esplicita, ma attività innocue già compatibili con il seguito possono iniziare spontaneamente; rispetto di «Aspetta qui», «Ferma», cambio stanza, uscita, movimento/DT-068, rifiuto e attività private; in bagno o durante cure personali attesa discreta fuori dalla zona, niente accesso ad aree riservate, nessuna attività professionale o sanitaria non autorizzata. Se la postazione è occupata o irraggiungibile sceglie alternativa/attesa senza teletrasporto o duplicazione. Persistenza e attrezzatura individuale P2; cucina, spesa e pasti effettivi P4 DT-025/031; scuola e professioni P5 DT-052/056; animali P7 DT-024/036; iniziativa/inviti/routine, eventi condivisi più ricchi P8 DT-054; nuovi locali e svago P9. P1 pilot Villa moderna (colazione e azioni domestiche), Scuola insieme a evoluzione DT-052, poi un ambiente alla volta nella revisione DT-055, senza rinviare la scuola già approvata. Un accompagnatore effettivo nella versione corrente; espansione numerica non parte della proposta. Complessità medio-alta, costo esterno stimato zero, animazioni locali originali senza servizi esterni. Accettazione: per ogni ambiente e attività supportata almeno due alternative pertinenti ove sensato, percorso libero, nessun oggetto/PNG duplicato, rispetto privacy/collisioni/ordine prospettico, ripresa seguito e interruzione, nessun effetto indebito su saldo/zaino/esiti, touch e tastiera, regressione esterni/acqua/auto. Proposta da approvare; nessun codice modificato. Il precedente collaudo utente 1.2.7 completo non è dichiarato PASS sulla sola base dello screenshot.

### DT-014 · Approvazione e precedenza operativa 29/12/2026
🔵 Confermato ampliamento 6×6 → 10×10 come programmato, priorità primaria 🔴; anticipato da P3 al prossimo intervento P1. Conservare i 36 lotti esistenti, aggiungerne 64 prevalentemente liberi, estendere il bosco e raccordare le strade, mantenere i 16 edifici e gli altri ambienti attuali, aggiornare atlante e limiti del mondo; evitare nuove costruzioni non previste, posizioni duplicate o regressioni. Tracciato tecnico da definire in sviluppo secondo vincoli; costo esterno stimato zero. Criteri di accettazione: 100 lotti navigabili secondo tipo, raccordi continui, traffico e PNG, collisioni, prestazioni mobile, regressione dei luoghi esistenti e ripristino. Sviluppo successivo da eseguire.

### DT-049/042/047 · Approvazione partecipazione agli eventi interni 29/12/2026
🔵 Approvato integralmente il pacchetto proposto e la matrice delle 16 location, motore contestuale e ruoli/animazioni variabili, privacy, interruzione, postazioni libere e nessun impatto indebito su saldo o inventario. Priorità alta dopo l'ampliamento DT-014, con pilot Villa moderna e Scuola e revisione DT-055, quindi estensioni P2–P9 secondo dipendenze già definite. Sviluppo non avviato, collaudo da eseguire.

### 29/12/2026 · DT-014 · 1.3.0 candidata
Griglia 10×10 (100 lotti, 64 aggiunti senza edifici), coordinate dei 36 lotti e dei 16 edifici mantenute. Raccordi F2–A2, C6–C1 e F6–A1 conservati e prolungati fino a J2, C10 e J10; nuovo anello boschivo tra il raccordo est, il diagonale e quello sud. Atlante ridimensionato e coordinate dei lotti visibili; rendering degli alberi indicizzato per lotto. Modalità singola, scorciatoie della mappa esistenti, traffico urbano e interazioni mantenuti. DT-068 (navigazione fisica automatica) separata. Nessun servizio o costo esterno. Il nuovo tracciato è una scelta tecnica reversibile. Collaudo automatico superato; deploy da verificare.

🟢 [Collaudo automatico GitHub Actions](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52516232145) completato con successo sulla candidata `504d93c9fd0e63284b25608d56a261a542679f26`: codice e test immutati nel successivo aggiornamento documentale. Collaudo utente non ancora eseguito; deploy da verificare.

### 29/12/2026 · DT-014 · pubblicazione 1.3.0 e patch grafica 1.3.1
🚀 1.3.0 pubblicata (merge `72a7f4b9176ce0c876acc39fdefc280cf127d4fb`, [deploy Pages PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52516562264)). Verifica online in Chrome: avvio, titolo, atlante 100 lotti e accesso J10 con raccordo A1 funzionanti. Nel controllo visivo rilevate quattro etichette duplicate sovrapposte ai codici dei lotti. La candidata 1.3.1 elimina queste scritte ridondanti, mantenendo la legenda dei tre raccordi. Nessun cambiamento a mappa, traffico, collisioni o gioco. Regressione automatica della patch superata; collaudo utente iPhone e prestazioni su dispositivo reale non eseguiti.

🟢 [1.3.1: PASS completo Node e Chromium](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52516957663) sul commit `347029025db4dcfcebe625484c1843d5910f262f`: raster, geometria, 100 lotti, 16 edifici, atlante, raccordi da tastiera, touch, spiaggia, interni, accompagnatori, chat e regressione. Deploy da verificare. Ripristino: 1.3.0 `72a7f4b9176ce0c876acc39fdefc280cf127d4fb`; 1.2.7 `822a4ad64e6e18f2d3efd944167bd8982e30e843`.

### 29/12/2026 · DT-014 · pubblicazione definitiva 1.3.1
🚀 Pubblicata su main, merge `9c74186a3cf671d0e8f38d890af574df85b2c3e3`, [deploy GitHub Pages PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52517258767). Verifica Chrome desktop online: titolo e avvio 1.3.1, apertura menu Mappa, 100 lotti, 16 pulsanti edificio, nuovi accessi e legenda J2↔A2, C10↔C1, J10↔A1; controllo visivo della correzione delle sovrapposizioni delle etichette superato. [Gioco](https://zuzzurellone76.github.io/DreamTown-RP/?v=1.3.1). 👤 Collaudo utente mirato ancora aperto: guida sui tre raccordi nei due sensi, esplorazione nuovo bosco, fluidità su iPhone reale (FPS non misurati), attività e accompagnatori. Prossimo sviluppo DT-068 secondo roadmap P1. Nessuna spesa, multiplayer invariato.

### 29/12/2026 · DT-014 PASS utente e ampliamenti DT-068/069/040/033

🟢 PASS utente DT-014 riferito alla 1.3.1, screenshot del 29/12/2026 con atlante 10×10 e 100 lotti visibili in ambiente iPhone. Collaudo generale accettato; singole manovre e FPS non misurati.

🔵 DT-068 (P1, prossima release, priorità alta): integrare direttamente nel prossimo aggiornamento il tap/click su qualunque punto/lotto dell'atlante 10×10, traducendo le coordinate scalate del canvas nel mondo. Selezionare destinazione, chiudere mappa, avviare tragitto fisico più breve praticabile con indicatore e annullamento immediato tramite joystick/tastiera; se edificio, raggiungere ingresso, se auto, destinazione su carreggiata o punto di sosta raggiungibile. Evitare acqua/ostacoli, gestire raccordi toroidali e zoom/dimensioni touch; destinazioni impossibili segnalate senza teletrasporto. Mantenere anche click sul mondo e pulsanti esistenti, integrando questi ultimi nel motore secondo le fasi già approvate. Accompagnatori e mezzi coerenti con disponibilità e fasi DT-068.

🔵 Estensione DT-014/015 (P1 dopo o insieme a DT-068, alta): fuori dal nucleo urbano sostituire i lunghi rettilinei e gli angoli a squadra con tracciati dolci e curve come il bosco originario, conservando tutti gli accessi, i tre raccordi J2–A2, C10–C1, J10–A1 e i 16 edifici, due corsie, collisioni, percorsi e prestazioni. Viabilità urbana squadrata invariata; prevedere l'urbanizzazione graduale in base allo sviluppo lotti, senza rettificare indiscriminatamente il bosco. Ricalcolo su unica geometria disegno/guida/atlante/pathfinding.

🔵 DT-069 — Fattorie e campagna: richiesta di popolare l'area campestre lontana dal centro con fattorie originali, raggiungibili tramite strade curve; P1/P3 collocazione esterna e accessi, senza saturare i lotti. Proposta tecnica (non vincolante): due fattorie pilota nella zona interna sud-est/campagna, ad esempio G8 e H7 se compatibili con percorsi e distanza reale anche attraverso i bordi; posizione e quantità da verificare in sviluppo. Campi, fienile/stalla, recinti e abitazione del contadino come scenografia iniziale; attività di orto e raccolta (DT-025/027/066), allevamento (DT-036), professione e vendita (P4/P5), cura animali (P7) e interazioni complete P9 da pianificare senza introdurre nuove meccaniche non approvate. Complessità media per esterni, alta per simulazione; costo esterno stimato zero.

🔵 DT-040/026/033 — assegnare una residenza effettiva unica a ogni personaggio singolo o a ogni nucleo familiare, senza duplicare case per membri della stessa famiglia. P1/P3 mappa: preservare le abitazioni e gli edifici esistenti, aggiungere case distanziate presso lotti raggiungibili (anche con parcheggi DT-018), distinguere assegnazioni di prova e residenze, roster dei PNG residenti senza contare presenze temporanee come nuovi nuclei. P2 modello dati ID personaggio/nucleo, casa principale e lotto; P6/P8 gestione, routine casa-lavoro e trasferimenti persistenti. Complessità medio-alta, costo esterno stimato zero.

🔵 DT-033 — estensione approvata come obiettivo, P2 schema proprietà/lotto e P6 attuazione: acquisto con monete virtuali di lotti edificabili liberi, costruzione/modifica di abitazione e trasferimento della residenza principale, senza confondere proprietà aggiuntive e casa principale; controllo occupazione, confini, accesso strada, saldo sufficiente, conferma/annulla e persistenza atomica. Proposta: selezionare lotto da atlante, visualizzare stato (libero/occupato/non edificabile), prezzo, anteprima casa e trasferimento; vecchia proprietà resta di proprietà salvo vendita separata. Prezzi, regole edificabili, numero di case, vincoli e design editor da definire prima di implementare l'economia. Nessun costo reale, nessuna cancellazione automatica delle abitazioni esistenti.

Criteri da collaudare: tap e mouse sul punto/lotto (incluse variazioni viewport e bordo), percorso del giocatore visibile senza salti, interruzione, ostacoli e auto, continuità raster e geometrica delle curve, corsie, traffico e PNG, titolarità e accesso delle residenze, fattorie raggiungibili lontane dal centro, conservazione dei lotti/16 edifici, regressione mobile. Per acquisto e trasloco: saldo, proprietà, doppio acquisto impossibile, annulla, salvataggi e migrazione. Nessun nuovo codice sviluppato né test eseguito in questo aggiornamento documentale.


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

### 29/12/2026 · DT-068 · 1.3.5

Estensione di DT-068. Guida automatica in coda. Il giocatore identifica il veicolo più vicino nella stessa corsia e adegua la velocità al distacco, anche in arresto e ripartenza. Scelta la variante di accodamento senza sorpasso automatico del giocatore.

### 29/12/2026 · DT-068 · 1.3.6

Auto → scelta del veicolo e del passeggero. Cammino visibile fino al bordo strada, portiera animata, salita solo all’arrivo di entrambi. Joystick per interrompere. Veicolo temporaneo, senza modifiche alla proprietà.

### 29/12/2026 · PET 1 · 1.4.0

DT-020/024/036 · Tre animali nella casa iniziale e uno in passeggiata, scelta utente. Adozione e cambio solo da Cuccioli. Sei esemplari già presenti, uno per specie con ID stabile, nome di fantasia e coccola interrompibile. Menu Animali con elenco, stato, lascia a casa e percorso verso Cuccioli. Salvataggio locale v1 limitato agli animali in questo browser. Nessun prezzo introdotto. Restano da definire eventuali ampliamenti o più individui della stessa specie.

### 29/12/2026 · PET · 1.5.0

DT-020/036 · Tre varianti grafiche per specie (18 esemplari), adozioni distinte, tre posti e un compagno attivo. Disegni Canvas, guinzaglio, esplorazione libera vicino al giocatore, richiamo, braccio, pappagallo sulla spalla con giro spontaneo o a comando. Gioca e tocca un punto libero vicino per il riporto. Rientro alla Villa moderna con tragitto pedonale e andature diverse oppure volo diretto. Salvataggi v1 letti come variante iniziale, v2 alla modifica. Movimento e rientro simulati in sessione, al riavvio gli animali congedati sono a casa.

💡 DT-070 · Il sentiero delle impronte. Al parco si nasconde un oggetto e si collabora con il cucciolo per trovarlo. Il cane annusa, il pappagallo segnala dall’alto, la tartaruga segue tracce di foglie senza limite di tempo. Solo obiettivi raggiungibili e sicuri, attività interrompibile, nessuna penalità. Priorità proposta 🟡 normale. Fattibilità media, dipende da DT-036, navigazione e parco. Nessun costo esterno previsto.

💡 Estensione DT-060 e DT-036 · Album delle prime volte con figurine per il primo riporto, il primo volo e la prima passeggiata. Solo ricordi di gioco locali. Priorità proposta 🟡 normale. Fattibilità alta per figurine, dipendenza dal salvataggio per animale, nessun costo esterno previsto. Entrambe le proposte attendono approvazione.

### 30/12/2026 · PET · 1.6.0

DT-020/024/036 · In Villa moderna gli animali esplorano la stanza e si fermano evitando i mobili. Tocca il cucciolo o scegli Porta con te sulla sua scheda in Animali. Un solo compagno attivo. Reparto Giochi per animali in Cuccioli e Supermercato, accessibile dal menu Animali o usando gli oggetti dei due negozi. Pallina e frisbee, 5 monete virtuali ciascuno, acquisto unico condiviso tra i cuccioli. Disponibili da Zaino e Animali → Gioca. Salvataggio locale v3 conserva i giochi e legge v1/v2. Saldo e altri oggetti restano di sessione.

### 30/12/2026 · 1.7.0

DT-031/067 · Spesa consapevole. Supermercato, Cuccioli (giochi), pizzeria e gelateria usano il carrello della visita. Ogni articolo costa 5 monete virtuali. Toccare 🛒 per togliere prodotti o raggiungere la cassa a piedi. Compro e Lascio aggiornano il totale e le monete mancanti. Solo a pagamento concluso si ricevono gli articoli scelti e si liberano gli altri. Uscendo dalla porta o con la mappa, il commesso invita con gentilezza a pagare, lasciare tutto o continuare la spesa. Nessuna penalità. I giochi per animali restano acquisti unici salvati in locale v3. Saldo, carrello e alimenti restano di sessione. Estensione approvata ad alta priorità. Riusa inventario e navigazione interna, senza nuovi costi esterni.

### 30/12/2026 · 1.8.0

DT-020/024/036 · PET 2. In Animali apri Bisogni e cure o il messaggio del singolo cucciolo. In Villa moderna puoi anche toccare un residente. Sei indicatori personali e kit gratuito a casa o in passeggiata a piedi. Alimento per specie, acqua, pulizia, riposino, coccole e cura del malessere con animazioni interrompibili nel pannello. Il riporto aumenta la felicità. Ogni 30 secondi di simulazione attiva i bisogni diminuiscono, più lentamente a casa. La salute cala solo con bisogni molto bassi e recupera con le attenzioni. Nessuna morte o penalità permanente. Nessun recupero del tempo trascorso fuori gioco. Salvataggio locale v3 esteso con campo opzionale care, compatibile con v1–3. Nessun acquisto richiesto.

### DT-071 · Ascolta il tuo cucciolo · 30/12/2026

💡 Da approvare · 🟠 Alta · PET 3, estensione DT-020/024/036. Imparare a riconoscere i bisogni e rispettare le pause.
- Fame, sete, stanchezza o malessere marcati fanno rimandare il gioco con un segnale e una richiesta di cura. Poca felicità da sola consente ancora di giocare.
- Libero, cerca un posto tranquillo vicino. Al guinzaglio rallenta e si ferma in sicurezza dopo eventuali attraversamenti. Nessuno strattone, fuga o blocco del giocatore.
- Cura accessibile dal messaggio, reazione affettuosa secondo la specie e invito spontaneo al gioco appena sta bene.
- Accettazione: verificare sicurezza, richiamo, accesso alle cure, riporto anche da Zaino, ripresa dopo la cura e assenza di penalità offline.
- Fattibile, complessità media. Riusa indicatori PET 2 e percorsi PET 3. Nessun costo esterno previsto. Soglie da calibrare.


## 30/12/2026 · Priorità post-PET: creazione avatar e salvataggio completo · DT-021/022/031/039/040/044/055
🔵 L'utente autorizza il ciclo integrato AVATAR/SAVE immediatamente dopo conclusione e collaudo del gruppo PET DT-020/024/036, prima di riprendere la roadmap ordinaria. Priorità primaria post-PET. Riutilizzare requisiti già approvati: creazione guidata del personaggio principale, nome di fantasia e soprannome facoltativo, genere M/F/non specificato, ID stabile, altezza/corporatura/proporzioni/muscolatura/forme indipendenti dal genere, viso/occhi/capelli/lentiggini/espressioni secondo opzioni registrate, abiti modulari e accessori adattati al corpo, anteprima, nessun vantaggio o giudizio sul corpo. Dotazione iniziale casa, bicicletta, 200 monete solo per nuova partita, senza duplicazioni o sovrascrittura dei progressi esistenti. Modifiche successive tramite profilo e locali appropriati secondo DT-021/022/055. Predisporre identità multiple e famiglie DT-040 senza anticipare necessariamente l'intera simulazione familiare. Salvataggio locale automatico/manuale dello stato effettivo disponibile: posizione e ambiente/stanza, avatar, saldo, inventario, animali e loro bisogni/progressi, proprietà, veicoli, missioni, relazioni e altre funzioni implementate; schema versionato ed estensibile, migrazione PET v1–3 e successivi formati effettivi senza perdita dati, ripresa in posizione valida, gestione attività interrotte senza duplicare premi/acquisti, nessun peggioramento offline. Backup esportabile/importabile con validazione e protezione da sovrascrittura accidentale; reset con doppia conferma, offerta backup, cancellazione dei soli dati di gioco e ritorno alla creazione. Segnalare limiti della persistenza browser/iPhone e possibilità di cancellazione dei dati sito; niente cloud o servizi esterni. Test Chromium: nuovo profilo, combinazioni grafiche, modifica, salvataggio/riapertura in interni/esterni, saldo e inventario, migrazione PET, backup valido/corrotto, reset/annulla, assenza offline, regressione touch e tastiera; collaudo utente iPhone e deploy secondo AGENTS.md. Anticipare solo dipendenze necessarie P2/P4, riallineare fasi successive senza duplicazioni. Complessità alta, costo esterno stimato zero. Pianificazione autorizzata; nessun codice o test eseguito in questo aggiornamento documentale. Non interrompere il ciclo PET in corso.


### 30/12/2026 · Compleanno avatar — estensione DT-030/039/040/044/054, ciclo AVATAR/SAVE
🔵 Requisito utente: aggiungere giorno e mese del compleanno di fantasia alla creazione del personaggio principale, modificabile nel profilo e persistente nel salvataggio locale. Nessuna data anagrafica reale né anno di nascita richiesti. Validare date e migrare profili precedenti senza inventare compleanni; predisporre calendario annuale e identificativo evento per evitare duplicazioni. Integrare nel ciclo post-PET il campo e la persistenza; mantenere in P8 le feste complete già approvate (auguri, inviti, regali, torta, candeline, decorazioni, animazioni, compleanni PNG e foto virtuali locali ove disponibili). Calendario locale reale, nessuna penalità per assenza. Gestione 29 febbraio e recupero festa da definire. Test validazione, modifica, salvataggio, migrazione, reset e ricorrenza annuale. Priorità primaria per campo avatar; costo esterno stimato zero. Nessun codice o test eseguito in questo aggiornamento.

### 30/12/2026 · 1.9.0

DT-071 approvata il 30/12/2026, integrazione PET 3 e DT-049. Se ha molta fame, sete, sonno o malessere, il cucciolo chiede cure prima di giocare e può fermarsi al sicuro. La bassa felicità da sola consente ancora il gioco. Guinzaglio di 68 unità con arresto dell’avatar, posizione laterale e profondità corretta. Da libero esplora fino a circa 190 unità e riprende a vagare dopo 3,5 secondi di attesa tra lanci. Pallina e frisbee senza limite numerico di lancio su percorsi liberi. Riporto verso la posizione aggiornata, anche in movimento nello stesso ambiente. Fine gioco attende la consegna se il lancio è in corso. In baia il cane nuota e riporta, il pappagallo vola, gli altri aspettano sulla riva. Fai un giro mantiene il pappagallo in esplorazione tra appoggi vicini fino al richiamo. Con un amico al seguito vicino a piedi su percorso libero, Animali propone coccole e lanci a turno. Salvataggi invariati, nessun servizio a pagamento.

### 30/12/2026 · 1.10.0

DT-020/024/036 · PET 4. Approvati e implementati allenamento positivo, comandi, crescita, gioco di memoria e gare. Aprire Allenamento da Animali con compagno a piedi o toccando un residente in Villa moderna. Due comandi comuni e una specialità per specie. Dopo l’animazione fai i complimenti. Tre stelle per imparare un comando. Una stella per ciascuno apre la Coppa delle zampe, 5 prove di precisione contro Pip, senza timer. Memoria con sequenze da 1 a 5. Crescita con lodi, cure utili, riporto e giochi. Giovane a 8 punti, adulto a 24, aumento visibile della taglia. Nessuna penalità per assenza. Progressi individuali locali v3 opzionali, nessun costo.

### 30/12/2026 · 1.10.1

DT-020/024/036 · PET 4. A tre stelle il comando compare in Animali per il compagno a piedi e nella scheda del residente toccato in villa. Valgono anche le stelle già salvate. Le esibizioni rispettano i bisogni e non assegnano punti. Girati usa otto pose a intervalli di 45° sul posto per le sei specie, anche in allenamento. Vola in cerchio resta distinto.

### 30/12/2026 · 1.11.0

DT-020/024/036 · PET 4. In Villa moderna aprire Animali → Un nuovo cucciolo. Due adulti della stessa specie (24 punti ciascuno), senza bisogni segnalati, rientrati o con il giocatore, un posto libero. Scegliere un nome di fantasia diverso da quelli dei genitori. Un solo piccolo, terza variante disponibile, senza costi. Schiusa per tartaruga e pappagallo. Uscire prima della fine annulla. Genitori nella scheda, dati locali v3 compatibili. Il compagno attivo rimane invariato.

### 30/12/2026 · DT-072

DT-072 · 🔴 Approvata, in sviluppo. Adozioni da parte di PNG e visitatori. Chat locale in entrambe le direzioni, scelta e controproposte, consenso finale, posto liberato e custodia presso il residente oppure uscita definitiva con il visitatore. Dipendenze DT-041, chat di prossimità, routine e archivio PET. Fattibile in locale senza nuovi costi. Verificare annullamento, minori, persistenza, attività e ricambio dei visitatori.

### 30/12/2026 · 1.12.0

DT-072 · In chat locale scrivi «Vuoi adottare Luna?» oppure rispondi all’invito 💬🐾 del PNG. Apri proposta, accetta o proponi un altro animale, rivedi e conferma oppure annulla. Un posto per ciascuno dei sei residenti abilitati, Lino escluso. Animali in viaggio esclusi. Le adozioni definitive liberano spazio, conservano i nomi dei genitori e proteggono il salvataggio locale dalle modifiche concorrenti. I residenti alternano custodia a casa simulata, passeggiata e gioco. Quattro visitatori 🧳 a rotazione, 136 nomi, chat, seguito a piedi in esterni, attesa, gioco e adozione. Partenza definitiva con il piccolo, nessun archivio dei visitatori tra sessioni. Nessun servizio esterno o pagamento.

### 30/12/2026 · 1.12.1

DT-072 · Otto visitatori esterni simultanei anziché quattro, otto punti di partenza. Invariati residenti, nomi, ricambio e adozioni. 

DT-072 · 30/12/2026 · Patch approvata pronta sul ramo dt-072-nomi-visitatori, commit 72521160d16d4ed55f13ff590d1fcf927844d921. Integrare nel prossimo sviluppo prima della regressione e del deploy. 57 nuovi nomi singoli, da 136 a 193. Restano 8 visitatori originali senza identità, sembianze o comportamenti associati. Emma già residente, Lara e Mina già presenti. Nessuna pubblicazione della patch ora.

DT-072 · Aggiornamento patch in attesa. Integrare il ramo dt-072-nomi-visitatori fino al commit 90cdfae4adacc6d067c60f9d8880a6307e3984e3 incluso alla prossima versione. Dieci nomi aggiuntivi da Mako Mermaids, totale 203. Rita ed Erik già presenti. 🟢 PASS locale visitors.cjs, guestcheck.py, exchange.py.

### 30/12/2026 · 1.13.0

DT-020/024/036 · PET 5. Da Animali presso Cuccioli, visita animata del compagno in tre passaggi con scelta degli strumenti e possibilità di interrompere. Alla fine salute al 100%, conteggio visite e indicazione del prossimo bisogno. Pensione con ritiro sul posto senza altro compagno. Pet sitter in Villa moderna per i residenti. Custodia gratuita, progressiva durante la partita, nessuna perdita per assenza. Posti riservati, niente adozione o nido durante la custodia. Salvataggi locali v3 compatibili. DT-072 integrata la patch nomi inclusa Mako Mermaids, 203 nomi e 8 visitatori.

### 30/12/2026 · 1.14.0

PET 5 · Due lotti boschivi senza edifici convertiti mantenendo la griglia 10×10 e le 16 sedi esistenti. Veterinario E1, banco 🩺 per le visite. Pensione animali E2, campanello 🛎️ per affido e ritiro. Entrambi disponibili sulla mappa, nella chat e dal menu Animali nella sede pertinente. Cuccioli B3 conserva adozioni, alimentazione e acquisti. Pet sitter in villa e custodie v3 invariati.


### DT-072/042/054/068 · Coerenza sociale e trasporto visitatori · 30/12/2026
💡 Estensione proposta, priorità alta: visitatori adulti possono accettare o rifiutare invito in auto con risposta contestuale variabile; se destinazione concordata, mantenere impegno e salire con consenso e posto disponibile, altrimenti spiegare impedimento e proporre alternativa. Rinviare ricambio durante attività condivisa o viaggio ove possibile; se devono partire, salutare prima, scendere in luogo sicuro se necessario e allontanarsi fisicamente, poi rimuovere fuori vista. Conservare autonomia, otto visitatori, protezioni minori DT-050, adozioni e sicurezza stradale. Dipendenze chat, posti auto, navigazione e timer visitatori. Test accettazione/rifiuto, accordo parco, auto piena, congedo durante seguito/viaggio, ricambio e regressione adozioni. Complessità media-alta, costo esterno stimato zero. Collegato BUG-018; ampliamento funzionale da approvare, proposta di patch insieme a BUG-017 senza rinviare ciclo AVATAR/SAVE. Nessun codice modificato.


### 30/12/2026 · Approvazione patch BUG-017 / BUG-018 e DT-072
🔵 Approvazione esplicita utente: correggere associazione gusti gelateria e congedo improvviso visitatori; autorizzata anche estensione trasporto e coerenza sociale DT-072/042/054/068 secondo criteri sopra registrati. Priorità alta, unica patch prima del ciclo AVATAR/SAVE, mantenendo autonomia, consenso, sicurezza minori e otto visitatori. Verificare cause, test mirati e regressione Chromium, aggiornare registri e pubblicare secondo autorizzazione permanente AGENTS.md. Nessun costo esterno autorizzato. Questa registrazione non attesta implementazione, test o deploy.


### DT-073 · Versione visibile accanto al nome del gioco · 30/12/2026
🔵 Richiesta diretta utente: mostrare la versione effettiva della build accanto a DreamTown nell'HUD in alto a sinistra, anche durante il gioco e negli interni. Usare unica fonte di versione coerente con release e titolo, senza valore fisso obsoleto; caratteri compatti leggibili, evitare sovrapposizioni con saldo e zaino su iPhone. Priorità alta per diagnosi bug, integrare nella prossima patch BUG-017/018. Complessità bassa, nessun costo esterno. Test corrispondenza versione, viewport mobile/desktop e regressione HUD. Nessun codice modificato o test eseguito.


### 30/12/2026 · DT-021/044/055/072 — fisionomie individuali nel ciclo AVATAR/SAVE
🔵 Estensione richiesta direttamente dall'utente: editor con varianti indipendenti di forma viso, occhi, sopracciglia, bocca, naso, orecchie, altezza e corporatura (snella, media, robusta, atletica e proporzioni), carnagione, capelli, accessori ed espressioni; anteprima e persistenza locale. Nessun giudizio o vantaggio legato al corpo, nessuna limitazione per genere. Riutilizzare lo stesso renderer parametrico per giocatore, residenti e visitatori, con combinazioni differenziate e stabili per identità durante la permanenza, abiti e animazioni adattati, collisioni e punti di ancoraggio coerenti. Per nomi evocativi di serie TV, soltanto richiami generici di stile, capelli e corporatura, mantenendo identità e design originali secondo AGENTS.md; niente copie fedeli di attori/personaggi, loghi o asset protetti. Priorità primaria nel ciclo AVATAR/SAVE dopo patch BUG-017/018/DT-073. Test varietà visiva, stabilità, salvataggio/migrazione, animazioni, accessori, interni/esterni, auto, touch e prestazioni con otto visitatori. Complessità medio-alta, costo esterno stimato zero. Numero preciso di varianti e combinazioni da calibrare; nessun codice o test eseguito.


### 30/12/2026 · 1.14.1

DT-072 e DT-073 · Implementati consenso, accordo di viaggio, salita e discesa, congedo e versione mobile ricavata dal titolo. Il rifiuto resta valido per la visita salvo nuovo accordo o cambio di programma. 👤 Collaudo utente.


### 30/12/2026 · 1.15.0

AVATAR/SAVE · DT-021/039/040/044/054/055/072. Editor condiviso per profilo, boutique e parrucchiera. Fisionomie originali con variazioni indipendenti dal genere e identiche collisioni. Scelta guidata accessibile anche dopo l’avvio. Contatti locali dei residenti con livelli sconosciuto, conoscente e amico, soprannome fra amici. Compleanno opzionale e augurio una volta per anno di calendario. Un solo profilo attivo per browser, niente cloud.


### 30/12/2026 · 1.15.1

DT-055 · Estensione approvata dello stile avatar. Pantaloni corti, canottiera e quattro cappelli disegnati per l’avatar. Selezione indipendente e persistente, senza nuovi costi. Restano separati gli altri sviluppi della Boutique.


### 31/12/2026 · 1.16.0

DT-053/055 · Priorità ad Abitazioni. Prima cameretta personalizzabile con anteprima e postazioni fisse. Posizionamento libero e acquisto di nuovi immobili restano sviluppi separati. DT-040 · Prima fase realizzata per i profili locali indipendenti. La simulazione di una famiglia nello stesso mondo, il conto familiare e la vita autonoma dei suoi membri restano sviluppi distinti.


### 31/12/2026 · 1.16.1

DT-053/055 · Revisione richiesta e implementata degli accessi domestici. Porta in pianta sulla parete con apertura legata alla distanza, passaggio manuale o automatico e indicazione contestuale. Migliorati pavimenti e arredi residenziali. Nessun servizio esterno.


### Abitazioni · 31/12/2026

DT-053/055 · Per tutte le abitazioni attuali e future adottare il modello della Villa moderna 1.16.1. Porte visibili dall’alto sul bordo delle stanze, apertura progressiva, attraversamento a piedi o con comando contestuale e ritorno dalla soglia corrispondente. Anche la navigazione automatica segue le porte. Evitare accessi tramite mobili. Mantenere lo stile degli interni con finiture e arredi distinti per casa.


### 31/12/2026 · DT-012/055/053 — Azioni fisiche e minigiochi contestuali
🔵 Richiesta utente: evolvere le interazioni affinché il personaggio raggiunga fisicamente l'oggetto, si orienti alla postazione e compia azioni visibili e controllabili; ogni azione pertinente offre un minigioco contestuale. Integrare nel macrogruppo Abitazioni attualmente prioritario, dopo struttura residenze/proprietari/lotti, con pilota specchio della Villa moderna: riflesso coerente con avatar, guardarsi, pettinarsi, scegliere acconciature, lavarsi il viso presso lavandino e trucco con anteprima/conferma; rispettare distinzione fra cura domestica e servizi di boutique/parrucchiere. Riutilizzare navigazione DT-068, editor avatar, animazioni, inventario e salvataggi. Estendere progressivamente a bagno, armadio, letto, cucina e altre postazioni, poi agli altri ambienti uno alla volta nella revisione DT-055 e ai lavori P5. Proposte attuative da calibrare: doccia, lavatrice, rifare letto, modalità rapida facoltativa con animazione breve; nessuna penalità per rinuncia. Privacy nelle cure personali, niente nudità, accompagnatori attendono fuori se necessario. Minigiochi brevi, touch, feedback visivo, oggetti impugnati, effetti coerenti, interruzione tramite joystick/annulla, niente duplicazioni o premi indebiti. Test percorso e orientamento, riflesso, animazioni, conferma/annulla, persistenza, collisioni, porte 1.16.1, privacy, prestazioni e regressione. Priorità alta nel gruppo Abitazioni, complessità alta, costo esterno stimato zero. Pianificazione registrata, nessun codice o test eseguito.


### 31/12/2026 · Approvazione DT-012/055/053 — azioni fisiche e minigiochi
🔵 Utente approva la pianificazione sopra registrata, inclusa modalità rapida facoltativa con animazione breve. Priorità alta nel macrogruppo Abitazioni, dopo struttura residenze/proprietari/lotti; pilota specchio Villa moderna, poi oggetti domestici e altri ambienti uno alla volta. Sviluppo autorizzato, test intermedi e regressione prima del deploy secondo AGENTS.md. Nessun costo esterno autorizzato. Nessuna implementazione o collaudo attestati da questa registrazione.


### 31/12/2026 · 1.17.0

DT-033/040/026 · Realizzata la base residenziale. Proprietà e occupazione sono distinte e associate al profilo. Le assegnazioni iniziali sono fisse, senza introdurre parentele o transazioni. Per le abitazioni future resta il modello di accesso della Villa moderna.

### 31/12/2026 · Dialoghi sulle residenze

💡 DT-074 · Dove abiti? · 🟠 Priorità alta proposta · Dialoghi e abitazioni
Collegare DT-041 al registro delle residenze della 1.17.0 per orientarsi parlando con i PNG. Riconoscere «Dove abiti?», «Dove vivi?», «Qual è casa tua?» e varianti. Il residente indica il nome della casa. A «Dov’è?» o «Vicino a cosa?» nello stesso dialogo aggiunge il lotto e un riferimento vicino verificato sulla mappa. Per «Abiti vicino a…?» verificare il luogo richiesto. Se la domanda chiede già la posizione, dare subito le indicazioni. Evitare riferimenti ambigui dopo cambio di argomento o interlocutore. I visitatori spiegano che sono di passaggio. Solo luoghi di fantasia, conservare filtri sui dati personali e tutele dei minori.
Accettazione con varianti, domande consecutive, cambio PNG, casa condivisa, visitatori e aggiornamento della residenza. Fattibilità alta, dipende da registro, coordinate e contesto della chat. Costo esterno stimato zero. Sviluppo da approvare.


### 31/12/2026 · 1.18.0

DT-074 approvata dall’utente e realizzata insieme al pilota DT-012/055/053. Dialoghi locali collegati alle residenze, riferimenti ricavati dalla mappa. Vicino significa entro due isolati sulla griglia, senza scorciatoie attraverso i bordi. I visitatori sono di passaggio. Lino conserva la tutela dei minori. Costo esterno zero.


### 31/12/2026 · 1.19.0

DT-012/055/053 · Realizzato il secondo minigioco domestico, doccia della Villa moderna. Le altre postazioni del bagno hanno interazioni brevi. L’estensione dei minigiochi prosegue una postazione alla volta.


### 31/12/2026 · 1.20.0

DT-012/055/053 · Armadio approvato. Anteprima, preferiti, abiti acquistati e cambio animato con tenda. Riutilizza avatar, cassa, profili e percorsi interni. Nessun servizio a pagamento. Prezzo iniziale scelto per la collezione, 5 monete virtuali a capo.

### 31/12/2026 · Riscontro 1.20.0

DT-055 / DT-021 · Boutique più realistica. 💡 Proposta per la fase negozi, priorità 🟡 normale. Scegliere i capi dagli espositori, andare in camerino con tenda e specchio, provare gli abbinamenti e decidere cosa riporre o portare alla cassa. Solo i capi pagati entrano nell’armadio. Conservare prove gratuite, acquisti e preferiti. Fattibile riusando percorsi interni, anteprima, carrello e salvataggi. Impegno medio, nessun costo esterno previsto. Sviluppo da approvare.


### 31/12/2026 · 1.21.0

DT-012/055/053 · Letto e minigioco di riordino approvati. Percorso e animazione collegati al letto esistente. Energia per profilo, nessuna penalità per l’assenza o per chi non rifà il letto. Nessun servizio a pagamento.


### 31/12/2026 · Villa moderna

💡 DT-026 · Integrare in futuro lo spazio a destra della TV nella personalizzazione del salotto. Lasciarlo libero fino alla scelta di un arredo. Possibile opzione, una libreria interattiva. Preservare il passaggio verso la cameretta. Fattibile con arredi, collisioni e salvataggi per profilo. Priorità proposta 🟡 normale, nessun costo esterno previsto. Sviluppo da approvare.


DT-026 · Preferenza confermata per lo spazio personalizzabile a destra della TV. Il giocatore potrà lasciarlo libero oppure scegliere e sostituire un mobile acquistato. Nessun arredo fisso. Intervento futuro nella fase Arredamento.


### 31/12/2026 · 1.22.0

DT-025/031/066 · Prima fase domestica nella Villa moderna. Cinque ricette disponibili da subito, contrassegnate dopo il primo completamento. Carota e pomodoro sono acquistabili a 5 monete come gli altri alimenti. Energia +15 per piatto fino al 100%. Nessun consumo di risorse prima del completamento.


### 01/01/2027 · DT-025/031/066/041/054/056 — Apprendimento progressivo delle ricette
💡 Estensione senza nuovo ID duplicato. Richiesta utente: apprendere ricette leggendo libri dedicati in libreria, praticando lavori in ristoranti/pizzerie/bar, tramite chat libera con amici (es. «Conosci qualche ricetta nuova?», «Sai come si fa la torta di mele?») e proposte spontanee dei PNG, con risposte variabili ma coerenti. Motore locale di intenti e sinonimi, riconoscimento nome ricetta, conoscenze individuali stabili per PNG, professione e relazione; non inventare conoscenze o ingredienti, offrire alternativa pertinente, consenso prima di insegnare, evitare ripetizioni e pulsanti dedicati all'avvio del dialogo. Proposte aggiuntive da approvare: corsi pratici, viaggi, libri in regalo, sperimentazione di ingredienti virtuali compatibili, tradizioni familiari; stati scoperta/appresa/sperimentata/padroneggiata, fonte di apprendimento e progressi persistenti per profilo. Preservare le cinque ricette iniziali della 1.22.0 e progressi esistenti, sbloccare nuove ricette senza duplicazioni; solo ingredienti virtuali abilitati, nessuna sperimentazione pericolosa. Collocazione proposta: dopo completamento e collaudo cucina domestica (tavola/riordino), predisporre catalogo, libri e chat nel gruppo cucina/abitazioni, collegare pratica a P5 professioni, iniziativa sociale a P8 e viaggi a P9. Libreria domestica opzionale DT-026, eventuale nuova sede commerciale da definire, nessun edificio automatico. Priorità alta proposta per base, normale per estensioni. Complessità medio-alta, costo esterno stimato zero. Test libri, chat libera con varianti/ricette sconosciute, proposte spontanee, apprendimento professionale, salvataggio per profilo, migrazione, assenza duplicati, ricette e inventario, regressione touch. Proposte e pianificazione da confermare; nessun codice o test eseguito.


### 01/01/2027 · Approvazione apprendimento ricette DT-025/031/066/041/054/056
🔵 L'utente approva tutte le modalità registrate: libri, pratica lavorativa, chat libera, iniziativa PNG, corsi, viaggi, regali, sperimentazione sicura e tradizioni familiari; quattro livelli scoperta/appresa/sperimentata/padroneggiata e provenienza persistente per profilo. Approvata pianificazione: dopo collaudo cucina domestica e tavola/riordino, base catalogo/libri/chat a priorità alta, P5 professioni e corsi, P8 socialità e regali, P9 viaggi. Conservare cinque ricette iniziali e progressi; dialoghi coerenti con conoscenze PNG, niente duplicazioni. Ubicazione libreria e soglie esperienza da definire. Nessun costo esterno autorizzato. Test e deploy secondo AGENTS.md. Registrazione approvazione, non implementazione o collaudo.


### 01/01/2027 · DT-025/066/041/054 — Cucina creativa e valutazioni
🔵 Utente approva cucina creativa: ingredienti virtuali idonei da frigo/zaino, preparazione e metodo di cottura interattivi, scoperta di ricette note tramite corrispondenza al catalogo; combinazioni non corrispondenti producono piatti originali riusciti o poco riusciti, nominabili, salvabili, condivisibili e insegnabili ai PNG. Ogni assaggio effettivo da altro personaggio genera voto 1–5 stelle, media aritmetica cumulativa e numero assaggi visibili nel ricettario; nessun voto iniziale inventato, nessun autovoto, nessun doppio conteggio dello stesso evento, nuovi assaggi effettivi contano anche se stesso PNG. Valutazione PNG coerente con gusti individuali, compatibilità, preparazione e cottura, commenti variabili costruttivi; distinguere qualità gustativa da sicurezza, bloccare condivisione di piatti non idonei. Persistenza per profilo con ID ricetta/assaggio e somma voti/conteggio, consumo porzione una volta, migrazione e backup. Proposta attuativa: varianti con ID e valutazioni separate, da confermare. Inserire nel ciclo ricettario dopo cucina domestica, assaggi PNG e insegnamento collegati a socialità P8; predisporre schema per futuri voti di altri giocatori, senza attivare multiplayer (in pausa). Priorità alta nel ricettario, complessità medio-alta, costo esterno stimato zero. Test scoperta, piatti buoni/cattivi, assaggi e media, ripetizioni legittime, deduplicazione eventi, salvataggi, porzioni, sicurezza e regressione. Nessun codice o test eseguito.


### 01/01/2027 · Approvazione varianti ricette DT-025/066
🔵 Utente approva anche le varianti delle ricette originali con ID, ingredienti/procedimento, storico e media delle valutazioni separati. Conservare la ricetta precedente e i suoi voti; nuova variante senza voti iniziali, ogni assaggio effettivo aggiorna soltanto la variante assaggiata. Integrare nel ciclo ricettario già approvato, priorità alta, persistenza per profilo, test isolamento voti e migrazione. Multiplayer in pausa, nessun costo esterno. Nessun codice o test eseguito.


### 01/01/2027 · 1.23.0

DT-012/025/031/055/066 · Estensione della cucina già approvata, priorità alta. Nella Villa moderna un ambiente con divisorio, ingredienti nello zaino o nel mobile adatto, tragitti reali per preparazione, cottura e servizio. Per le altre case valutare due locali distinti e tavoli più grandi. Fattibile con percorsi interni e inventario per profilo, nessun costo esterno. Collaudo della Villa separato dalle future varianti.


### 01/01/2027 · 1.24.0

DT-012/025/031/042/049/055/066 · Vita a tavola, estensione approvata della cucina e delle attività condivise in Villa. Priorità alta. Quattro coperti, un piatto per commensale, inviti ai PNG presenti in casa, pasto animato e riordino fino alla credenza. Usa inventario, percorsi e profili locali. Nessun costo esterno.


### 01/01/2027 · 1.24.2

Estensione approvata DT-042/049/055 · Priorità alta. Separare il seguito nelle stanze comuni dall’invito a sedersi. Riutilizzare percorsi e posti a tavola anche nelle future abitazioni, senza costi esterni.


### 01/01/2027 · 1.25.0

DT-025/066 · Prima fase attuata. Scoperta nel catalogo, appresa dopo libro, pratica o consenso in chat, sperimentata dopo la prima preparazione, padroneggiata alla terza. Fonte per profilo. ID per variante. Ogni voto è registrato in ordine nel diario della ricetta, con media calcolata sui voti effettivi. Per il futuro multiplayer serviranno identificatori condivisi degli eventi. Nessun servizio esterno.


### 02/01/2027 · DT-075 · Sedi per corsi e lavori di cucina

🔵 Approvati corsi, professioni culinarie e locali dedicati. DT-075 integra DT-025/031/055/066 per gli spazi. 🟠 Priorità alta proposta. Riutilizzare percorsi, cucina, tavola e ricettario. Complessità medio-alta, nessun servizio a pagamento previsto. Da confermare la ripartizione delle sedi.


### 02/01/2027 · 1.26.0

DT-076 · 🟠 Alta · Schema comune degli edifici approvato prima di DT-075. Porte sul bordo, stanze e arredi a tema, segnaletica con versione prevista per le sedi future. Fattibilità alta grazie alle porte della Villa, ai percorsi interni e alle animazioni esistenti. Complessità media, nessun servizio a pagamento. Confermata la sequenza di DT-075.


### 02/01/2027 · DT-076/075/053 — Edifici modulari, multipiano e accessi misti
🔵 Utente approva struttura interna modulare, stanze/corridoi/porte, livelli collegati da scale/ascensori, terrazze/seminterrati dove pertinenti, arredi interattivi, accessi pubblici/privati/riservati e routine PNG. Ogni stanza è modulo autonomo con ID stabile, geometria, arredi, collisioni, postazioni, porte e piano; piantina completa composta da moduli con collegamenti bidirezionali e percorsi reali DT-068. Moduli misti: sala clienti e bancone visibili nello stesso ambiente, ma retrobancone riservato, raggiungibile esclusivamente da porta laterale attraverso stanza filtro autorizzata; niente attraversamento del bancone o teletrasporto. Controllo accessi per ruolo, turno, autorizzazione e invito ove pertinente; stessa regola per giocatore, PNG, follower, navigazione automatica e ripresa salvataggio; uscita sempre possibile. Prototipo concettuale caffetteria/pasticceria F4: sala clienti, banco, filtro, laboratorio, dispensa, spogliatoio e servizi; eventuale piano superiore corsi/ufficio/magazzino con corridoio e accessi distinti. Nome Dolce Sogno e pianta illustrativa non definitivi; numero livelli e locali da calibrare per sede. Applicare standard DT-076 prima e durante DT-075, mantenendo sequenza Accademia E3, Pizzeria, Ristorante E4, Caffetteria F4, Gelateria, una sede alla volta. Priorità alta, complessità alta, costo esterno stimato zero. Test porte, percorsi autorizzati/negati, cambio piano, ritorno, salvataggio, follower, collisioni, touch e regressione. Nessun codice o test eseguito.


### 02/01/2027 · Conferma definitiva DT-076/075/053
🔵 Approvazione esplicita dell'utente dello standard edifici modulari, multipiano e ad accessi misti sopra descritto, incluso il modello concettuale pasticceria con retrobancone raggiungibile attraverso stanza filtro. Priorità alta, applicazione progressiva nella sequenza DT-075 già approvata, una sede alla volta con collaudi intermedi. Dimensioni, nome e numero di piani adattabili alla sede. Nessun costo esterno; multiplayer in pausa. Sviluppo autorizzato, nessuna implementazione o collaudo attestati da questa conferma.


### 02/01/2027 · 1.27.1

DT-075 / DT-076 · Integrazione approvata, priorità alta. Iscrizione per ricetta con monete virtuali e controllo della porta di accesso. Dipendenze da saldo, profilo, percorso interno e ripresa. Nessun costo esterno.


### 02/01/2027 · 1.27.2

DT-041 / DT-075 · Richiesta integrata nella chat locale. Informazioni e iscrizione con conferma testuale al banco E3. Priorità alta, riuso della transazione e dei permessi esistenti, costo esterno zero.
