# DreamTown RP · Roadmap

Aggiornamento del 28/12/2026 · [Gioca](https://zuzzurellone76.github.io/DreamTown-RP/) · GitHub Pages da main, cartella radice.

## DT-014 · Mappa e viabilità

**🚀 DT-014 · 1.3.1 pubblicata (29/12/2026):** ampliamento 6×6 → 10×10, PASS automatico, verifica online e 🟢 PASS utente generale. Prossimo: DT-068 con tap/click sull’atlante. Preservare i 36 lotti e le posizioni esistenti, aggiungere 64 lotti prevalentemente liberi; estendere e raccordare le strade boschive, verificare continuità, accessibilità, navigazione, collisioni, traffico, prestazioni touch/iPhone, regressioni e ripristino. Il collaudo utente mirato della 1.2.7 rimane aperto. Le altre attività approvate non vengono annullate.

[1.1.1](https://zuzzurellone76.github.io/DreamTown-RP/?v=1.1.1) · Pubblicata e verificata online. Transito F6–A1 confermato dall’utente nella 1.1.0; correzione BUG-002 con PASS automatico e verifica visiva F6 in Chrome desktop, in attesa di conferma su iPhone. Provare le tre diramazioni del bosco, le svolte e la discesa dall’auto. Vedi [Ambienti](AMBIENTI.md). A6 resta in pausa.

### Upgrade proposti · sviluppo da autorizzare

DT-015 raccordi, DT-016 dimensioni delle auto, DT-017 guida libera, DT-018 parcheggi residenziali e DT-019 concessionario. DT-020 riguarda la scelta degli animali presso Cuccioli e può procedere indipendentemente. Vedi [Idee](IDEAS.md).

## Gioco singolo · DT-012

Versione [1.0.0](https://zuzzurellone76.github.io/DreamTown-RP/?v=1.0.0) pubblicata · 7179b71 · A2–A5 in attesa di un unico collaudo utente su iPhone. Prove automatiche locali e online superate, dettagli in [TESTS.md](TESTS.md). Zaino, look, progressi e monete durano fino al ricaricamento. DT-013 da autorizzare.

| Fase | Stato | Attività | Condizione per proseguire |
| --- | --- | --- | --- |
| A1 | PASS utente | Scuola · Menu, gesti e inventario | Studia per 3–6 secondi. Il movimento interrompe gesto e audio. |
| A2 | 👤 Collaudo utente | Abitazioni e hotel · 4 edifici | Verificare sedute, oggetti impugnati e cambio stanza. |
| A3 | 👤 Collaudo utente | Negozi e ristorazione · 5 edifici | Verificare inventario, conferma e annullamento. |
| A4 | 👤 Collaudo utente | Servizi e svago · 6 edifici | Superare le prove dei 16 edifici in modalità singola. |
| A5 | 👤 Collaudo utente | Auto, parco e spiaggia con amici virtuali | Applicare la stessa prova a ogni nuova area approvata. |
| A6 | In pausa | Sincronizzazione · dopo i controlli di accesso | Due dispositivi vedono lo stesso gesto e la sua interruzione. Nessun duplicato dopo il rientro. |

## Multiplayer · sviluppo in pausa

Opzione B scelta, stanze private indipendenti con codice. Invito e controllo parentale approvati come requisiti. Prima di procedere definire accessi, funzioni minime, giocatori, chat e tetto di spesa. Obiettivo proposto 0 € al mese. Nessun servizio attivato. Nessuna data fissata.

| Fase | Stato | Attività | Condizione per proseguire |
| --- | --- | --- | --- |
| 1 · Raccolta | Aperta | Registrare nuove idee, unire i duplicati e assegnare priorità. | il responsabile conferma gli obiettivi. |
| 2 · Decisioni | Da discutere | Stabilire accessi, protezioni, salvataggi e budget. | Approvazione esplicita del perimetro e dei costi. |
| 3 · Prototipo | In pausa | Solo dopo approvazione, provare due dispositivi in una stanza privata. | Movimenti fluidi, isolamento fra stanze e accessi verificati. |
| 4 · Collaudo | In pausa | Test con 2, 5 e 10 giocatori, connessione instabile e rientro. | Misure reali dei consumi e controlli di sicurezza superati. |
| 5 · Pubblicazione | In pausa | Rilascio su GitHub Pages mantenendo il gioco singolo. | Autorizzazione finale e possibilità di ripristinare la versione precedente. |

## Piano evolutivo proposto · brainstorming concluso 27/12/2026

Scelte progettuali registrate in IDEAS.md; cicli P0–P9 autorizzati dall’utente il 27/12/2026 con collaudi intermedi; P10 e A6 restano in pausa. Versioni indicative, non rilasci effettuati. Conservare i 16 lotti nuovi a bosco finché non viene approvata una destinazione.

| Ciclo | Versione obiettivo | Perimetro | Priorità proposta | Condizione di uscita |
| --- | --- | --- | --- | --- |
| P0 | 1.1.1 | BUG-002, DT-015; sviluppo e regressione superati, 🚀 pubblicata · PASS utente generale | Alta | Raccordi continui e regressione, riscontro utente |
| P1 | 1.2.0 | DT-016/017, DT-013, DT-041 (dialoghi contestuali e interfaccia futura IA) | Alta | Due auto simulate senza incastri, touch e tastiera, audio distinguibile, dialoghi pertinenti e regressione |
| P2 | 1.3.0 | DT-039, basi DT-031/040: schema versionato, identità, proprietà, inventario, saldi, backup | Alta | Ripristino, migrazione, nessun duplicato, saldo coerente |
| P3 | 1.4.0 | DT-018/019/034/035: parcheggi, bici, concessionario, usato, circolazione, energia, trasporto pubblico | Alta | Veicoli persistenti, transazioni e percorsi verificati |
| P4 | 1.5.0 | DT-021/022/025/031: commercio, guardaroba, spesa e cucina | Normale | Acquisti e inventario persistenti, interazioni per locale |
| P5 | 1.6.0 | DT-028/032: formazione, lavoro, esperienza | Normale | Qualifiche e compensi verificati, nessun doppio premio |
| P6 | 1.7.0 | DT-026/033: proprietà, affitti, costruzione | Normale | Proprietà e rendite coerenti, editor senza collisioni |
| P7 | 1.8.0 | DT-020/024/036: animali | Normale | Cura, capacità, crescita, custodia e persistenza |
| P8 | 2.0.0 | DT-030/037/039/040: vita, famiglie, autonomia, missioni | Alta | Cambio personaggio, saldi familiari, orologio reale senza peggioramento offline |
| P9 | 2.x | DT-023/027/029/038 e nuove location approvate | Normale | Collaudo per ambiente, prestazioni mobile |
| P10 | Da definire | DT-001–011 e A6 multiplayer | In pausa | Autorizzazione separata, sicurezza e budget |

P2 deve predisporre fin dall'inizio le entità familiari e la dotazione iniziale approvata (casa, bicicletta, 200 monete), da attivare con i sistemi giocabili pertinenti. Ogni ciclo può essere suddiviso in release minori. Prezzi, compensi, capacità, frequenza rendite, regole NPC e destinazioni dei lotti ancora da definire. Nessun costo esterno autorizzato; obiettivo zero euro in singolo, da verificare. Test automatici Playwright/Chromium, regressione, collaudo utente e deploy automatico dopo esito positivo. P0 pubblicato su main con test automatici superati; collaudo utente ancora aperto. Autorizzazione allo sviluppo P0–P9, con collaudi intermedi; deploy automatico autorizzato permanentemente dal 28/12/2026. Le proposte non ancora definite e le destinazioni dei nuovi lotti restano da chiarire.

## Registri

[Idee](IDEAS.md) · [Ambienti](AMBIENTI.md) · [Collaudi](TESTS.md) · [Anomalie](BUGS.md) · [Costi](COSTI.md) · [Storico](CHANGELOG.md) · [Istruzioni](AGENTS.md)

### Integrazione P1 · 28/12/2026

DT-041 approvata con priorità alta. Motore locale modulare predisposto per futura IA, senza attivare servizi esterni. P0 resta il primo ciclo; multiplayer in pausa.

### DT-042 / BUG-003 · Integrazione approvata 28/12/2026

Priorità alta. P1 (1.2.0): correggere ritorno istantaneo dei PNG, posizione di discesa e navigazione base. P2 (1.3.0): persistenza di posizioni e impegni. P3 (1.4.0): mezzi autonomi. P8 (2.0.0): routine casa-lavoro/scuola, destinazioni variabili, appuntamenti e dialoghi DT-041. Collaudi intermedi per ciascun ciclo, nessun teletrasporto visibile, verifica prestazioni mobile. P0 resta primo; multiplayer in pausa.

### DT-011 · Predisposizione P2P approvata 28/12/2026

Autorizzata esclusivamente la predisposizione architetturale: P1 separare comandi e logica di simulazione; P2 identificativi stabili, stato serializzabile/versionato, validazione comandi e separazione dati personali/stanza; P3 movimento e veicoli predisposti alla sincronizzazione, autorità e gestione conflitti. P3.1: prototipo WebRTC a due dispositivi, da autorizzare separatamente, con verifica segnalazione/STUN/TURN, accessi parentali, disconnessione host, sospensione iPhone e costi. P4–P9 mantenere compatibilità architetturale. P10/A6 e multiplayer effettivo restano in pausa. Nessun servizio esterno, connessione multiplayer o spesa autorizzati. Test locali di serializzazione, comandi e regressione single player nei cicli P1–P3.

### DT-039 · Salvataggio locale e reset approvati 28/12/2026

Richiesta utente: continuità del gioco singolo mediante salvataggio locale e possibilità di reset. Anticipare un salvataggio di base in P1, prima della persistenza completa P2; schema versionato e migrabile, autosalvataggio di avatar, monete, inventario, posizione, veicolo, animale e progressi effettivamente disponibili. Memoria dialoghi limitata a fatti virtuali non sensibili quando disponibile. Reset esplicito nelle impostazioni con doppia conferma, possibilità di esportare backup prima della cancellazione, ripristino dello stato iniziale senza cancellare dati estranei al gioco. Nessuna sincronizzazione esterna. Test ricaricamento, chiusura/riapertura, reset, annullamento, dati corrotti e migrazione P2; verificare Safari iPhone e limiti di conservazione browser. Priorità alta proposta per anticipazione; sviluppo richiesto; deploy automatico delle attività approvate autorizzato dal 28/12/2026. P0 resta primo.

### P0 · Avanzamento 28/12/2026

🚀 Versione 1.1.1 pubblicata: correzione DT-015/BUG-002 implementata sul branch `develop/p0-1.1.1`, commit b584bf4 (codice d161dab), [PR #1 integrata](https://github.com/zuzzurellone76/DreamTown-RP/pull/1). PASS Node e [Playwright/Chromium su GitHub Actions](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52274457811); dettagli in TESTS.md. Deploy automatico autorizzato permanentemente il 28/12/2026, merge f78192c e [GitHub Pages PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52279939673). Verifica online del titolo, dell’avvio, apertura mappa e accesso F6 eseguita in Chrome desktop; resta necessario il collaudo utente dei tre raccordi/DT-014 e A2–A5. Successivamente P1: auto più piccole e guida libera, audio, dialoghi DT-041, BUG-003/DT-042, salvataggio locale/reset DT-039 e separazione architetturale DT-011; multiplayer effettivo in pausa. Nessun costo esterno autorizzato.

### Autorizzazione permanente al deploy · 28/12/2026

Luigi autorizza sempre la pubblicazione automatica delle versioni delle attività già approvate, dopo esito positivo dei test automatici e di regressione, aggiornamento dei registri e verifica di ripristino. Non occorre una conferma separata per ogni release. Restano il collaudo utente previsto, le condizioni di uscita dei cicli, le autorizzazioni specifiche a nuove idee, al multiplayer effettivo/P3.1, a servizi esterni e spese. Vedi AGENTS.md.

### 28/12/2026 · P0 chiuso · 1.1.1

🟢 PASS utente generale sul collaudo proposto della 1.1.1, inclusa la correzione BUG-002 (DT-015). Dispositivo, ascolto e singole prove DT-014/A2–A5 non specificati. Supera le precedenti note di attesa per P0. P1 avviato con DT-041 come prima release intermedia.

### P1 · 1.1.2 · DT-041 · 28/12/2026

[CI Chromium e Node PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52286557294) su c8fd4d8. Risposte locali con contesto per amico, luoghi, alcuni refusi, negazioni e chiarimenti. Prove touch simulate di chat, saldo, cambio amico, dati personali e testo HTML, regressione P0. Nessuna IA esterna o azione automatica. Memoria di sessione. Ripristino dal commit 85a5796. Collaudo utente aperto. Restano guida, audio, mobilità PNG, salvataggi e separazione comandi P1.

🚀 1.1.2 pubblicata · f664f28 · [Pages PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52286833340). Chrome desktop online PASS avvio e invito al parco con Sofia, risposta pertinente con mappa e altalena. In attesa di prova utente. Prossimo intervento P1 BUG-003.

### 28/12/2026 · P1 · 1.1.3 · BUG-004 / DT-041 / DT-016 / DT-017

🔴 FAIL 1.1.2 su iPhone, riprodotto in Node. Il saluto ammetteva solo alcuni nomi e l’invito richiedeva una meta. Ora la presentazione riceve un saluto senza memorizzare il nome nel contesto. L’invito generico chiede la destinazione e accetta una risposta breve. Il PNG non segue ancora a piedi. Auto al 49% delle dimensioni originarie, partenza laterale e guida libera entro il margine di sicurezza dell’asfalto.

🟢 [PASS Node e Playwright Chromium](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52296951568) su d988548. Chat touch con pseudonimi, negazioni e inviti, regressione ambienti, joystick simulato con puntatore e tastiera. Separazione geometrica di due ingombri su segmenti e curve, senza traffico reale. Ripristino 2f284a1. 👤 Da confermare su iPhone. Prossimo P1 BUG-003.

🚀 1.1.3 a123336 pubblicata. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52297341787). Attesa conferma utente.

### DT-043 · Passaggio sotto le chiome · 28/12/2026

Prossimo aggiornamento P1 insieme a BUG-003/DT-042. Patch grafica richiesta, da implementare e collaudare. Vedi IDEAS.md e AMBIENTI.md.

### DT-044 · Approvazione e appellativi relazionali · 28/12/2026

Approvata con priorità alta in P1, integrata con DT-039/041. Gli amici usano il soprannome se impostato, altrimenti il nome; i conoscenti usano il nome; gli sconosciuti usano appellativi generici (es. «Scusi, signora/signore», oppure formule neutre appropriate), senza conoscere automaticamente il nome. Predisporre livello di conoscenza per coppia di personaggi e aggiornamento tramite presentazioni e amicizie; non dedurre appellativi di genere dal nome. Persistenza locale e identificativo stabile. Test dei tre livelli, assenza soprannome, cambio nome e ricaricamento. Sviluppo autorizzato, non ancora implementato; multiplayer in pausa.

### DT-042 · Accompagnamento e passeggeri · 28/12/2026

Requisito utente: invitare un PNG a salire in auto solo se fisicamente vicino al giocatore/veicolo; alla discesa del giocatore il passeggero scende insieme a lui in posizione sicura, rimane vicino e può essere invitato a seguirlo. Nessun teletrasporto alla sede originaria (BUG-003). Proposta attuativa: invito contestuale, consenso del PNG, modalità attesa/accompagnamento, comando termina accompagnamento e ripresa della routine dalla posizione corrente; percorso con collisioni, distanza di seguito e gestione porte. P1 posizione, prossimità, discesa e seguito base; P2 persistenza; P3 posti disponibili e integrazione veicoli; P8 compatibilità impegni e routine. Priorità alta già approvata per DT-042; requisito integrativo richiesto, costo esterno stimato zero, complessità media-alta. Test vicino/lontano, salita/discesa, ostacoli, interruzione e regressione. Nessun multiplayer attivato.

### DT-045 · Approvazione 28/12/2026

Priorità alta, sviluppo autorizzato nei cicli P1 (collisioni, precedenze base e traffico di prova), P3 (circolazione autonoma, corsie, incroci, code, parcheggi, traffico ambientale), P8 (tragitti dei PNG coerenti con routine e impegni). Integra DT-035/042 e predisposizione P2P DT-011. Nessuna sovrapposizione o attraversamento di veicoli/pedoni; densità moderata variabile, evitare blocchi permanenti e teletrasporto visibile. Test intermedi e regressione, prestazioni iPhone da verificare. Se P1 già parzialmente sviluppato, integrare nel residuo del ciclo prima della sua chiusura. Multiplayer in pausa; nessuna spesa autorizzata. Questa registrazione non attesta implementazione o collaudo di DT-045.

### DT-030 / DT-037 · Orologio reale e ciclo giorno-notte · 28/12/2026

Requisito utente confermato: ora e data di gioco corrispondono all'ora locale del dispositivo (rapporto 1:1, nessuna accelerazione); quando fuori è notte anche la città è notturna. Proposta tecnica: alba/tramonto stagionali indicativi senza geolocalizzazione obbligatoria, illuminazione graduale, luci stradali e finestre, orari di negozi, routine PNG e traffico coerenti. Anticipazione proposta del ciclo visivo in P1, integrazione persistenza P2 e quotidianità completa P8; nessuna penalità per assenza e mantenere attività ludiche accessibili la sera. Test cambio giorno, fuso, ora legale e riapertura. Nessun servizio esterno o costo previsto. Requisito confermato, anticipazione P1 da approvare; nessuna implementazione attestata.

### DT-030 / DT-037 · Anticipazione approvata 28/12/2026

Utente autorizza orologio reale 1:1 e ciclo giorno-notte in P1 (1.2.0), illuminazione progressiva e luci coerenti con ora locale; P2 persistenza, P8 routine e attività sincronizzate. Nessuna penalità offline, attività serali accessibili. Alba/tramonto stagionali indicativi senza geolocalizzazione obbligatoria; verificare cambio giorno, fuso, ora legale e riapertura. Priorità alta. Nessun servizio esterno o costo autorizzato. Implementazione e collaudo da eseguire; multiplayer in pausa.


### 1.1.4 · P1 · 28/12/2026 · BUG-003, DT-042 e DT-043

In Auto si può invitare un amico entro 115 unità. Alla discesa resta vicino al giocatore. In Chat, Seguimi e Aspetta qui controllano un accompagnatore. Il seguito si interrompe alla porta, al viaggio rapido o se si perde il contatto. Posizioni in memoria fino al ricaricamento. Nel bosco e in città il tronco resta dietro al giocatore e la chioma davanti, con trasparenza locale. Nessuna modifica alle collisioni degli alberi. P1 aperto. Prossimi interventi approvati includono orologio locale e ciclo giorno-notte DT-030/037, traffico di prova DT-045.

### DT-044 · Genere facoltativo avatar · 28/12/2026

Requisito utente: schermata iniziale con genere M/F oppure non specificato, senza condizionare il gioco e rispettando le differenze. Proposta: non specificato come default, modificabile nel profilo, nessun vincolo estetico, professionale, economico o sociale; dialoghi neutri se non specificato, nessuna inferenza da nome/aspetto, scelta riferita esclusivamente all'avatar. Persistenza locale associata a ID stabile, compatibilità con salvataggi precedenti (default non specificato). P1 integrazione DT-044/041, P2 persistenza completa; priorità alta come DT-044, costo esterno zero previsto, complessità bassa-media. Test tutte le opzioni, modifica e riapertura, parità funzionale. Requisito richiesto; implementazione e collaudo non attestati.


### 1.1.5 · 28/12/2026 · P1 · DT-042 e DT-043

Auto mostra solo gli amici entro 115 unità e Solo io. Dopo 30 secondi di gioco attivo senza seguire né viaggiare, ogni amico torna a piedi al punto iniziale aggirando gli edifici. I menu sospendono il conto. Chiome separate anche davanti alle facciate e allineate ai tronchi fra copie della mappa. P1 aperto. Seguono orologio locale e ciclo giorno-notte DT-030/037, traffico DT-045.

🚀 1.1.5 · [Deploy 015d640](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52302999372) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52303163500). 👤 In attesa del collaudo utente.


### 1.1.6 · P1 · 28/12/2026 · DT-046 e DT-042

In auto tenere premuto Accelera o Maiusc per aumentare la velocità da 285 a 428 unità/s. A piedi torna Salta. Alla discesa il passeggero cammina verso il marciapiede più vicino (banchina fuori città). Solo dopo l’arrivo attende 40 ± 15 secondi di gioco attivo, estratti a ogni sosta fra 25 e 55 inclusi, poi rientra. Anche la fine del seguito usa il nuovo intervallo. I menu sospendono il tempo. P1 aperto. Seguono orologio locale e ciclo giorno-notte DT-030/037, traffico DT-045.

🚀 1.1.6 · [Deploy b564d3f](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52308456926) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52308631285). 👤 In attesa del collaudo utente.


### 1.1.7 · P1 · 28/12/2026 · DT-047 e DT-042

Aspetta qui porta gli amici dalla carreggiata al marciapiede prima della sosta di 25–55 secondi. Gesti casuali durante la sosta e nel tempo libero. Al Parco dei sogni Mia palleggia e un bambino alterna corsa e ballo. In Auto, Fai salire mostra gli amici entro 115 unità se il posto è libero. Fai scendere libera il posto senza far uscire il conducente. Scendi resta disponibile. P1 aperto. Seguono orologio locale e ciclo giorno-notte DT-030/037, traffico DT-045.

🚀 1.1.7 · [Deploy 0112921](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52313727633) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52313907910). 👤 In attesa del collaudo utente.


### 1.1.8 · P1 · 28/12/2026 · DT-042, DT-047 e DT-048

Mia inizia al Parco dei sogni, poi rientra in zona ospedale. Posizione unica per parco, auto e seguito. Nel parco la distanza di invito di Mia arriva a 230 unità per raggiungere la strada, altrove 115. Nora compila rapporti in Polizia ed Elio sistema la merce al supermercato. Dopo il turno escono e rientrano autonomamente. I quattro amici e i due lavoratori alternano uscite a piedi al parco, alla spiaggia e sul prato in ordine casuale. Turni brevi di gioco, senza orologio reale o salvataggio. I lavoratori sono personaggi di ambiente, i quattro amici restano i passeggeri selezionabili. P1 aperto. Seguono ciclo giorno-notte DT-030/037, traffico DT-045 e sincronizzazione completa P8.

🚀 1.1.8 · [Deploy e0433a3](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52323381933) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52323565892). 👤 In attesa del collaudo utente.


### 1.1.9 · P1 · 28/12/2026 · BUG-009

B5 · Baia delle stelle. Ogni personaggio nuota in base alla propria posizione, con bracciate alternate e increspature. Corpo immerso nascosto anche per il giocatore. La tavola resta riservata al giocatore. Ripresa della camminata a riva. P1 aperto. Seguono ciclo giorno-notte DT-030/037 e traffico DT-045.

🚀 1.1.9 · [Deploy a32c4ca](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52328743527) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52328958907).

🟢 PASS utente · 28/12/2026 · Nuoto e ritorno a riva alla Baia delle stelle. BUG-009 chiuso nella 1.1.9.


### 1.2.0 · P1 · 28/12/2026 · DT-030/037 e DT-045

Orologio e data locali 1:1, alba e tramonto stagionali indicativi per l’Italia senza geolocalizzazione. Illuminazione graduale, lampioni, finestre e fari. Luci consente Automatica, Giorno e Notte. Dormi modifica la luce nella stanza. Traffico di prova con 3 o 4 veicoli su due circuiti urbani, rallentamento e precedenza agli incroci comuni, controlli di distanza da auto e pedoni. Inversione di emergenza per ostacoli persistenti. Percorsi e velocità semplificati, senza simulazione completa di viabilità o orari di lavoro. P1 resta aperto per verifiche utente e attività residue, tra cui DT-013. P3 estende la circolazione, P8 sincronizza gli impegni.

🚀 1.2.0 · [Deploy e8e4591](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52331367414) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52331533545). 👤 In attesa del collaudo utente.


### 1.2.1 · P1 · 28/12/2026 · DT-045 · BUG-010

Le auto automatiche mantengono il senso del circuito. Dopo un blocco prolungato arretrano gradualmente fino a 34 unità, con luci bianche e controllo dello spazio posteriore. In coda e in attesa di precedenza restano ferme. Ripartono in avanti quando il passaggio è libero. Rotazione progressiva in curva. Nessun cambio ai comandi del giocatore. Un ostacolo permanente può mantenere ferma la fila. P1 aperto. Percorsi alternativi e gestione estesa delle code in P3.

🚀 1.2.1 · [Deploy 5910482](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52333079165) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52333301722). 👤 In attesa del collaudo utente.


### 1.2.2 · P1 · 28/12/2026 · DT-045 · BUG-011

Traffico automatico. Se un ostacolo persiste, la coda arretra a partire dall’ultima auto quando possibile. Dopo la retromarcia la prima valuta un sorpasso con rientro di circa 2,35 s o un’inversione ad arco di circa 1,85 s verso la corsia opposta. Controllo del percorso prima della manovra e della distanza durante il moto. Se manca spazio resta in attesa. Comandi del giocatore invariati. P1 aperto. Viabilità completa prevista in P3.

🚀 1.2.2 · [Deploy 1bb75e3](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52335406325) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52335617580). 👤 In attesa del collaudo utente.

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


### 1.2.3 · P1 · 28/12/2026 · DT-045 · BUG-012

Ogni veicolo automatico rivaluta il blocco ogni 10 secondi di immobilità nel gioco attivo. Può ripetere la retromarcia, liberare la precedenza o ripercorrere gradualmente una manovra interrotta. Se non c’è spazio attende. Il traffico anticipa il passo dei pedoni consentendo ai mezzi di allontanarsi. P1 aperto. Viabilità completa prevista in P3.

### DT-053 · Approvazione 28/12/2026

Utente approva DT-053 e la pianificazione proposta: P1 interazioni contestuali con tutti i PNG al lavoro (priorità alta); P2 sottostanze, porte, chiavi persistenti e prima camera hotel (alta); P6 abitazioni e hotel esplorabili e arredabili (normale); P8 orari e disponibilità dei lavoratori (normale). Sviluppo autorizzato, implementazione e collaudo da eseguire. Multiplayer in pausa; nessun costo esterno autorizzato.

🚀 1.2.3 · [Deploy c36cbbb](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52347234005) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52347454368). 👤 In attesa del collaudo utente.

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


## Piano operativo consolidato · 28/12/2026

Indice per dipendenze, non sostituisce lo storico né attesta nuove release. Le priorità e la collocazione delle ultime proposte sono provvisorie; rispettare le autorizzazioni specifiche già registrate. I concetti approvati non equivalgono a collaudi o pubblicazione.

| Ciclo | Attività consolidate |
| --- | --- |
| P1 | **🟢 DT-014: mappa 10×10 PASS utente**; prossimo DT-068 navigazione base + tap/click sull’atlante, poi curve extraurbane e popolamento, scuola DT-051/052 (unico filone) e motore partecipativo DT-049/042/047 (pilota villa/scuola), revisione DT-055 ambiente per ambiente, stabilizzazione, dialoghi, audio, interazioni universali, avatar grafico, animazione zaino singola, salvataggio base. Ordine delle attività residue da coordinare dopo collaudo mappa. |
| P2 | Identità, inventari individuali, salvataggi/migrazioni, qualifiche, guardaroba, sottostanze e chiavi, predisposizione P2P locale. |
| P3 | Viabilità completa sulla mappa 10×10 (DT-014 anticipata a P1), parcheggi, veicoli, autobus DT-035, scuola guida DT-058, personalizzazione veicoli base, trasporto sociale. |
| P4 | Economia, commercio, cucina, abiti modulari e corporature, cataloghi e guardaroba. |
| P5 | Scuola progressiva, assunzioni DT-056, qualifiche, prove e minigiochi professionali. |
| P6 | Case, camere hotel, arredamento e personalizzazione, proprietà e affitti. |
| P7 | Animali: guinzaglio/libertà, richiamo, addestramento, cibo/acqua, accessori e cura portatile nello zaino. |
| P8 | Routine e professioni PNG automatiche, relazioni, visite, inviti, eventi spontanei, bacheca DT-057, compleanni, stagioni/festività e temi avatar. |
| P9 | Bosco, campeggio e tesori DT-027, spettacoli DT-038, officina evoluta, aeroporto/viaggi DT-059, centro fotografico DT-060, nuovi ambienti approvati. |
| P3.1 / P10 | Prototipo P2P e multiplayer restano in pausa fino ad autorizzazione separata. |

Nuove strutture: ubicazione e progetto esecutivo da definire, nessuna edificazione automatica dei lotti liberi. Priorità alta proposta per avatar e revisione esistente; normale per nuove attività. Prima di ogni sviluppo verificare dipendenze, autorizzazioni e regressioni. Nessuna spesa esterna autorizzata. Dettagli e criteri in IDEAS.md.

### Integrazioni richieste 28/12/2026
- P2: predisporre persistenza delle relazioni e degli inviti DT-041/054.
- P8: amicizie e inviti autonomi dei PNG, risposte contestuali e iniziativa reciproca; priorità alta proposta.
- P9: piscina pubblica DT-038 con nuoto condiviso e arredi interattivi; priorità normale proposta, ubicazione da definire dopo ampliamento DT-014.
- Registrazione requisiti, non avvio sviluppo; nessun costo esterno previsto.


### DT-061/062 · Professioni artistiche e creatori virtuali · 28/12/2026
P5 proposta: carriera musicale e creatori di video virtuali, formazione e progressione integrate con DT-056. P9 proposta: studio musicale, concerti DT-038 e studio video DT-060/062. Priorità normale proposta; dipendenze avatar, animazioni, audio originale, persistenza, economia e ambienti. Solo identità e contenuti originali, nessuna pubblicazione esterna. Sviluppo specifico da autorizzare; costo esterno stimato zero.

### 1.2.4 · P1 · 28/12/2026 · DT-049/050/053 (prima tranche)

Chat a portata di voce (150 unità e stesso ambiente; in auto solo il passeggero), elenco dei personaggi aggiornato, chat chiusa fuori portata. Quattro amici, Lino al Parco dei sogni, Nora e Elio al lavoro e nel tempo libero. Lino può giocare a palla in pubblico con scambio animato e può rifiutare richieste di accompagnamento; non è trasportabile né impostabile come accompagnatore. I lavoratori rispondono sul proprio ruolo e rifiutano inviti durante il turno; per ora non sono accompagnabili. I loro movimenti e il traffico restano invariati. [PASS Node e Playwright Chromium](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52360777389) commit 0f02705. Ripristino dal commit 66694cf. P1 ancora aperto: restano surf condiviso, gioco a palla esteso, relazioni/appellativi, scuola variabile, revisione DT-055, audio e salvataggio base. Prossimo collaudo utente 1.2.4, poi sviluppo P1 residuo. P2–P9 secondo roadmap; multiplayer e servizi esterni in pausa.

🚀 1.2.4 pubblicata · [PR #2](https://github.com/zuzzurellone76/DreamTown-RP/pull/2) · merge 5d48d8c · [GitHub Pages PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52361273071). Chrome desktop online: titolo/versione, avvio, filtro iniziale (solo Sofia) e risposta al saluto verificati. Collaudo iPhone reale in attesa; nessuna regressione online completa dichiarata.


### DT-063 · Villa segreta approvata · 28/12/2026
P2 motore ambienti indipendenti e transizioni persistenti DT-053; P6 prototipo villa e primi portali; P9 espansione mondi fantascientifici. Priorità normale approvata. Conservare missione esistente e premio unico, ritorno sicuro, inventario e progressi; diario esploratore proposto. Collaudi intermedi e regressione mobile. Sviluppo autorizzato, non ancora eseguito; costo esterno stimato zero.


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


### DT-064 · Emergenze cittadine simulate (proposta)
P3 precedenze e percorsi mezzi di emergenza; P5 incarichi giocabili DT-056; P8 eventi occasionali e squadre autonome di polizia, ambulanza e pompieri. Priorità alta proposta. Eventi non traumatici con esiti positivi, nessuna ricompensa per causare incidenti. Sviluppo da approvare, costo esterno stimato zero.


### DT-064 · Approvazione 28/12/2026
🔵 Utente approva lo sviluppo delle emergenze cittadine simulate secondo pianificazione: P3 viabilità e precedenze, P5 professioni e interventi giocabili, P8 eventi occasionali e squadre autonome di polizia, ambulanza e pompieri. Priorità alta. Confermati tutti i requisiti registrati, inclusi esiti positivi, assenza di contenuti traumatici, nessuna ricompensa per provocare incidenti, partenza/intervento/rientro coerenti. Ubicazione caserma da definire. Costo esterno stimato zero; nessuna spesa autorizzata. Sviluppo autorizzato, implementazione e collaudo ancora da effettuare.


### 29/12/2026 · 1.2.4 · PASS generale utente e nuove richieste
🟢 PASS generale utente 1.2.4, screenshot da iPhone in B5. Non è un'attestazione di ogni prova singola. Richiesti ampliamento dei dialoghi professionali DT-041/053 e comandi contestuali acqua/attività condivise in spiaggia DT-065. Il tasto Salta è visibile durante il nuoto, da adattare al contesto. Proposta P1 priorità alta: dialoghi professionali, Nuota/Schizza, castello di sabbia e prime attività condivise nella revisione DT-055; P5 missioni professionali DT-056; P8/P9 giochi, relax, inviti spontanei ed estensioni della spiaggia. Dettagli in IDEAS.md e AMBIENTI.md, nuovi ampliamenti da approvare; gioco invariato, nessun servizio esterno o costo autorizzato.


### 29/12/2026 · DT-041/053/065 · Approvazione cumulativa
🔵 Pacchetto approvato integralmente: P1 dialoghi professionali, comandi contestuali acqua e castelli di sabbia/prime attività condivise; P5 incarichi; P8/P9 attività sociali, sport, relax, giochi acquatici e ulteriori attività della Baia delle stelle. Priorità alta P1, normale per estensioni. Sviluppo autorizzato, implementazione e collaudo da eseguire.

### DT-066 · Attività naturalistiche del bosco · proposta 29/12/2026
Integra DT-027 già approvata. P3 sentieri coerenti con mappa 10×10; P2 predisposizione inventario/diario, P8 inviti e routine, P9 raccolta di funghi immaginari e fiori, esplorazione, osservazione animali, fotografia, tesori naturali, picnic/campeggio e cura del bosco. Priorità normale proposta, costo esterno stimato zero. Dettagli in IDEAS.md; nuovi ampliamenti da approvare, non implementati.


### DT-066 · Approvazione e integrazione 29/12/2026
🔵 L'utente approva le attività del bosco e aggiunge risorse naturali a comparsa casuale (piccoli gruppi di funghi immaginari, fiori e altri elementi), che scompaiono dopo la raccolta. Predisporre inventario e stato persistente in P2, punti raggiungibili nella mappa P3, inviti P8 e raccolta dinamica P9; ricomparsa differita, stagionalità e frequenze da calibrare. Priorità normale, costo esterno stimato zero. Implementazione e collaudo da eseguire.


### DT-025/031/066 · Vendita del raccolto e ricettario · proposta 29/12/2026
Conferma utente sulla generazione dinamica DT-066. Nuova richiesta: vendere o cucinare il raccolto e apprendere ricette reperendo ingredienti. Integra P2 schema inventario/ricettario e transazioni, P4 commercio e cucina animata con ingredienti verificati, P5 formazione culinaria/professione cuoco, P8 pasti condivisi, P9 collegamento risorse naturali. Priorità alta proposta P4, normale successive estensioni; costo esterno stimato zero. Solo risorse virtuali appropriate, nessun denaro reale o indicazione di consumo di funghi selvatici reali. Dettagli IDEAS.md; proposta da approvare, non implementata.


### DT-067 · Sicurezza alimentare ed emergenza simulata · proposta 29/12/2026
Integra DT-066, DT-025/031, DT-050 e DT-064. Funghi interamente immaginari distinti nel gioco, nessun avviso automatico durante la raccolta; eventuale consumo di ingrediente non idoneo o piatto corrispondente genera malessere, soccorso simulato e cure generiche del medico, con esito positivo e feedback educativo. Nessun premio per provocare malessere, vendita/condivisione del piatto non idoneo bloccate; nessuna identificazione reale tramite aspetto, nessuna procedura clinica dettagliata. P2 schema, P4 ingredienti/ricette, P8 soccorsi, P9 bosco. Priorità normale proposta, costo esterno stimato zero. Proposta da approvare, non implementata.


### DT-067 · Approvazione 29/12/2026
🔵 Utente approva la proposta di sicurezza alimentare, emergenza e feedback educativo con specie immaginarie e cure generiche. P2/P4/P8/P9 secondo dipendenze. Sviluppo autorizzato, implementazione e collaudo da eseguire.

### DT-050 · Estensione educativa trasversale · proposta 29/12/2026
Utente richiede estensione dell'apprendimento mediante conseguenze quotidiane. Proposta motore contestuale riutilizzabile e rinforzo positivo senza incentivi al rischio: P2 storico locale opzionale, P3 educazione stradale, P4 cucina/economia, P5 scuola/lavoro, P7 cura animali, P8/P9 convivenza, privacy, responsabilità domestiche, ambiente e svago/balneazione. Conseguenze reversibili, feedback da PNG/diario, possibilità di rimediare, protezioni preventive per rischi gravi. Priorità normale proposta; dettagli IDEAS.md, estensioni da approvare, non implementate.


### DT-050 · Approvazione 29/12/2026
🔵 L'utente approva l'intero pacchetto di educazione attraverso le esperienze, diario locale incluso. P2/P3/P4/P5/P7/P8/P9 secondo roadmap. Implementazione e collaudo da eseguire.

### 29/12/2026 · Ricognizione delle decisioni residue
I cicli P0–P9 sono già autorizzati nel perimetro approvato, con collaudi intermedi e deploy automatico. Le annotazioni storiche di proposta non annullano le approvazioni successive. Non è necessario riapprovare P1. La più recente estensione DT-025/031/066 (filiera raccolta, commercio, ricettario, cucina) è stata successivamente approvata il 29/12/2026 (vedi voce seguente). Ulteriori dettagli/proposte non ancora chiusi: DT-051/052 materie e tipologie aggiuntive rispetto al nucleo approvato; DT-014 tracciato 10×10 e destinazione nuovi lotti, progetti esecutivi/posizione delle nuove strutture; DT-031/033/034/035/058 prezzi, compensi, rendite, capacità, ampliamento catalogo mezzi, patente e accesso alla guida; DT-030/037 meteo, progressione età e conseguenze dei bisogni da calibrare; DT-036 maneggio e ulteriori specie/servizi e DT-038 ulteriori strutture non espressamente approvate (palestra, teatro/luna park), senza edificazione automatica; ulteriori servizi immobiliari DT-033 non ancora concordati. Queste decisioni non bloccano P1 e potranno essere affrontate nel ciclo pertinente. P3.1/P10/A6, IA esterna, servizi esterni e costi restano in pausa/non autorizzati; richiedono approvazione separata solo se si decidesse di attivarli. Nessuna modifica al gioco.


### DT-025/031/066 · Approvazione 29/12/2026
🔵 Approvato il pacchetto cucina, ricette e commercio. P2 inventario, ricettario e persistenza; P4 mercato, dispensa e preparazione animata; P5 apprendimento e professione cuoco; P8 pasti condivisi; P9 integrazione con raccolta dinamica, DT-067 e DT-050. Sviluppo e collaudo da eseguire nei cicli pertinenti. L'approvazione esplicita residua individuata nella ricognizione precedente è acquisita; le altre decisioni di dettaglio restano da affrontare al momento opportuno, senza bloccare P1. Multiplayer, servizi esterni e costi restano esclusi.

### 1.2.5 · P1 · DT-065/055/041/053 · 29/12/2026
🧪 Candidata: comandi acquatici Nuota/Schizza e Cavalca su tavola, Salta a terra, gioco a palla con amici presenti, castello di sabbia progressivo (tre fasi, da soli o con amico disponibile), raccolta singola di cocco e conchiglia in spiaggia, rimozione dell'azione raccolta cocco dall'interno della casa sul mare. Dialoghi professionali di Nora/Elio con temi contestuali e scelte rapide, senza promesse di servizi non disponibili. Stato della spiaggia valido nella sessione, persistenza P2. Restano le estensioni P8/P9 e le altre attività P1; in attesa di collaudo e pubblicazione. Base di ripristino 3334fb40594a5672c23c7e863f824b76746d4d47.

### 1.2.5 · P1 · Esito automatico 29/12/2026
🟢 PASS [CI 52440119363](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52440119363) dopo correzione BUG-013 (deviazione pedonale anti-blocco). Code commit ec9375388f5d482fa75505ad7f988b87aaf7f526. DT-065/055/041/053 prima tranche spiaggia e dialoghi pronta al deploy autorizzato; collaudo utente da effettuare. P1 rimane aperto: scuola variabile DT-051/052, revisione ambienti DT-055, interazioni universali, audio, grafica avatar, salvataggio base. Le estensioni della spiaggia, bosco, cucina e sicurezza alimentare restano pianificate nei cicli approvati P2/P4/P5/P8/P9.

🚀 1.2.5 pubblicata (29/12/2026): commit 47880476e9e4ad8fdb48f7e13c5c1774f84eac0b, [GitHub Pages PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52440421510). Verifica Chrome online: versione 1.2.5, avvio, mappa, ingresso B5, Salta a riva e Nuota/Schizza in acqua, feedback Schizzi d'acqua. 👤 Collaudo utente iPhone reale in attesa. Prossimo P1: scuola DT-051/052 e revisione ambienti secondo roadmap.


### 29/12/2026 · PASS utente 1.2.5 e integrazione DT-049/042/047
🟢 PASS generale utente 1.2.5. Richiesta accompagnatori dinamici durante il seguito, con reazioni agli spruzzi (schizzi di risposta o lieve allontanamento), surf in compagnia, gesti spontanei in attesa sulla strada e azioni coerenti con il lotto. Proposta priorità alta P1, da anticipare al prossimo blocco rispetto alla scuola per completare la tranche B5: motore di reazioni contestuali e variazioni, attrezzatura virtuale indipendente, interruzione sicura, ritorno alla routine. P2 inventari individuali persistenti, P8/P9 ulteriori attività sociali. Integra DT-049/042/047/065/055/050 senza duplicati. Dettagli IDEAS.md; nuove estensioni da approvare. Nessuna modifica al gioco.


### DT-049/042/047 · Approvazione 29/12/2026
🔵 L'utente approva l'intera estensione reattiva e autorizza lo sviluppo secondo roadmap. Prossimo blocco P1 alta: acqua, terra, spiaggia, parco e aree verdi, reazioni autonome e interruzioni; rispettare limiti degli ambienti e del seguito attuali. P2/P8/P9 come pianificato. A seguire scuola DT-051/052 e revisione ambienti. Nessun multiplayer o costo autorizzato.

### 1.2.6 · P1 · DT-049/042/047 · 29/12/2026
🧪 Candidata: accompagnatore effettivo con controller contestuale separato dalla routine; risposte variabili a Schizza (splash o breve deviazione in acqua), tavola individuale distinta durante surf, transizioni acqua-riva, distanza e collisioni; in sosta gesti variabili in strada/spiaggia/parco/prato/bosco, deviazione graduale al marciapiede quando la strada resta occupata, osservazione/attività condivise già disponibili; passeggero con sguardi e commenti locali. Fischio discreto non musicale solo ad audio già attivo, con intervallo minimo. Movimento, cambio ambiente/seguito, «Aspetta qui», auto e attività esplicite gestiscono interruzione e ripresa. Nessuna modifica monetaria, inventario separato semplificato, nessun servizio esterno. Gli accompagnatori interni (porte e sottostanze), inventario effettivo persistente e attività future restano P2/P8/P9. Test automatici in corso; ripristino dalla 1.2.5 su fc6d2be5cae7c57664aca0a6889f792a2ed336be.

### 1.2.6 · Esito automatico · 29/12/2026
🟢 PASS [CI 52494443672](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52494443672). Prima tranche P1 DT-049/042/047 pronta al deploy autorizzato; collaudo utente da effettuare. Restano DT-051/052 scuola variabile e revisione ambienti DT-055, interazioni universali, audio, avatar, salvataggio base. Interni e inventari individuali persistenti P2 e ulteriori attività sociali P8/P9. Ripristino: fc6d2be5cae7c57664aca0a6889f792a2ed336be (codice 1.2.5).

### Pubblicazione 1.2.6 – 29/12/2026
🚀 DT-049/042/047 (accompagnatori contestuali) pubblicata: [GitHub Pages PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52494755040). Verifica online Chrome: avvio, versione 1.2.6, chat Sofia, comando Seguimi e conferma. 👤 Collaudo utente iPhone da eseguire. Prossimo blocco P1: scuola DT-051/052 secondo roadmap.

### 29/12/2026 · Collaudo utente 1.2.6 e patch prioritaria P1
🟡 PASS utente per tutte le altre funzionalità degli accompagnatori; segnalate doppie braccia durante surf (BUG-014), prospettiva/occlusione avatar-PNG (BUG-015), richiesta esplicita di seguito anche dentro gli edifici (DT-042/049, anticipata alla patch P1 limitatamente alle stanze esistenti). Approvata la correzione nell'ambito del riscontro. Interni futuri, sottostanze e inventari persistenti restano P2/P8/P9. Prima della scuola DT-051/052: patch 1.2.7 e collaudo.

### 1.2.7 · P1 · Bug grafici e seguito negli interni · 29/12/2026
🟢 BUG-014/015 e DT-042/049: collaudo automatico [PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52504322944). Corrette doppie braccia durante surf, ordinamento prospettico per piedi (giocatore, amici, lavoratori, bambini, parco e ospiti scenici), scostamento a distanza troppo ravvicinata a terra. Seguito attraverso porte delle 16 stanze esistenti, percorso continuo su corsie libere con ostacoli condivisi, chat locale, attesa/rientro autonomo anche dopo uscita del giocatore. Viaggio rapido separato, non trasferisce il PNG. Un solo accompagnatore come prima, nessun inventario persistente o sottostanze aggiunti. Ripristino: 766239ad5ef27805e076ca99a3aabb19a8a0f3c0 (gioco 1.2.6). Collaudo utente mirato ancora aperto. Prossimo P1: scuola DT-051/052.

🚀 1.2.7 pubblicata il 29/12/2026, [GitHub Pages PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52504712749). Chrome online: avvio, versione, Sofia accetta il seguito, ingresso nella villa A1 con Sofia ancora presente e interagibile («Aspetta qui»). In attesa del collaudo utente mirato; poi DT-051/052.


### DT-068 · Approvazione 29/12/2026
🔵 Utente approva sviluppo e pianificazione della navigazione intelligente. Priorità alta. P1 tocco/click su mondo libero, percorso praticabile più breve, ostacoli e annullamento immediato tramite joystick; P2 transizioni reali tra ambienti e porte; P3 itinerari con mezzi disponibili, salita/discesa, parcheggi, corsie e precedenze; P8 integrazione completa accompagnatori consenzienti e routine PNG. I collegamenti e le destinazioni auto devono produrre tragitti reali, non salti istantanei. P9 teletrasporto sbloccabile con animazioni originali, distinto dalla navigazione ordinaria, dettagli e accessi da definire. Confermati criteri di test e dipendenze in IDEAS.md; costi esterni stimati zero, nessuna spesa autorizzata. Sviluppo autorizzato, non ancora implementato né collaudato.

### DT-049/042/047 · Estensione partecipazione agli eventi interni · proposta 29/12/2026
🟣 Da valutare/approvare, priorità alta proposta. Integra il seguito negli edifici implementato in 1.2.7: gli accompagnatori reagiscono al tipo di evento con ruoli, animazioni e iniziative variabili, raggiungendo postazioni libere e mantenendo consenso, privacy, collisioni, prospettive e ripresa del seguito; nessuna modifica a saldo o progressi del giocatore. P1: motore comune, pilota Villa moderna (colazione/domestico) e Scuola in coordinamento con DT-052, quindi completare le 16 location una alla volta nell'ambito della revisione DT-055, mantenendo DT-068 secondo sua pianificazione approvata. P2: persistenza, inventario individuale e sottostanze; P4 pasti/spesa; P5 scuola/lavori; P7 animali; P8 iniziativa e inviti sociali; P9 nuovi ambienti e svago. Matrice in AMBIENTI.md, criteri di accettazione in IDEAS.md; test per singola location e regressione completa. Nessun costo esterno previsto. Sviluppo dell'estensione da approvare; versione online invariata 1.2.7, collaudo utente mirato ancora aperto.

### 29/12/2026 · Decisione utente: espansione DT-014 prioritaria e approvazione DT-049/042/047
🔵 Approvato integralmente il pacchetto di partecipazione contestuale degli accompagnatori negli interni, matrice 16 edifici, ruoli e animazioni variabili, limiti e dipendenze P1–P9 già descritti. 🔴 DT-014 (mappa 10×10) diventa la priorità primaria e il prossimo intervento P1, anticipata da P3 prima della scuola e dell'estensione accompagnatori. Conservare tutti i lotti e le location attuali; ampliamento modulare, 100 lotti totali, 64 nuovi, prevalentemente liberi, bosco e viabilità continua con diramazioni. Mantenere la raggiungibilità senza salti artificiali, adeguare bordi, raccordi e atlante alla nuova estensione e lasciare nuove destinazioni/edificazioni alle approvazioni e cicli pertinenti. DT-068 resta approvata; dopo DT-014 coordinare navigazione e le altre attività residue P1, senza scartarle. P3 mantiene il restante perimetro di mobilità. Nessuna spesa o multiplayer. Solo aggiornamento della pianificazione; sviluppo e collaudo dell'ampliamento da eseguire; nessun PASS della 1.2.7 inferito.

### 29/12/2026 · DT-014 · 1.3.0 candidata
Griglia 10×10 (100 lotti, 64 aggiunti senza edifici), coordinate dei 36 lotti e dei 16 edifici mantenute. Raccordi F2–A2, C6–C1 e F6–A1 conservati e prolungati fino a J2, C10 e J10; nuovo anello boschivo tra il raccordo est, il diagonale e quello sud. Atlante ridimensionato e coordinate dei lotti visibili; rendering degli alberi indicizzato per lotto. Modalità singola, scorciatoie della mappa esistenti, traffico urbano e interazioni mantenuti. DT-068 (navigazione fisica automatica) separata. Nessun servizio o costo esterno. Il nuovo tracciato è una scelta tecnica reversibile. PASS Node e Chromium su GitHub Actions. Dopo DT-014: collaudo utente mirato, poi DT-068 secondo P1. Ripristino: commit base 822a4ad64e6e18f2d3efd944167bd8982e30e843.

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

Sequenza: prossimo aggiornamento DT-068 con atlante interattivo; poi/insieme ove non ostacoli il collaudo, curve extraurbane e popolamento esterno (P1/P3). P2 predisposizione dati; P6 acquisto/costruzione/trasloco; P8 routine e famiglie, P4/P5/P7/P9 evoluzione fattorie. Non rinviare le altre attività P1 già approvate.


## 29/12/2026 · Priorità primaria gruppo PET · DT-020/024/036
🔵 L'utente richiede di anticipare e sviluppare congiuntamente tutti gli aspetti della gestione pet già approvati. Priorità 🔴 primaria, ciclo PET unitario anticipato rispetto a P7: avviare alla prima finestra utile dopo il lavoro già in corso su navigazione/viabilità DT-068 e mappa, senza interrompere un rilascio o saltare prerequisiti indispensabili. Non attendere il completamento integrale di P2–P6: anticipare nel ciclo PET le sole dipendenze necessarie (ID individuali, persistenza versionata e migrazione, inventario, monete virtuali, capacità abitativa, navigazione e interazioni, servizi e qualifiche pertinenti). Conservare il resto della roadmap e riallineare P7 per evitare duplicazioni. Sequenza tecnica interna: (1) adozione presso Cuccioli, specie e identità individuali, capacità per spazio, dati e salvataggi; (2) bisogni, alimentazione, acqua, igiene, riposo, felicità, salute e cure reversibili, accessori domestici/portatili; (3) guinzaglio, libero, richiamo, attesa, movimento sicuro e animazioni specifiche; (4) addestramento positivo, giochi, crescita, riproduzione, gare; (5) veterinario, pensione, pet sitter e professioni correlate già approvate. Sviluppare come sistema integrato con collaudi intermedi, un ambiente alla volta, regressione generale e pubblicazione autorizzata solo dopo test. Nessun peggioramento irreversibile durante assenza, nessuna morte, nessuna spesa reale. Razze/personalizzazione, cataloghi, capacità, prezzi, eventuale maneggio e ulteriori specie/servizi non ancora approvati: dettagli da definire, non estendere automaticamente il perimetro. Coordinare fattorie DT-069 senza confondere animali domestici e allevamento. Test adozione, saldo, inventario, bisogni, cure, animazioni, percorsi, richiamo, capacità, crescita, custodia, migrazione, riapertura e touch. Complessità alta; costo esterno stimato zero. Aggiornamento di pianificazione, nessuna implementazione o test eseguito.


### 29/12/2026 · DT-068 P1 · 1.3.2

In esterno, tocca lo scenario o un punto dell’atlante per partire. La linea tratteggiata indica il tragitto e il cerchio rosa la meta. Un altro tocco cambia destinazione. Joystick, frecce o apertura di un menu interrompono il viaggio. A piedi si raggiunge la porta se si seleziona un edificio. In auto il punto viene proiettato sulla strada. Il traffico può interrompere il tragitto dopo 12 secondi di blocco.

Ricerca A* su griglia periodica a 8 direzioni con semplificazione dei segmenti. La lunghezza è approssimata. Restano le collisioni del gioco, gli alberi scenici, il seguito esistente e i pulsanti di viaggio rapido precedenti. Per partire occorre essere fuori e sulla terraferma. Transizioni interne, conversione delle scorciatoie, gestione completa dei mezzi e dei compagni nelle fasi successive. Segue la priorità PET come da aggiornamento della roadmap. Ripristino della 1.3.1 da ff1c624c067f3dca1e1e167940ecba00a3dfcc2f.

🟢 PASS automatico locale. Verifica online e collaudo utente aperti.

🚀 29/12/2026 · DT-068 P1 · 1.3.2 pubblicata su main e58bb9f. Chrome online PASS avvio, versione e apertura atlante 10×10 con invito al tocco. Percorsi testati localmente. Collaudo iPhone e utente aperto. Priorità successiva PET.


### 29/12/2026 · DT-068 · BUG-016 · 1.3.3
Riscontro utente 1.3.2 su iPhone positivo sulla navigazione, FAIL sui pulsanti delle destinazioni. I 16 edifici, le 7 mete del bosco, Parco e Spiaggia ora avviano un percorso come il tocco sull’atlante. Stessa gestione per libro, chiave e tavola nello zaino e per «Vai in spiaggia» nella Casa sul mare. Da un interno si raggiunge la porta prima di uscire e proseguire. In auto restano veicolo e passeggero, con arrivo sulla strada. La discesa e l’ingresso restano manuali. Dall’acqua tornare prima a riva. Restano i limiti del traffico e del seguito della 1.3.2. Ripristino dal commit 73ff0bd. Priorità successiva PET.
🚀 29/12/2026 · 1.3.3 pubblicata c0ed083. Chrome online sulla pagina principale conferma 1.3.3 e apertura Mappa con Scuola. Verifica online del tragitto parziale per timeout del browser. PASS locale Chromium, collaudo utente aperto.


### 29/12/2026 · DT-068 · 1.3.3 · BUG-016
🟢 PASS generale utente su iPhone («Tutto pass»). BUG-016 chiuso. Le due schermate mostrano una nuova esigenza di educazione stradale nella navigazione automatica. Il PASS riguarda la versione attuale e non certifica le nuove regole di percorso.

### DT-068 / DT-045 / DT-050 · Navigazione automatica ed educazione stradale · 29/12/2026
🟠 Alta, P3 mobilità ed educazione stradale già approvate. Integrazione dei criteri richiesti. Resta primaria la gestione PET. Nessuna modifica alla guida manuale. Proposta tecnica da confermare prima dello sviluppo dell’estensione.

- Auto del giocatore in automatico sulla corsia destra rispetto al verso di marcia. Calcolare il percorso su corsie direzionate. Raccordare le svolte con curve continue, rallentare prima degli incroci e ripartire gradualmente. Evitare tagli di curva, viaggi sulla mezzeria e svolte istantanee. Mostrare sulla linea guida la traiettoria effettiva. Fermarsi davanti a ostacoli e dare precedenza ai pedoni in attraversamento.
- Pedoni e accompagnatori in automatico lungo i marciapiedi. Collegare porte, parco e spiaggia al marciapiede più vicino. Attraversare in città sulle strisce disegnate anche se il percorso è più lungo, con sosta al bordo e verifica del traffico nei due sensi. Se manca un passaggio sicuro, ricalcolare o avvisare. Mantenere liberi gli spostamenti nei prati e nel bosco. Fuori città prevedere banchine e attraversamenti sicuri dove mancano marciapiedi.
- Usare la stessa geometria per disegno e percorsi. La 1.3.3 calcola la meta auto sull’asse della strada e consente al pedone di tagliare l’asfalto. Fattibilità medio-alta, dipendenze DT-014/015, DT-042, DT-045, DT-068. Nessun servizio esterno, costo aggiuntivo stimato zero.
- Prove previste in B3 come nelle immagini, taxi in senso opposto, svolte a destra e sinistra, strada da attraversare con meta di fronte e strisce distanti, accompagnatore, incrocio occupato, bosco e raccordi ai bordi. Verificare i percorsi da pulsanti, atlante e scenario, interruzione manuale, fluidità su iPhone e regressione Chromium.


### 29/12/2026 · DT-068 / DT-045 / DT-050 · 1.3.4
Estensione approvata dall’utente e implementata nel navigatore automatico del giocatore. In auto il percorso usa corsie direzionate a destra, svolte raccordate, rallentamento e ripresa progressiva. A piedi, avatar e accompagnatore usano marciapiedi, banchine e attraversamenti disegnati sulla stessa rete di percorsi. Sosta al bordo, controllo del traffico, messaggio educativo e precedenza durante il passaggio. Una meta pedonale sull’asfalto viene adattata a un punto vicino fuori dalla carreggiata. Nei prati e nel bosco restano possibili tratti liberi. Guida manuale e routine autonome degli altri personaggi invariate.
PASS locale automatico su f50c428. Da verificare fluidità, code e resa delle svolte su iPhone. Ripristino 1.3.3 da d85365bfd090b3013a86d7b8f285bf67e7619113. Prossimo ciclo prioritario PET.


🚀 29/12/2026 · DT-068 · 1.3.4 pubblicata su main 50cef48. 🟢 PASS avvio online su Chrome, versione 1.3.4 confermata nel titolo e nel gioco dopo ricarica. Collaudo utente iPhone aperto. Prossimo gruppo PET.

### 29/12/2026 · DT-068 · 1.3.5

Guida automatica in coda. Il giocatore identifica il veicolo più vicino nella stessa corsia e adegua la velocità al distacco, anche in arresto e ripartenza. Scelta la variante di accodamento senza sorpasso automatico del giocatore. 🟢 PASS utente del 30/12/2026 · PET 5 completato (Cuccioli B3, Veterinario E1 e Pensione animali E2). Dispositivo non specificato nella conferma. Ripristino 1.3.4 da 7d6394b70935e0c76884db2f132d0f25e32e85ba. Segue PET.

🚀 29/12/2026 · 1.3.5 su main 7d8e003. 🟢 PASS avvio Chrome su GitHub Pages, versione confermata nel titolo e nel gioco. 👤 Conferma iPhone aperta.

### 29/12/2026 · DT-068 · 1.3.6

🟢 PASS utente 1.3.5 in coda. Auto → scelta del veicolo e del passeggero. Cammino visibile fino al bordo strada, portiera animata, salita solo all’arrivo di entrambi. Joystick per interrompere. Veicolo temporaneo, senza modifiche alla proprietà. 👤 Da confermare su iPhone. Segue PET. Ripristino da 1ad45af282bf50c52024a236b7ac3672f984a19c

🚀 29/12/2026 · 1.3.6 su main 3a50958. 🟢 PASS avvio Chrome su GitHub Pages, versione confermata nel titolo e nel gioco. 👤 Conferma iPhone aperta.

### 29/12/2026 · PET 1 · 1.4.0

🟢 PASS utente 1.3.6 salita in auto. DT-020/024/036 · Tre animali nella casa iniziale e uno in passeggiata, scelta utente. Adozione e cambio solo da Cuccioli. Sei esemplari già presenti, uno per specie con ID stabile, nome di fantasia e coccola interrompibile. Menu Animali con elenco, stato, lascia a casa e percorso verso Cuccioli. Salvataggio locale v1 limitato agli animali in questo browser. Nessun prezzo introdotto. 👤 Collaudo PET 1 su iPhone aperto. Segue PET 2, bisogni e cure reversibili. Ripristino 1.3.6 da 7c537dfa6631632034ef00ca610edfe8a2bf2138 senza cancellare i dati locali.

🚀 29/12/2026 · 1.4.0 su main 6a38789. 🟢 PASS Chrome su GitHub Pages, avvio e menu Animali 0/3 con Vai a Cuccioli. 👤 Conferma iPhone aperta.

### 29/12/2026 · PET · 1.5.0

🟢 PASS utente 1.4.0. Anticipati su richiesta elementi PET 3–4. DT-020/036 · Tre varianti grafiche per specie (18 esemplari), adozioni distinte, tre posti e un compagno attivo. Disegni Canvas, guinzaglio, esplorazione libera vicino al giocatore, richiamo, braccio, pappagallo sulla spalla con giro spontaneo o a comando. Gioca e tocca un punto libero vicino per il riporto. Rientro alla Villa moderna con tragitto pedonale e andature diverse oppure volo diretto. Salvataggi v1 letti come variante iniziale, v2 alla modifica. Movimento e rientro simulati in sessione, al riavvio gli animali congedati sono a casa. 👤 Collaudo iPhone aperto. Segue PET 2, bisogni e cure reversibili. Ripristino del codice da 6c49d157af816c25ebd2c548c681fbf6960f19f7 conservando i dati v2 (1.4.0 non li legge).

🚀 29/12/2026 · 1.5.0 su main b309cb1. 🟢 PASS Chrome su GitHub Pages, avvio e menu Animali. 👤 Conferma iPhone aperta.

### 30/12/2026 · PET · 1.6.0

Riscontro utente 1.5.0 positivo sulla grafica e sulle altre funzioni, integrazioni richieste in villa e nei negozi. DT-020/024/036 · In Villa moderna gli animali esplorano la stanza e si fermano evitando i mobili. Tocca il cucciolo o scegli Porta con te sulla sua scheda in Animali. Un solo compagno attivo. Reparto Giochi per animali in Cuccioli e Supermercato, accessibile dal menu Animali o usando gli oggetti dei due negozi. Pallina e frisbee, 5 monete virtuali ciascuno, acquisto unico condiviso tra i cuccioli. Disponibili da Zaino e Animali → Gioca. Salvataggio locale v3 conserva i giochi e legge v1/v2. Saldo e altri oggetti restano di sessione. 👤 Collaudo iPhone aperto. Segue PET 2, bisogni e cure reversibili. Ripristino del codice da 726642713ec025d35b84fdd9f33b987aec224f20 conservando i dati v3 (1.5.0 non li legge).

🚀 30/12/2026 · 1.6.0 su main b805893. 🟢 PASS Chrome su GitHub Pages, avvio e menu Animali con istruzioni Villa moderna. 👤 Conferma iPhone aperta.

### 30/12/2026 · 1.7.0

🟢 PASS utente 1.6.0. DT-031/067 · Spesa consapevole. Supermercato, Cuccioli (giochi), pizzeria e gelateria usano il carrello della visita. Ogni articolo costa 5 monete virtuali. Toccare 🛒 per togliere prodotti o raggiungere la cassa a piedi. Compro e Lascio aggiornano il totale e le monete mancanti. Solo a pagamento concluso si ricevono gli articoli scelti e si liberano gli altri. Uscendo dalla porta o con la mappa, il commesso invita con gentilezza a pagare, lasciare tutto o continuare la spesa. Nessuna penalità. I giochi per animali restano acquisti unici salvati in locale v3. Saldo, carrello e alimenti restano di sessione. 👤 Collaudo iPhone aperto. Segue PET 2, bisogni e cure reversibili. Ripristino del codice da 30478a1d467c47bc788eaa6cc0bcbd43ea3856ea.

🚀 30/12/2026 · 1.7.0 su main b246637. 🟢 PASS Chrome su GitHub Pages, avvio.

🟢 30/12/2026 · PASS utente 1.7.0 · DT-031/067. Collaudo acquisti concluso per carrello, scelta alla cassa e promemoria del commesso. Dispositivo non specificato nella conferma.

### 30/12/2026 · 1.8.0

DT-020/024/036 · PET 2. In Animali apri Bisogni e cure o il messaggio del singolo cucciolo. In Villa moderna puoi anche toccare un residente. Sei indicatori personali e kit gratuito a casa o in passeggiata a piedi. Alimento per specie, acqua, pulizia, riposino, coccole e cura del malessere con animazioni interrompibili nel pannello. Il riporto aumenta la felicità. Ogni 30 secondi di simulazione attiva i bisogni diminuiscono, più lentamente a casa. La salute cala solo con bisogni molto bassi e recupera con le attenzioni. Nessuna morte o penalità permanente. Nessun recupero del tempo trascorso fuori gioco. Salvataggio locale v3 esteso con campo opzionale care, compatibile con v1–3. Nessun acquisto richiesto. 👤 Collaudo iPhone aperto. Segue PET 3, completare attesa e movimento sicuro, mantenendo le funzioni anticipate. Ripristino del codice da ed6493dbc3e436f738746a000074cdd81e7dc6fb.

🚀 30/12/2026 · 1.8.0 su main 3cbb814. 🟢 PASS Chrome su GitHub Pages, avvio. 👤 Conferma iPhone aperta.


## 30/12/2026 · Priorità post-PET: creazione avatar e salvataggio completo · DT-021/022/031/039/040/044/055
🔵 L'utente autorizza il ciclo integrato AVATAR/SAVE immediatamente dopo conclusione e collaudo del gruppo PET DT-020/024/036, prima di riprendere la roadmap ordinaria. Priorità primaria post-PET. Riutilizzare requisiti già approvati: creazione guidata del personaggio principale, nome di fantasia e soprannome facoltativo, genere M/F/non specificato, ID stabile, altezza/corporatura/proporzioni/muscolatura/forme indipendenti dal genere, viso/occhi/capelli/lentiggini/espressioni secondo opzioni registrate, abiti modulari e accessori adattati al corpo, anteprima, nessun vantaggio o giudizio sul corpo. Dotazione iniziale casa, bicicletta, 200 monete solo per nuova partita, senza duplicazioni o sovrascrittura dei progressi esistenti. Modifiche successive tramite profilo e locali appropriati secondo DT-021/022/055. Predisporre identità multiple e famiglie DT-040 senza anticipare necessariamente l'intera simulazione familiare. Salvataggio locale automatico/manuale dello stato effettivo disponibile: posizione e ambiente/stanza, avatar, saldo, inventario, animali e loro bisogni/progressi, proprietà, veicoli, missioni, relazioni e altre funzioni implementate; schema versionato ed estensibile, migrazione PET v1–3 e successivi formati effettivi senza perdita dati, ripresa in posizione valida, gestione attività interrotte senza duplicare premi/acquisti, nessun peggioramento offline. Backup esportabile/importabile con validazione e protezione da sovrascrittura accidentale; reset con doppia conferma, offerta backup, cancellazione dei soli dati di gioco e ritorno alla creazione. Segnalare limiti della persistenza browser/iPhone e possibilità di cancellazione dei dati sito; niente cloud o servizi esterni. Test Chromium: nuovo profilo, combinazioni grafiche, modifica, salvataggio/riapertura in interni/esterni, saldo e inventario, migrazione PET, backup valido/corrotto, reset/annulla, assenza offline, regressione touch e tastiera; collaudo utente iPhone e deploy secondo AGENTS.md. Anticipare solo dipendenze necessarie P2/P4, riallineare fasi successive senza duplicazioni. Complessità alta, costo esterno stimato zero. Pianificazione autorizzata; nessun codice o test eseguito in questo aggiornamento documentale. Non interrompere il ciclo PET in corso.


### 30/12/2026 · Compleanno avatar — estensione DT-030/039/040/044/054, ciclo AVATAR/SAVE
🔵 Requisito utente: aggiungere giorno e mese del compleanno di fantasia alla creazione del personaggio principale, modificabile nel profilo e persistente nel salvataggio locale. Nessuna data anagrafica reale né anno di nascita richiesti. Validare date e migrare profili precedenti senza inventare compleanni; predisporre calendario annuale e identificativo evento per evitare duplicazioni. Integrare nel ciclo post-PET il campo e la persistenza; mantenere in P8 le feste complete già approvate (auguri, inviti, regali, torta, candeline, decorazioni, animazioni, compleanni PNG e foto virtuali locali ove disponibili). Calendario locale reale, nessuna penalità per assenza. Gestione 29 febbraio e recupero festa da definire. Test validazione, modifica, salvataggio, migrazione, reset e ricorrenza annuale. Priorità primaria per campo avatar; costo esterno stimato zero. Nessun codice o test eseguito in questo aggiornamento.

### 30/12/2026 · 1.9.0

DT-071 approvata il 30/12/2026, integrazione PET 3 e DT-049. Se ha molta fame, sete, sonno o malessere, il cucciolo chiede cure prima di giocare e può fermarsi al sicuro. La bassa felicità da sola consente ancora il gioco. Guinzaglio di 68 unità con arresto dell’avatar, posizione laterale e profondità corretta. Da libero esplora fino a circa 190 unità e riprende a vagare dopo 3,5 secondi di attesa tra lanci. Pallina e frisbee senza limite numerico di lancio su percorsi liberi. Riporto verso la posizione aggiornata, anche in movimento nello stesso ambiente. Fine gioco attende la consegna se il lancio è in corso. In baia il cane nuota e riporta, il pappagallo vola, gli altri aspettano sulla riva. Fai un giro mantiene il pappagallo in esplorazione tra appoggi vicini fino al richiamo. Con un amico al seguito vicino a piedi su percorso libero, Animali propone coccole e lanci a turno. Salvataggi invariati, nessun servizio a pagamento. 👤 Collaudo iPhone aperto. Segue PET 4, addestramento positivo e crescita. Ripristino del codice da 424ef0e546717aff7141524f998b04584550d1b3.

🚀 30/12/2026 · 1.9.0 su main 0832494. 🟢 PASS Chrome su GitHub Pages, avvio. 👤 Conferma iPhone aperta.

### 30/12/2026 · 1.9.1

DT-071 · 🟢 PASS utente 1.9.0 per le modifiche, con segnalazione sulle chiome. In 1.9.1 il pappagallo in volo o su un appoggio alto viene disegnato dopo le chiome. Le zampe si posano sul bordo superiore in base alla scala dell’albero. Stessa regola per le pause spontanee. Invariati appoggi sui tetti, soste al suolo e profondità degli animali terrestri. Segue PET 4, addestramento positivo e crescita. Ripristino del codice da d1712126279197d0ffa5271a89b2710466f98d3d.

🚀 30/12/2026 · 1.9.1 su main f1d7d4e. 🟢 PASS Chrome su GitHub Pages, avvio.

🟢 PASS utente 1.9.1 · DT-071. Confermata la correzione del volo e delle soste del pappagallo sulle chiome. Anomalia chiusa.

### 30/12/2026 · 1.10.0

DT-020/024/036 · PET 4. Approvati e implementati allenamento positivo, comandi, crescita, gioco di memoria e gare. Aprire Allenamento da Animali con compagno a piedi o toccando un residente in Villa moderna. Due comandi comuni e una specialità per specie. Dopo l’animazione fai i complimenti. Tre stelle per imparare un comando. Una stella per ciascuno apre la Coppa delle zampe, 5 prove di precisione contro Pip, senza timer. Memoria con sequenze da 1 a 5. Crescita con lodi, cure utili, riporto e giochi. Giovane a 8 punti, adulto a 24, aumento visibile della taglia. Nessuna penalità per assenza. Progressi individuali locali v3 opzionali, nessun costo. 👤 Collaudo iPhone aperto. Riproduzione separata da questa versione, da trattare prima di PET 5. Ripristino del codice da 1922a366d8c670e239436e83d1f2bf7bd49040c8.

🚀 30/12/2026 · 1.10.0 su main 510da3f. 🟢 PASS Chrome su GitHub Pages, avvio. 👤 Conferma iPhone aperta.

### 30/12/2026 · 1.10.1

DT-020/024/036 · PET 4. A tre stelle il comando compare in Animali per il compagno a piedi e nella scheda del residente toccato in villa. Valgono anche le stelle già salvate. Le esibizioni rispettano i bisogni e non assegnano punti. Girati usa otto pose a intervalli di 45° sul posto per le sei specie, anche in allenamento. Vola in cerchio resta distinto. 👤 Collaudo iPhone aperto. Ripristino da ae2d7ef6bfadb1ba68c7afd41884b1344f44c391.

🚀 1.10.1 · 67e1c2d · 🟢 PASS avvio online su Chrome. 👤 Collaudo iPhone aperto.

🟢 PASS utente 1.10.1 · Comandi imparati e rotazione sul posto. 30/12/2026.

### 30/12/2026 · 1.11.0

DT-020/024/036 · PET 4. In Villa moderna aprire Animali → Un nuovo cucciolo. Due adulti della stessa specie (24 punti ciascuno), senza bisogni segnalati, rientrati o con il giocatore, un posto libero. Scegliere un nome di fantasia diverso da quelli dei genitori. Un solo piccolo, terza variante disponibile, senza costi. Schiusa per tartaruga e pappagallo. Uscire prima della fine annulla. Genitori nella scheda, dati locali v3 compatibili. Il compagno attivo rimane invariato. 👤 Collaudo iPhone aperto. Segue PET 5, veterinario, quindi pensione e pet sitter. Ripristino del codice da fcadce2282bcef9a5b883ea4f4b087fec7284c3b.

🚀 1.11.0 · 93026d2 · 🟢 PASS avvio online su Chrome. 👤 Collaudo iPhone aperto.

### 30/12/2026 · DT-072

DT-072 · 🔴 Approvata, in sviluppo. Adozioni da parte di PNG e visitatori. Chat locale in entrambe le direzioni, scelta e controproposte, consenso finale, posto liberato e custodia presso il residente oppure uscita definitiva con il visitatore. Dipendenze DT-041, chat di prossimità, routine e archivio PET. Fattibile in locale senza nuovi costi. Verificare annullamento, minori, persistenza, attività e ricambio dei visitatori.

### 30/12/2026 · 1.12.0

DT-072 · In chat locale scrivi «Vuoi adottare Luna?» oppure rispondi all’invito 💬🐾 del PNG. Apri proposta, accetta o proponi un altro animale, rivedi e conferma oppure annulla. Un posto per ciascuno dei sei residenti abilitati, Lino escluso. Animali in viaggio esclusi. Le adozioni definitive liberano spazio, conservano i nomi dei genitori e proteggono il salvataggio locale dalle modifiche concorrenti. I residenti alternano custodia a casa simulata, passeggiata e gioco. Quattro visitatori 🧳 a rotazione, 136 nomi, chat, seguito a piedi in esterni, attesa, gioco e adozione. Partenza definitiva con il piccolo, nessun archivio dei visitatori tra sessioni. Nessun servizio esterno o pagamento. 👤 Collaudo iPhone aperto. Rimane aperto anche il collaudo utente delle nascite. Segue PET 5, veterinario. Ripristino del codice da 4d75f5c584f5079fd31f88e3f369de41f967e107.

🚀 1.12.0 · 0b78b07 · 🟢 PASS avvio online su Chrome. 👤 Collaudo iPhone aperto.

🟢 PASS utente 1.12.0 · DT-072 adozioni e visitatori.

### 30/12/2026 · 1.12.1

DT-072 · Otto visitatori esterni simultanei anziché quattro, otto punti di partenza. Invariati residenti, nomi, ricambio e adozioni. Ripristino da 33fee9c2e9c5a8976dd71484ff87b8a4e4d6151c. 👤 Collaudo aperto.

🚀 1.12.1 · 4ef0575 · 🟢 PASS avvio online su Chrome. 👤 Collaudo iPhone aperto.

🟢 PASS utente 1.12.1 · Otto visitatori.

DT-072 · 30/12/2026 · Patch approvata pronta sul ramo dt-072-nomi-visitatori, commit 72521160d16d4ed55f13ff590d1fcf927844d921. Integrare nel prossimo sviluppo prima della regressione e del deploy. 57 nuovi nomi singoli, da 136 a 193. Restano 8 visitatori originali senza identità, sembianze o comportamenti associati. Emma già residente, Lara e Mina già presenti. Nessuna pubblicazione della patch ora.

DT-072 · Aggiornamento patch in attesa. Integrare il ramo dt-072-nomi-visitatori fino al commit 90cdfae4adacc6d067c60f9d8880a6307e3984e3 incluso alla prossima versione. Dieci nomi aggiuntivi da Mako Mermaids, totale 203. Rita ed Erik già presenti. 🟢 PASS locale visitors.cjs, guestcheck.py, exchange.py.

### 30/12/2026 · 1.13.0

DT-020/024/036 · PET 5. Da Animali presso Cuccioli, visita animata del compagno in tre passaggi con scelta degli strumenti e possibilità di interrompere. Alla fine salute al 100%, conteggio visite e indicazione del prossimo bisogno. Pensione con ritiro sul posto senza altro compagno. Pet sitter in Villa moderna per i residenti. Custodia gratuita, progressiva durante la partita, nessuna perdita per assenza. Posti riservati, niente adozione o nido durante la custodia. Salvataggi locali v3 compatibili. DT-072 integrata la patch nomi inclusa Mako Mermaids, 203 nomi e 8 visitatori. 👤 Collaudo iPhone aperto. Professioni giocabili separate dai servizi. Dopo il ciclo PET priorità a creazione personaggio, compleanno e salvataggio locale con reset. Ripristino del codice da 702c953e8c3b6a7b7d7effc769337f9db20c21f3.

🚀 1.13.0 · 4b8b847 · 🟢 PASS avvio online su Chrome. 👤 Collaudo iPhone aperto.

🟢 PASS utente 1.13.0 · Servizi PET 5. Richiesta separazione delle sedi.

### 30/12/2026 · 1.14.0

PET 5 · Due lotti boschivi senza edifici convertiti mantenendo la griglia 10×10 e le 16 sedi esistenti. Veterinario E1, banco 🩺 per le visite. Pensione animali E2, campanello 🛎️ per affido e ritiro. Entrambi disponibili sulla mappa, nella chat e dal menu Animali nella sede pertinente. Cuccioli B3 conserva adozioni, alimentazione e acquisti. Pet sitter in villa e custodie v3 invariati. 👤 Collaudo aperto. Segue creazione personaggio e salvataggio locale. Ripristino da 082654744a4c37c54ec8a1e796f061ef0d4ffa96.

🚀 1.14.0 · 3772e3a · 🟢 PASS avvio online su Chrome e mappa con le due nuove destinazioni. 👤 Collaudo iPhone aperto.


### DT-072/042/054/068 · Coerenza sociale e trasporto visitatori · 30/12/2026
💡 Estensione proposta, priorità alta: visitatori adulti possono accettare o rifiutare invito in auto con risposta contestuale variabile; se destinazione concordata, mantenere impegno e salire con consenso e posto disponibile, altrimenti spiegare impedimento e proporre alternativa. Rinviare ricambio durante attività condivisa o viaggio ove possibile; se devono partire, salutare prima, scendere in luogo sicuro se necessario e allontanarsi fisicamente, poi rimuovere fuori vista. Conservare autonomia, otto visitatori, protezioni minori DT-050, adozioni e sicurezza stradale. Dipendenze chat, posti auto, navigazione e timer visitatori. Test accettazione/rifiuto, accordo parco, auto piena, congedo durante seguito/viaggio, ricambio e regressione adozioni. Complessità media-alta, costo esterno stimato zero. Collegato BUG-018; ampliamento funzionale da approvare, proposta di patch insieme a BUG-017 senza rinviare ciclo AVATAR/SAVE. Nessun codice modificato.


### 30/12/2026 · Approvazione patch BUG-017 / BUG-018 e DT-072
🔵 Approvazione esplicita utente: correggere associazione gusti gelateria e congedo improvviso visitatori; autorizzata anche estensione trasporto e coerenza sociale DT-072/042/054/068 secondo criteri sopra registrati. Priorità alta, unica patch prima del ciclo AVATAR/SAVE, mantenendo autonomia, consenso, sicurezza minori e otto visitatori. Verificare cause, test mirati e regressione Chromium, aggiornare registri e pubblicare secondo autorizzazione permanente AGENTS.md. Nessun costo esterno autorizzato. Questa registrazione non attesta implementazione, test o deploy.


### DT-073 · Versione visibile accanto al nome del gioco · 30/12/2026
🔵 Richiesta diretta utente: mostrare la versione effettiva della build accanto a DreamTown nell'HUD in alto a sinistra, anche durante il gioco e negli interni. Usare unica fonte di versione coerente con release e titolo, senza valore fisso obsoleto; caratteri compatti leggibili, evitare sovrapposizioni con saldo e zaino su iPhone. Priorità alta per diagnosi bug, integrare nella prossima patch BUG-017/018. Complessità bassa, nessun costo esterno. Test corrispondenza versione, viewport mobile/desktop e regressione HUD. Nessun codice modificato o test eseguito.


### 30/12/2026 · DT-021/044/055/072 — fisionomie individuali nel ciclo AVATAR/SAVE
🔵 Estensione richiesta direttamente dall'utente: editor con varianti indipendenti di forma viso, occhi, sopracciglia, bocca, naso, orecchie, altezza e corporatura (snella, media, robusta, atletica e proporzioni), carnagione, capelli, accessori ed espressioni; anteprima e persistenza locale. Nessun giudizio o vantaggio legato al corpo, nessuna limitazione per genere. Riutilizzare lo stesso renderer parametrico per giocatore, residenti e visitatori, con combinazioni differenziate e stabili per identità durante la permanenza, abiti e animazioni adattati, collisioni e punti di ancoraggio coerenti. Per nomi evocativi di serie TV, soltanto richiami generici di stile, capelli e corporatura, mantenendo identità e design originali secondo AGENTS.md; niente copie fedeli di attori/personaggi, loghi o asset protetti. Priorità primaria nel ciclo AVATAR/SAVE dopo patch BUG-017/018/DT-073. Test varietà visiva, stabilità, salvataggio/migrazione, animazioni, accessori, interni/esterni, auto, touch e prestazioni con otto visitatori. Complessità medio-alta, costo esterno stimato zero. Numero preciso di varianti e combinazioni da calibrare; nessun codice o test eseguito.


### 30/12/2026 · 1.14.1

BUG-017, BUG-018, DT-072 trasporto e DT-073 · 🟢 PASS automatico. 👤 Collaudo utente aperto. Ripristino dal commit c8b8eec9a8fd99a0a6062803f89b8a9bd9cbb127. Segue AVATAR/SAVE con fisionomie, compleanno e salvataggi locali.

🚀 1.14.1 · 478f70b · 🟢 PASS avvio, titolo e versione in gioco su Chrome all’indirizzo principale GitHub Pages. Il link con parametro ?v=1.14.1 mostrava ancora 1.14.0 durante la verifica. 👤 Collaudo utente aperto.

🟢 PASS utente 1.14.1 · 30/12/2026 · BUG-017, BUG-018 e DT-073. Collaudo chiuso.


### 30/12/2026 · 1.15.0

AVATAR/SAVE · Prima versione per un profilo attivo con ID persistente, contatti virtuali, editor, data di fantasia, dotazione e ripresa locale. 🟢 PASS automatico. 👤 Collaudo utente iPhone aperto. Verificare anteprima, movimento, riapertura, esportazione in File e importazione su Safari. Più profili e famiglie restano nell’evoluzione DT-040, feste complete in P8. Per ora il 29 febbraio ricorre negli anni bisestili. Ripristino del codice da be4839451fc20d935463b0e531c31d28af69b067 dopo backup. I client precedenti non leggono dreamtown.game.

🚀 1.15.0 · d4ad112 · GitHub Pages completato. 🟢 PASS online Chrome su indirizzo principale dopo ricarica. Confermati versione, 200 monete, apertura editor, campi compleanno e comando Partita e backup. 👤 Collaudo iPhone aperto.


### 30/12/2026 · 1.15.1

DT-055 · Estensione editor e correzioni BUG-019/020. 👤 Ripetere su iPhone il controllo dei colori, delle gambe e dei nuovi abiti dopo la riapertura. Ripristino del codice da 11faa6f632fa30cbfa4db068c4a20cf4cac2afb4 dopo esportazione. La versione precedente non riconosce le nuove opzioni, scegliere capi compatibili prima del ripristino. DT-040 resta separato.

🚀 31/12/2026 · 1.15.1 · 1ad20df · GitHub Pages completato. 🟢 PASS online Chrome, versione in gioco e sei opzioni verificate in Avatar → Stile. 👤 Ricontrollo Safari iPhone aperto.

🟢 PASS utente · 31/12/2026 · 1.15.1 · Collaudo avatar concluso. Chiusi BUG-019 (colori) e BUG-020 (gonna). Confermati i nuovi capi e cappelli della patch DT-055.


### 31/12/2026 · 1.16.0

🔴 Macrogruppo prioritario scelto dall’utente · Abitazioni. Invariato l’ordine relativo degli altri gruppi. DT-053/055/026 · Prima sottostanza della Villa moderna con quattro scelte di arredamento. Dopo il PASS, proseguire con struttura delle abitazioni e associazione fra residenza, proprietario e lotto, prima di acquisti, ampliamenti e trasferimenti. Gioco singolo. DT-040 · Supporto alla separazione delle case. Profili locali indipendenti in Avatar → I miei personaggi. Nuclei familiari e portafogli condivisi rinviati. Nessun trasferimento automatico tra partite. Ripristino del codice da eaf36a78b1a2b145a54a969fc95413db595d9d67 dopo backup di ciascun profilo. La 1.15.1 vede solo la partita originale.

🚀 1.16.0 · 0848434 · GitHub Pages completato. 🟢 PASS online Chrome per avvio, versione e pulsante I miei personaggi. Cameretta verificata in Chromium locale. 👤 Collaudo iPhone aperto.


### 31/12/2026 · 1.16.1

Abitazioni · 1.16.0 riscontro positivo con richiesta di revisione degli accessi. 1.16.1 · DT-053/055 porta laterale e finiture interne. 👤 Ricontrollo accessi su iPhone. Poi struttura delle residenze, proprietari e lotti. Ripristino del codice dal commit d27dc1799b12fe753e58b209d3efa79b24c20b59 con lo stesso formato di salvataggio.

🚀 1.16.1 · 65ad993 · GitHub Pages completato. 🟢 PASS online Chrome per versione, ingresso villa e indicazione porta sulla parete destra. 👤 Collaudo iPhone aperto.


### Abitazioni · 31/12/2026

🟢 PASS utente · 31/12/2026 · 1.16.1 · Approvato il nuovo accesso della Villa moderna. Collaudo chiuso. Standard permanente per le abitazioni in AGENTS.md e AMBIENTI.md.


### 31/12/2026 · DT-012/055/053 — Azioni fisiche e minigiochi contestuali
🔵 Richiesta utente: evolvere le interazioni affinché il personaggio raggiunga fisicamente l'oggetto, si orienti alla postazione e compia azioni visibili e controllabili; ogni azione pertinente offre un minigioco contestuale. Integrare nel macrogruppo Abitazioni attualmente prioritario, dopo struttura residenze/proprietari/lotti, con pilota specchio della Villa moderna: riflesso coerente con avatar, guardarsi, pettinarsi, scegliere acconciature, lavarsi il viso presso lavandino e trucco con anteprima/conferma; rispettare distinzione fra cura domestica e servizi di boutique/parrucchiere. Riutilizzare navigazione DT-068, editor avatar, animazioni, inventario e salvataggi. Estendere progressivamente a bagno, armadio, letto, cucina e altre postazioni, poi agli altri ambienti uno alla volta nella revisione DT-055 e ai lavori P5. Proposte attuative da calibrare: doccia, lavatrice, rifare letto, modalità rapida facoltativa con animazione breve; nessuna penalità per rinuncia. Privacy nelle cure personali, niente nudità, accompagnatori attendono fuori se necessario. Minigiochi brevi, touch, feedback visivo, oggetti impugnati, effetti coerenti, interruzione tramite joystick/annulla, niente duplicazioni o premi indebiti. Test percorso e orientamento, riflesso, animazioni, conferma/annulla, persistenza, collisioni, porte 1.16.1, privacy, prestazioni e regressione. Priorità alta nel gruppo Abitazioni, complessità alta, costo esterno stimato zero. Pianificazione registrata, nessun codice o test eseguito.


### 31/12/2026 · Approvazione DT-012/055/053 — azioni fisiche e minigiochi
🔵 Utente approva la pianificazione sopra registrata, inclusa modalità rapida facoltativa con animazione breve. Priorità alta nel macrogruppo Abitazioni, dopo struttura residenze/proprietari/lotti; pilota specchio Villa moderna, poi oggetti domestici e altri ambienti uno alla volta. Sviluppo autorizzato, test intermedi e regressione prima del deploy secondo AGENTS.md. Nessun costo esterno autorizzato. Nessuna implementazione o collaudo attestati da questa registrazione.


### 31/12/2026 · 1.17.0

DT-033/040/026 · Prima fase residenze, proprietari e lotti. Registro in Mappa e scheda personale in Avatar. Sette residenze, otto residenti con il giocatore. Acquisto, trasferimenti e nuove routine restano da sviluppare. Dopo il PASS utente, specchio interattivo della Villa moderna DT-012/055/053. Costo esterno zero.
Ripristino alla revisione 1925dbdd626300c22a211df76ad513165c501098. Prima uscire dalle nuove case, salvare all’esterno ed esportare il backup. La versione precedente non conosce gli ID dei nuovi interni.

🚀 1.17.0 · e258c6d · GitHub Pages completato. 🟢 PASS online Chrome per versione, mappa e registro delle sette case. 👤 Collaudo iPhone aperto.

### 31/12/2026 · Collaudo 1.17.0

🟢 PASS utente per DreamTown 1.17.0, residenze, proprietari e lotti. Collaudo chiuso. Dispositivo non specificato nel riscontro.
Prossimo sviluppo approvato DT-012/055/053, specchio della Villa moderna. DT-074 proposta collegata al registro delle abitazioni, da approvare.


### 31/12/2026 · 1.18.0

DT-074 approvata e sviluppata. DT-012/055/053, realizzato il pilota specchio nella cameretta della Villa moderna. Prossimo passo dopo collaudo utente, cura personale in bagno, a partire dalla doccia. Restano da sviluppare le altre postazioni. Nessun servizio esterno. Per il ripristino esportare il salvataggio e ripristinare il codice della revisione 79e17cfdf29d3425555a0425ad5dfde4d4ed60e0. I campi facoltativi del profilo non richiedono migrazione.

🚀 1.18.0 · 2314819 · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Collaudo iPhone aperto.


### 31/12/2026 · 1.18.1

🟢 PASS utente 1.18.0 per specchio e resto del collaudo, salvo BUG-021. Correzione DT-074 pronta per la verifica mirata. Segue il bagno della Villa moderna. Ripristino del codice alla revisione 7689b133a42dbdeb0cd48152094d1276b027f82c.

🚀 1.18.1 · c36b19c · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Resta verifica utente BUG-021.


🟢 31/12/2026 · PASS utente 1.18.1 · Confermata la correzione delle risposte a «Dov’è?» in DT-074. BUG-021 chiuso. Prossimo passo previsto, bagno e doccia interattiva nella Villa moderna.


### 31/12/2026 · 1.19.0

DT-012/055/053 · Bagno e doccia della Villa moderna approvati e sviluppati dopo la conferma utente di BUG-021. Prossima postazione proposta dopo collaudo, armadio della cameretta. Ripristino alla revisione 075d0c32612259442d0b762dcc6c4a8742ba4551 previa esportazione del salvataggio, preferibilmente dal salotto. Nessun costo esterno.

🚀 1.19.0 · ce79520 · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Collaudo bagno su iPhone aperto.


🟢 31/12/2026 · PASS utente 1.19.0 · Collaudo del bagno e della doccia interattiva della Villa moderna chiuso. Prossima proposta in attesa di approvazione, armadio della cameretta.


### 31/12/2026 · 1.20.0

DT-012/055/053 · Approvato e sviluppato l’armadio della cameretta della Villa moderna. Prossima proposta dopo il collaudo utente, rifare il letto. Nessun costo esterno. Per il ripristino esportare il salvataggio prima di tornare a 8d4d869ca6919b536c66e59975dcee5d827f7aa3. La versione precedente non gestisce i nuovi capi e preferiti.

🚀 1.20.0 · 5d34491 · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Collaudo armadio su iPhone aperto.

### 31/12/2026 · Riscontro 1.20.0

🟢 PASS utente 1.20.0 · Armadio della cameretta della Villa moderna confermato. Collaudo armadio chiuso. Resta proposta la postazione letto. Revisione Boutique rinviata alla fase negozi (DT-055 / DT-021).


### 31/12/2026 · 1.21.0

DT-012/055/053 · Letto interattivo della cameretta della Villa moderna approvato e sviluppato. Dopo il collaudo si propone la cucina della stessa Villa. Nessun costo esterno. Per il ripristino esportare il salvataggio prima di tornare a 9e6c9621291beb823c4e32cd69599f1d81f6f6e1. La 1.20.0 non gestisce energia e stato del letto.

🚀 1.21.0 · f7e61bc · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Collaudo letto su iPhone aperto.


### 31/12/2026 · 1.21.1

🟢 PASS utente 1.21.0 per il letto interattivo della cameretta. BUG-022 · Eliminato il vecchio letto fisso in salotto. Prossima proposta dopo verifica, cucina della Villa moderna. Ripristino alla revisione 95c2b348641658692743ee2231e3079d08771b61 senza modifiche al formato di salvataggio.

🚀 1.21.1 · dca2896 · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Verifica utente BUG-022 aperta.


### 31/12/2026 · Villa moderna

🟢 PASS utente 1.21.1 · BUG-022 chiuso. Confermata la rimozione del letto fisso dal salotto della Villa moderna. Spazio accanto alla TV rimandato a DT-026. Resta proposta la cucina interattiva.


DT-026 · Preferenza confermata per lo spazio personalizzabile a destra della TV. Il giocatore potrà lasciarlo libero oppure scegliere e sostituire un mobile acquistato. Nessun arredo fisso. Intervento futuro nella fase Arredamento.


### 31/12/2026 · 1.22.0

DT-025/031/066 e DT-055 · Prima cucina domestica approvata nella Villa moderna. Frigo, ricettario, preparazione e pasti salvati. Restano ai cicli successivi mercato del raccolto, professione, pasti condivisi e raccolta dinamica. Dopo il PASS si propone di completare la cucina con tavola e riordino. Nessun costo esterno. Ripristino alla revisione b883d1e449a4fa3d16586ae67118061845255034 previa esportazione del salvataggio 1.21.1. La vecchia versione non riconosce le nuove pietanze o i nuovi alimenti nel frigo.

🚀 1.22.0 · b1fa242 · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 


### 01/01/2027 · DT-025/031/066/041/054/056 — Apprendimento progressivo delle ricette
💡 Estensione senza nuovo ID duplicato. Richiesta utente: apprendere ricette leggendo libri dedicati in libreria, praticando lavori in ristoranti/pizzerie/bar, tramite chat libera con amici (es. «Conosci qualche ricetta nuova?», «Sai come si fa la torta di mele?») e proposte spontanee dei PNG, con risposte variabili ma coerenti. Motore locale di intenti e sinonimi, riconoscimento nome ricetta, conoscenze individuali stabili per PNG, professione e relazione; non inventare conoscenze o ingredienti, offrire alternativa pertinente, consenso prima di insegnare, evitare ripetizioni e pulsanti dedicati all'avvio del dialogo. Proposte aggiuntive da approvare: corsi pratici, viaggi, libri in regalo, sperimentazione di ingredienti virtuali compatibili, tradizioni familiari; stati scoperta/appresa/sperimentata/padroneggiata, fonte di apprendimento e progressi persistenti per profilo. Preservare le cinque ricette iniziali della 1.22.0 e progressi esistenti, sbloccare nuove ricette senza duplicazioni; solo ingredienti virtuali abilitati, nessuna sperimentazione pericolosa. Collocazione proposta: dopo completamento e collaudo cucina domestica (tavola/riordino), predisporre catalogo, libri e chat nel gruppo cucina/abitazioni, collegare pratica a P5 professioni, iniziativa sociale a P8 e viaggi a P9. Libreria domestica opzionale DT-026, eventuale nuova sede commerciale da definire, nessun edificio automatico. Priorità alta proposta per base, normale per estensioni. Complessità medio-alta, costo esterno stimato zero. Test libri, chat libera con varianti/ricette sconosciute, proposte spontanee, apprendimento professionale, salvataggio per profilo, migrazione, assenza duplicati, ricette e inventario, regressione touch. Proposte e pianificazione da confermare; nessun codice o test eseguito.


### 01/01/2027 · Approvazione apprendimento ricette DT-025/031/066/041/054/056
🔵 L'utente approva tutte le modalità registrate: libri, pratica lavorativa, chat libera, iniziativa PNG, corsi, viaggi, regali, sperimentazione sicura e tradizioni familiari; quattro livelli scoperta/appresa/sperimentata/padroneggiata e provenienza persistente per profilo. Approvata pianificazione: dopo collaudo cucina domestica e tavola/riordino, base catalogo/libri/chat a priorità alta, P5 professioni e corsi, P8 socialità e regali, P9 viaggi. Conservare cinque ricette iniziali e progressi; dialoghi coerenti con conoscenze PNG, niente duplicazioni. Ubicazione libreria e soglie esperienza da definire. Nessun costo esterno autorizzato. Test e deploy secondo AGENTS.md. Registrazione approvazione, non implementazione o collaudo.


### 01/01/2027 · DT-025/066/041/054 — Cucina creativa e valutazioni
🔵 Utente approva cucina creativa: ingredienti virtuali idonei da frigo/zaino, preparazione e metodo di cottura interattivi, scoperta di ricette note tramite corrispondenza al catalogo; combinazioni non corrispondenti producono piatti originali riusciti o poco riusciti, nominabili, salvabili, condivisibili e insegnabili ai PNG. Ogni assaggio effettivo da altro personaggio genera voto 1–5 stelle, media aritmetica cumulativa e numero assaggi visibili nel ricettario; nessun voto iniziale inventato, nessun autovoto, nessun doppio conteggio dello stesso evento, nuovi assaggi effettivi contano anche se stesso PNG. Valutazione PNG coerente con gusti individuali, compatibilità, preparazione e cottura, commenti variabili costruttivi; distinguere qualità gustativa da sicurezza, bloccare condivisione di piatti non idonei. Persistenza per profilo con ID ricetta/assaggio e somma voti/conteggio, consumo porzione una volta, migrazione e backup. Proposta attuativa: varianti con ID e valutazioni separate, da confermare. Inserire nel ciclo ricettario dopo cucina domestica, assaggi PNG e insegnamento collegati a socialità P8; predisporre schema per futuri voti di altri giocatori, senza attivare multiplayer (in pausa). Priorità alta nel ricettario, complessità medio-alta, costo esterno stimato zero. Test scoperta, piatti buoni/cattivi, assaggi e media, ripetizioni legittime, deduplicazione eventi, salvataggi, porzioni, sicurezza e regressione. Nessun codice o test eseguito.


### 01/01/2027 · Approvazione varianti ricette DT-025/066
🔵 Utente approva anche le varianti delle ricette originali con ID, ingredienti/procedimento, storico e media delle valutazioni separati. Conservare la ricetta precedente e i suoi voti; nuova variante senza voti iniziali, ogni assaggio effettivo aggiorna soltanto la variante assaggiata. Integrare nel ciclo ricettario già approvato, priorità alta, persistenza per profilo, test isolamento voti e migrazione. Multiplayer in pausa, nessun costo esterno. Nessun codice o test eseguito.


### 01/01/2027 · 1.23.0

🟢 PASS utente 1.22.0. DT-012/025/031/055/066 · 1.23.0 Villa moderna, cucina e pranzo con divisorio, dispensa, frigo, ciotola, forno, fornelli e servizio al tavolo. Prossimo passo proposto per la casa, apparecchiare, sparecchiare e lavare le stoviglie. Restano pianificati il ricettario evoluto e le varianti. Nessuna modifica al multiplayer.

🚀 1.23.0 · dfa0998 · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Collaudo cucina su iPhone aperto.

🟢 PASS utente · 01/01/2027 · 1.23.0 · Collaudo della cucina e sala da pranzo della Villa moderna completato.


### 01/01/2027 · 1.24.0

Vita a tavola · Villa moderna, ciclo approvato dalla preparazione della tavola fino al riordino. Collegamenti con DT-012/025/031/042/049/055/066. A seguire resta pianificato l’ampliamento del ricettario con apprendimento e varianti. Multiplayer in pausa.

🚀 1.24.0 · 67fd198 · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Collaudo utente aperto.


### 01/01/2027 · 1.24.1

1.24.0 · FAIL utente relativo a BUG-024. Patch 1.24.1 per ingresso in Villa, invito al pasto e uscita dei visitatori. Attendere il collaudo utente prima di chiudere Vita a tavola. Resta in programma il ricettario evoluto.

🚀 1.24.1 · 0ec10c8 · GitHub Pages completato. 🟢 PASS avvio online Chrome e indicatore versione. 👤 BUG-024 in attesa di collaudo utente.


### 01/01/2027 · 1.24.2

DT-042/049/055 · Ingresso automatico in cucina approvato. 👤 Da collaudare con Sofia e con un visitatore. Segue il ricettario evoluto.

🚀 1.24.2 · 29bd638 · GitHub Pages completato. 🟢 PASS avvio online Chrome e indicatore versione. 👤 Collaudo utente aperto.

🟢 PASS utente · 01/01/2027 · 1.24.2 · Completato il collaudo di Vita a tavola. Prossimo obiettivo previsto per la cucina, il ricettario evoluto.


### 01/01/2027 · 1.25.0

DT-025/031/066/041/054/056 · Prima fase ricettario evoluto. Catalogo, libri, chat, pratica nel minigioco della pizzeria, cucina creativa con varianti e assaggi a tavola. Dopo il collaudo restano P5 professioni e corsi, P8 scambi, regali, insegnamento ai PNG e tradizioni, P9 viaggi. Multiplayer in pausa.

🚀 1.25.0 · 847cbac · GitHub Pages completato. 🟢 PASS avvio online Chrome e indicatore versione. 👤 Collaudo utente aperto.

🟢 PASS utente · 02/01/2027 · 1.25.0 · Prima fase del ricettario evoluto completata. Prossima fase del ricettario prevista in P5 con professioni e corsi.


### 02/01/2027 · DT-075 · Sedi per corsi e lavori di cucina

P5 · Approvato il ciclo professioni e corsi con locali dedicati. Proposta di sequenza da confermare per DT-075 · Accademia di cucina, pizzeria esistente, ristorante, caffetteria con pasticceria, gelateria esistente. Un ambiente alla volta con verifica intermedia.


### 02/01/2027 · 1.26.0

DT-076 precede DT-075 per decisione di Luigi. Prima fase comune 1.26.0 con 42 stanze laterali e 3 prossime aperture. Dopo il PASS, procedere per singola sede con collaudo intermedio. Sequenza approvata con versioni indicative per la pianificazione.

1. Accademia di cucina E3 · 1.27.0
2. Pizzeria esistente · 1.28.0
3. Ristorante E4 · 1.29.0
4. Caffetteria e pasticceria F4 · 1.30.0
5. Gelateria esistente · 1.31.0

🚀 1.26.0 · b6e917c · GitHub Pages completato. 🟢 PASS avvio online Chrome e indicatore versione. 👤 Collaudo utente aperto.

🟢 PASS utente · 02/01/2027 · 1.26.0 · DT-076 · Approvata la prima fase di uniformazione degli edifici. Dispositivo non specificato.
Prossima sede DT-075 · Accademia di cucina E3, versione prevista 1.27.0, con collaudo dedicato.


### 02/01/2027 · 1.27.0

DT-075 · Prima sede, Accademia di cucina E3. Iscrizione gratuita, teoria, pratica e degustazione. Dopo il PASS utente è prevista la Pizzeria nella versione 1.28.0. Ristorante E4 e Caffetteria F4 restano chiusi.


### 02/01/2027 · DT-076/075/053 — Edifici modulari, multipiano e accessi misti
🔵 Utente approva struttura interna modulare, stanze/corridoi/porte, livelli collegati da scale/ascensori, terrazze/seminterrati dove pertinenti, arredi interattivi, accessi pubblici/privati/riservati e routine PNG. Ogni stanza è modulo autonomo con ID stabile, geometria, arredi, collisioni, postazioni, porte e piano; piantina completa composta da moduli con collegamenti bidirezionali e percorsi reali DT-068. Moduli misti: sala clienti e bancone visibili nello stesso ambiente, ma retrobancone riservato, raggiungibile esclusivamente da porta laterale attraverso stanza filtro autorizzata; niente attraversamento del bancone o teletrasporto. Controllo accessi per ruolo, turno, autorizzazione e invito ove pertinente; stessa regola per giocatore, PNG, follower, navigazione automatica e ripresa salvataggio; uscita sempre possibile. Prototipo concettuale caffetteria/pasticceria F4: sala clienti, banco, filtro, laboratorio, dispensa, spogliatoio e servizi; eventuale piano superiore corsi/ufficio/magazzino con corridoio e accessi distinti. Nome Dolce Sogno e pianta illustrativa non definitivi; numero livelli e locali da calibrare per sede. Applicare standard DT-076 prima e durante DT-075, mantenendo sequenza Accademia E3, Pizzeria, Ristorante E4, Caffetteria F4, Gelateria, una sede alla volta. Priorità alta, complessità alta, costo esterno stimato zero. Test porte, percorsi autorizzati/negati, cambio piano, ritorno, salvataggio, follower, collisioni, touch e regressione. Nessun codice o test eseguito.

🚀 1.27.0 · c411be2 · GitHub Pages completato con 33d916a. 🟢 PASS avvio online Chrome e indicatore versione. 👤 Collaudo utente aperto. E3 attuale su un piano, evoluzione modulare DT-076 da integrare.


### 02/01/2027 · Conferma definitiva DT-076/075/053
🔵 Approvazione esplicita dell'utente dello standard edifici modulari, multipiano e ad accessi misti sopra descritto, incluso il modello concettuale pasticceria con retrobancone raggiungibile attraverso stanza filtro. Priorità alta, applicazione progressiva nella sequenza DT-075 già approvata, una sede alla volta con collaudi intermedi. Dimensioni, nome e numero di piani adattabili alla sede. Nessun costo esterno; multiplayer in pausa. Sviluppo autorizzato, nessuna implementazione o collaudo attestati da questa conferma.


### 02/01/2027 · 1.27.1

🟢 PASS utente · 1.27.0 · Accademia E3 approvata. Richiesti pagamento e controllo accessi nella revisione successiva.

DT-076 / DT-075 · E3 prima sede con piano terra e primo piano, scale, reception mista, accesso legato all’iscrizione. Filtro e retrobancone riservati allo staff simulato. Dopo il PASS della 1.27.1 proseguire con la Pizzeria, prevedendo accessi di lavoro e interazioni specifiche. Estensione progressiva, una sede alla volta.

🚀 1.27.1 · b14512e · GitHub Pages completato. 🟢 PASS avvio online Chrome e indicatore versione. 👤 Collaudo utente aperto.


### 02/01/2027 · 1.27.2

DT-041 / DT-075 · Correzione della reception E3 prima del passaggio alla Pizzeria. Verificare su iPhone iscrizione e accessi della 1.27.1 insieme al dialogo della 1.27.2.
