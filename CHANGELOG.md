# Storico dello sviluppo

| Data | Evento | Esito |
| --- | --- | --- |
| 26/12/2026 | Prima pubblicazione | Città con 16 edifici, avatar, joystick, animali e chat simulata. |
| 26/12/2026 | Grafica e trasferimento | Ripristinati animazioni e veicoli disegnati. Copiati i sorgenti su GitHub. |
| 27/12/2026 | GitHub Pages | Pubblicazione da main, cartella radice. Vecchio sito ChatGPT reso privato. |
| 27/12/2026 | Mappa continua | Griglia 4×4 espandibile. Prova locale 6×5. Commit e432118. |
| 27/12/2026 | Multiplayer | Scelta B. Sviluppo sospeso su richiesta di il responsabile. Nessun servizio multiplayer attivato. |
| 27/12/2026 | Accesso privato | Approvati invito e controllo dei genitori. Implementazione in pausa. |
| 27/12/2026 | Proposta di gioco | Approvate le interazioni animate. Pianificati 16 edifici, esterni e ampliamenti. Nessuna modifica al gioco. |
| 27/12/2026 | A1 · Deploy eae26e0 | Scuola pubblicata su GitHub Pages. Test Chromium superato. Zaino di sessione. Prestito tra giocatori rinviato ad A6. |
| 27/12/2026 | DT-012 · 8743019 | Scuola approvata dall’utente. Pubblicate le attività animate negli altri 15 edifici. Verifica online superata. |
| 27/12/2026 | Documentazione | GitHub diventa il riferimento per la roadmap. Foglio originale conservato come backup. |
| 27/12/2026 | Riscontro DT-012 | PASS generale sulle animazioni. Registrata DT-013 per distinguere i suoni delle azioni. Gioco invariato. |
| 27/12/2026 | 1.0.0 · A2–A5 | Interazioni avanzate in 15 edifici, zaino di sessione, passeggeri virtuali, altalena, palla, nuoto e surf. Corretti alberi e layout stretto. PASS automatico locale. Collaudo utente aperto. Ripristino tramite 0c1a228 per index.html e graphics.js. |
| 27/12/2026 | Deploy 1.0.0 · 7179b71 | GitHub Pages verificato. PASS Chromium online. Prossimo passo, collaudo utente A2–A5. |
| 27/12/2026 | 1.1.0 · DT-014 | Griglia 6×6, 16 lotti a bosco, strada e raccordi F2–A2, C6–C1 e F6–A1. Mappa interattiva e auto vincolate all’asfalto. Ripristino del gioco da index.html di 09f5ae1. |
| 27/12/2026 | Deploy 1.1.0 · 0a0b531 | Verifica online superata. In attesa del collaudo utente. |
| 27/12/2026 | Riscontro 1.1.0 | Registrati BUG-002 e upgrade DT-015–020. Solo documentazione. |
| 28/12/2026 | 1.1.1 candidata · P0 · b584bf4 | DT-015/BUG-002: composizione dei raccordi per strati e atlante. [PR #1](https://github.com/zuzzurellone76/DreamTown-RP/pull/1); Node e [regressione Chromium](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52274457811) PASS. Non pubblicata; main 1.1.0. In attesa di autorizzazione deploy e collaudo iPhone. |
| 28/12/2026 | Deploy 1.1.1 · f78192c | Autorizzazione permanente al deploy automatico registrata in AGENTS.md. [GitHub Pages PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52279939673); verifica avvio, mappa e raccordo F6 online. Collaudo utente iPhone ancora aperto. |
| 28/12/2026 | P0 · 1.1.1 | PASS utente generale. Avvio P1. |
| 28/12/2026 | P1 · 1.1.2 | DT-041 dialoghi locali e test touch superati. |
| 28/12/2026 | 1.1.2 · f664f28 | Pubblicata e verificata online. |
| 28/12/2026 | 1.1.3 | BUG-004 presentazioni e inviti, auto ridotte e guida libera. CI PASS. |
| 28/12/2026 | a123336 | Pubblicata e verificata 1.1.3. |
| 28/12/2026 | DT-043 | Registrata patch grafica del bosco per il prossimo aggiornamento P1. Gioco invariato. |


### 1.1.4 · P1 · 28/12/2026 · BUG-003, DT-042 e DT-043

In Auto si può invitare un amico entro 115 unità. Alla discesa resta vicino al giocatore. In Chat, Seguimi e Aspetta qui controllano un accompagnatore. Il seguito si interrompe alla porta, al viaggio rapido o se si perde il contatto. Posizioni in memoria fino al ricaricamento. Nel bosco e in città il tronco resta dietro al giocatore e la chioma davanti, con trasparenza locale. Nessuna modifica alle collisioni degli alberi. Ripristino del codice dalla revisione 43953ed.


### 1.1.5 · 28/12/2026 · P1 · DT-042 e DT-043

Auto mostra solo gli amici entro 115 unità e Solo io. Dopo 30 secondi di gioco attivo senza seguire né viaggiare, ogni amico torna a piedi al punto iniziale aggirando gli edifici. I menu sospendono il conto. Chiome separate anche davanti alle facciate e allineate ai tronchi fra copie della mappa. Ripristino dal commit c9ec19d.

🚀 1.1.5 · [Deploy 015d640](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52302999372) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52303163500). 👤 In attesa del collaudo utente.


### 1.1.6 · P1 · 28/12/2026 · DT-046 e DT-042

In auto tenere premuto Accelera o Maiusc per aumentare la velocità da 285 a 428 unità/s. A piedi torna Salta. Alla discesa il passeggero cammina verso il marciapiede più vicino (banchina fuori città). Solo dopo l’arrivo attende 40 ± 15 secondi di gioco attivo, estratti a ogni sosta fra 25 e 55 inclusi, poi rientra. Anche la fine del seguito usa il nuovo intervallo. I menu sospendono il tempo. Ripristino dal commit c0514d6.

🚀 1.1.6 · [Deploy b564d3f](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52308456926) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52308631285). 👤 In attesa del collaudo utente.


### 1.1.7 · P1 · 28/12/2026 · DT-047 e DT-042

Aspetta qui porta gli amici dalla carreggiata al marciapiede prima della sosta di 25–55 secondi. Gesti casuali durante la sosta e nel tempo libero. Al Parco dei sogni Mia palleggia e un bambino alterna corsa e ballo. In Auto, Fai salire mostra gli amici entro 115 unità se il posto è libero. Fai scendere libera il posto senza far uscire il conducente. Scendi resta disponibile. Ripristino dal commit de7cc57.

🚀 1.1.7 · [Deploy 0112921](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52313727633) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52313907910). 👤 In attesa del collaudo utente.


### 1.1.8 · P1 · 28/12/2026 · DT-042, DT-047 e DT-048

Mia inizia al Parco dei sogni, poi rientra in zona ospedale. Posizione unica per parco, auto e seguito. Nel parco la distanza di invito di Mia arriva a 230 unità per raggiungere la strada, altrove 115. Nora compila rapporti in Polizia ed Elio sistema la merce al supermercato. Dopo il turno escono e rientrano autonomamente. I quattro amici e i due lavoratori alternano uscite a piedi al parco, alla spiaggia e sul prato in ordine casuale. Turni brevi di gioco, senza orologio reale o salvataggio. I lavoratori sono personaggi di ambiente, i quattro amici restano i passeggeri selezionabili. Ripristino dal commit cc735e5.

🚀 1.1.8 · [Deploy e0433a3](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52323381933) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52323565892). 👤 In attesa del collaudo utente.


### 1.1.9 · P1 · 28/12/2026 · BUG-009

B5 · Baia delle stelle. Ogni personaggio nuota in base alla propria posizione, con bracciate alternate e increspature. Corpo immerso nascosto anche per il giocatore. La tavola resta riservata al giocatore. Ripresa della camminata a riva. Ripristino dal commit 092f833.

🚀 1.1.9 · [Deploy a32c4ca](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52328743527) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52328958907).

🟢 PASS utente · 28/12/2026 · Nuoto e ritorno a riva alla Baia delle stelle. BUG-009 chiuso nella 1.1.9.


### 1.2.0 · P1 · 28/12/2026 · DT-030/037 e DT-045

Orologio e data locali 1:1, alba e tramonto stagionali indicativi per l’Italia senza geolocalizzazione. Illuminazione graduale, lampioni, finestre e fari. Luci consente Automatica, Giorno e Notte. Dormi modifica la luce nella stanza. Traffico di prova con 3 o 4 veicoli su due circuiti urbani, rallentamento e precedenza agli incroci comuni, controlli di distanza da auto e pedoni. Inversione di emergenza per ostacoli persistenti. Percorsi e velocità semplificati, senza simulazione completa di viabilità o orari di lavoro. Ripristino dal commit c4d1515.

🚀 1.2.0 · [Deploy e8e4591](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52331367414) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52331533545). 👤 In attesa del collaudo utente.


### 1.2.1 · P1 · 28/12/2026 · DT-045 · BUG-010

Le auto automatiche mantengono il senso del circuito. Dopo un blocco prolungato arretrano gradualmente fino a 34 unità, con luci bianche e controllo dello spazio posteriore. In coda e in attesa di precedenza restano ferme. Ripartono in avanti quando il passaggio è libero. Rotazione progressiva in curva. Nessun cambio ai comandi del giocatore. Un ostacolo permanente può mantenere ferma la fila. Ripristino dal commit 04507c2.

🚀 1.2.1 · [Deploy 5910482](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52333079165) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52333301722). 👤 In attesa del collaudo utente.


### 1.2.2 · P1 · 28/12/2026 · DT-045 · BUG-011

Traffico automatico. Se un ostacolo persiste, la coda arretra a partire dall’ultima auto quando possibile. Dopo la retromarcia la prima valuta un sorpasso con rientro di circa 2,35 s o un’inversione ad arco di circa 1,85 s verso la corsia opposta. Controllo del percorso prima della manovra e della distanza durante il moto. Se manca spazio resta in attesa. Comandi del giocatore invariati. Ripristino dal commit 63ca6b6.

🚀 1.2.2 · [Deploy 1bb75e3](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52335406325) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52335617580). 👤 In attesa del collaudo utente.


### 1.2.3 · P1 · 28/12/2026 · DT-045 · BUG-012

Ogni veicolo automatico rivaluta il blocco ogni 10 secondi di immobilità nel gioco attivo. Può ripetere la retromarcia, liberare la precedenza o ripercorrere gradualmente una manovra interrotta. Se non c’è spazio attende. Il traffico anticipa il passo dei pedoni consentendo ai mezzi di allontanarsi. Ripristino dal commit cf920a7.

🚀 1.2.3 · [Deploy c36cbbb](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52347234005) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52347454368). 👤 In attesa del collaudo utente.

### 1.2.4 · P1 · 28/12/2026 · DT-049/050/053 (prima tranche)

Chat limitata alla prossimità e allo stesso ambiente, passeggero in auto; interazione con Lino al parco (gioco pubblico a palla, rifiuto di accompagnamento) e dialoghi contestuali con i due lavoratori in sede e all'esterno. Nessun nuovo servizio, nessun costo. Collaudo automatico riuscito, collaudo iPhone aperto. Ripristino: 66694cf (versione 1.2.3).

🚀 1.2.4 pubblicata · [PR #2](https://github.com/zuzzurellone76/DreamTown-RP/pull/2) · merge 5d48d8c · [GitHub Pages PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52361273071). Chrome desktop online: titolo/versione, avvio, filtro iniziale (solo Sofia) e risposta al saluto verificati. Collaudo iPhone reale in attesa; nessuna regressione online completa dichiarata.


### 29/12/2026 · 1.2.4 · riscontro utente
🟢 PASS generale. Registrate integrazioni DT-041/053 e nuova DT-065 per comandi acquatici e attività della Baia delle stelle B5. Solo documentazione, nessuna modifica al gioco.


### 29/12/2026 · Approvazione pacchetto spiaggia e nuove proposte bosco
🔵 Approvazione DT-041/053/065 registrata; nuova DT-066 (raccolta ed esplorazione nel bosco) proposta, integrata con DT-027. Solo documentazione, nessuna modifica al gioco.


### 29/12/2026 · DT-066 · Approvazione raccolta dinamica bosco
Approvate le attività naturalistiche e richiesta aggiuntiva di risorse a comparsa casuale e scomparsa dopo raccolta. Solo aggiornamento documentazione, nessuna modifica al gioco.


### 29/12/2026 · DT-025/031/066 · Proposta ricettario e vendita raccolto
Conferma DT-066 e registrazione della nuova estensione di commercio, ingredienti e cucina. Solo documentazione, nessuna modifica al gioco.


### 29/12/2026 · DT-067 · Proposta sicurezza alimentare
Registrata estensione educativa su funghi immaginari, cucina ed emergenze simulate con assistenza ospedaliera non traumatica. Solo documentazione, nessuna modifica al gioco.


### 29/12/2026 · DT-067 approvata e DT-050 estesa
Registrata approvazione della sicurezza alimentare e proposta di apprendimento contestuale in tutti gli ambienti. Solo documentazione, nessuna modifica al gioco.


### 29/12/2026 · DT-050 · Approvazione educativa trasversale
Approvazione registrata, ricognizione delle decisioni residue nella roadmap. Solo documentazione, nessuna modifica al gioco.


### 29/12/2026 · DT-025/031/066 · Pacchetto cucina approvato
Approvazione registrata. Ricettario, ingredienti, preparazione dei pasti e commercio autorizzati secondo roadmap; altre decisioni di dettaglio rinviate ai cicli pertinenti. Solo documentazione, nessuna modifica al gioco.

### 1.2.5 · Candidata P1 · 29/12/2026
DT-065/055/041/053: spiaggia interattiva e comandi acquatici; castello progressivo, palla sociale e raccolta, dialoghi professionali più ampi. Nessun servizio esterno. Collaudo e pubblicazione da verificare. Ripristino 3334fb4.

🟢 1.2.5: [collaudo automatico riuscito](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52440119363); BUG-013 corretto, pedoni aggirano un attraversamento occupato con deviazione graduale e controlli di collisione. Pronta alla pubblicazione, collaudo utente da effettuare. Ripristino 3334fb40594a5672c23c7e863f824b76746d4d47.

🚀 Pubblicata e verificata online 1.2.5 · commit 47880476 · [deploy PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52440421510). Chrome: avvio, mappa, B5, passaggio da Salta a Nuota/Schizza e feedback verificati. Collaudo utente ancora aperto.


### 29/12/2026 · 1.2.5 · PASS utente e integrazione accompagnatori
🟢 PASS utente registrato. Estensione DT-049/042/047 proposta per reazioni contestuali durante seguito e sosta. Solo aggiornamento documentale, nessuna modifica al gioco.


### 29/12/2026 · DT-049/042/047 approvata
Approvata e prioritaria l'estensione delle reazioni contestuali e del seguito attivo. Solo documentazione, nessuna modifica al gioco.

### 1.2.6 · Candidata P1 · 29/12/2026
DT-049/042/047: accompagnatori reattivi durante seguito e sosta, surf con tavola propria, risposta variabile agli spruzzi, ritorno a riva, attesa sicura e gesti contestuali, commenti passeggero. Stato di sessione; nessuna spesa. Collaudo e deploy da verificare.

🟢 1.2.6: [collaudo automatico PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52494443672), pronta alla pubblicazione. Ripristino fc6d2be5cae7c57664aca0a6889f792a2ed336be. Collaudo utente ancora aperto.

**Pubblicazione 1.2.6 (29/12/2026):** deploy GitHub Pages completato e versione online verificata (avvio e comando Seguimi con Sofia). In attesa del collaudo utente su iPhone.

### 29/12/2026 · 1.2.6 · Collaudo utente
🟡 PASS per tutte le altre funzionalità; registrati BUG-014 (doppie braccia nel surf), BUG-015 (profondità dei personaggi) e integrazione DT-042/049 (seguito negli interni esistenti). Correzione prioritaria 1.2.7; solo documentazione in questo commit.

### 1.2.7 · P1 · 29/12/2026
BUG-014: rimosso doppio disegno delle braccia nel surf. BUG-015: ordinamento dei personaggi in profondità per coordinate dei piedi e scostamento a terra se troppo ravvicinati. DT-042/049: un accompagnatore segue anche attraverso porte e interni delle 16 location presenti, segue un percorso libero dagli ostacoli, mantiene chat e attesa e può tornare da solo fuori. Nessun cambiamento a viaggio rapido, inventario/monete e multiplayer. [Collaudo automatico e regressione PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52504322944); ripristino 766239ad5ef27805e076ca99a3aabb19a8a0f3c0. Pronta al deploy, collaudo utente aperto.

🚀 1.2.7 pubblicata e verificata online: [deploy PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52504712749), Chrome avvio, invito a Sofia, ingresso nella villa con chat attiva e «Aspetta qui». Collaudo iPhone aperto.

### 29/12/2026 · DT-049/042/047 · Proposta accompagnatori partecipativi negli interni
Registrata la richiesta e la pianificazione proposta di ruoli/animazioni variabili negli eventi interni, con matrice delle 16 location e dipendenze P1–P9. Solo documentazione, nessuna modifica al gioco. Estensione da approvare.

### 29/12/2026 · Priorità DT-014 e approvazione DT-049/042/047
Registrata l'approvazione delle attività contestuali degli accompagnatori negli interni. L'utente anticipa l'espansione 10×10 della mappa da P3 al prossimo intervento P1, priorità primaria; le attività già approvate sono conservate. Solo documentazione, nessuna modifica al gioco.

### 29/12/2026 · DT-014 · 1.3.0 candidata
Griglia 10×10 (100 lotti, 64 aggiunti senza edifici), coordinate dei 36 lotti e dei 16 edifici mantenute. Raccordi F2–A2, C6–C1 e F6–A1 conservati e prolungati fino a J2, C10 e J10; nuovo anello boschivo tra il raccordo est, il diagonale e quello sud. Atlante ridimensionato e coordinate dei lotti visibili; rendering degli alberi indicizzato per lotto. Modalità singola, scorciatoie della mappa esistenti, traffico urbano e interazioni mantenuti. DT-068 (navigazione fisica automatica) separata. Nessun servizio o costo esterno. Il nuovo tracciato è una scelta tecnica reversibile. PASS Node e Chromium; deploy da verificare. Ripristino da 822a4ad.

🟢 [Collaudo automatico GitHub Actions](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52516232145) completato con successo sulla candidata `504d93c9fd0e63284b25608d56a261a542679f26`: codice e test immutati nel successivo aggiornamento documentale. Collaudo utente non ancora eseguito; deploy da verificare.

### 29/12/2026 · DT-014 · pubblicazione 1.3.0 e patch grafica 1.3.1
🚀 1.3.0 pubblicata (merge `72a7f4b9176ce0c876acc39fdefc280cf127d4fb`, [deploy Pages PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52516562264)). Verifica online in Chrome: avvio, titolo, atlante 100 lotti e accesso J10 con raccordo A1 funzionanti. Nel controllo visivo rilevate quattro etichette duplicate sovrapposte ai codici dei lotti. La candidata 1.3.1 elimina queste scritte ridondanti, mantenendo la legenda dei tre raccordi. Nessun cambiamento a mappa, traffico, collisioni o gioco. Regressione automatica della patch superata; collaudo utente iPhone e prestazioni su dispositivo reale non eseguiti.

🟢 [1.3.1: PASS completo Node e Chromium](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52516957663) sul commit `347029025db4dcfcebe625484c1843d5910f262f`: raster, geometria, 100 lotti, 16 edifici, atlante, raccordi da tastiera, touch, spiaggia, interni, accompagnatori, chat e regressione. Deploy da verificare. Ripristino: 1.3.0 `72a7f4b9176ce0c876acc39fdefc280cf127d4fb`; 1.2.7 `822a4ad64e6e18f2d3efd944167bd8982e30e843`.

### 29/12/2026 · DT-014 · pubblicazione definitiva 1.3.1
🚀 Pubblicata su main, merge `9c74186a3cf671d0e8f38d890af574df85b2c3e3`, [deploy GitHub Pages PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52517258767). Verifica Chrome desktop online: titolo e avvio 1.3.1, apertura menu Mappa, 100 lotti, 16 pulsanti edificio, nuovi accessi e legenda J2↔A2, C10↔C1, J10↔A1; controllo visivo della correzione delle sovrapposizioni delle etichette superato. [Gioco](https://zuzzurellone76.github.io/DreamTown-RP/?v=1.3.1). 👤 Collaudo utente mirato ancora aperto: guida sui tre raccordi nei due sensi, esplorazione nuovo bosco, fluidità su iPhone reale (FPS non misurati), attività e accompagnatori. Prossimo sviluppo DT-068 secondo roadmap P1. Nessuna spesa, multiplayer invariato.

### 29/12/2026 · DT-014 PASS utente e ampliamenti DT-068/069/040/033

🟢 PASS utente DT-014 riferito alla 1.3.1, screenshot del 29/12/2026 con atlante 10×10 e 100 lotti visibili in ambiente iPhone. Collaudo generale accettato; singole manovre e FPS non misurati.

Aggiornata pianificazione: DT-068 click/tap atlante nella prossima release; curve extraurbane DT-014/015; DT-069 fattorie; DT-040 residenze; DT-033 lotti acquistabili/costruzione/trasloco. Solo documentazione, gioco invariato 1.3.1.


### 29/12/2026 · DT-068 P1 · 1.3.2

In esterno, tocca lo scenario o un punto dell’atlante per partire. La linea tratteggiata indica il tragitto e il cerchio rosa la meta. Un altro tocco cambia destinazione. Joystick, frecce o apertura di un menu interrompono il viaggio. A piedi si raggiunge la porta se si seleziona un edificio. In auto il punto viene proiettato sulla strada. Il traffico può interrompere il tragitto dopo 12 secondi di blocco.

Ricerca A* su griglia periodica a 8 direzioni con semplificazione dei segmenti. La lunghezza è approssimata. Restano le collisioni del gioco, gli alberi scenici, il seguito esistente e i pulsanti di viaggio rapido precedenti. Per partire occorre essere fuori e sulla terraferma. Transizioni interne, conversione delle scorciatoie, gestione completa dei mezzi e dei compagni nelle fasi successive. Prossimo intervento cartografico previsto sulle curve extraurbane e sul popolamento esterno. Ripristino della 1.3.1 da ff1c624c067f3dca1e1e167940ecba00a3dfcc2f.

🚀 29/12/2026 · DT-068 P1 · 1.3.2 pubblicata su main e58bb9f. Chrome online PASS avvio, versione e apertura atlante 10×10 con invito al tocco. Percorsi testati localmente. Collaudo iPhone e utente aperto. Priorità successiva PET.


### 29/12/2026 · DT-068 · BUG-016 · 1.3.3
Riscontro utente 1.3.2 su iPhone positivo sulla navigazione, FAIL sui pulsanti delle destinazioni. I 16 edifici, le 7 mete del bosco, Parco e Spiaggia ora avviano un percorso come il tocco sull’atlante. Stessa gestione per libro, chiave e tavola nello zaino e per «Vai in spiaggia» nella Casa sul mare. Da un interno si raggiunge la porta prima di uscire e proseguire. In auto restano veicolo e passeggero, con arrivo sulla strada. La discesa e l’ingresso restano manuali. Dall’acqua tornare prima a riva. Restano i limiti del traffico e del seguito della 1.3.2. Ripristino dal commit 73ff0bd. Priorità successiva PET.
🚀 29/12/2026 · 1.3.3 pubblicata c0ed083. Chrome online sulla pagina principale conferma 1.3.3 e apertura Mappa con Scuola. Verifica online del tragitto parziale per timeout del browser. PASS locale Chromium, collaudo utente aperto.


### 29/12/2026 · DT-068 · 1.3.3 · BUG-016
🟢 PASS generale utente su iPhone («Tutto pass»). BUG-016 chiuso. Le due schermate mostrano una nuova esigenza di educazione stradale nella navigazione automatica. Il PASS riguarda la versione attuale e non certifica le nuove regole di percorso.
Aggiornata la pianificazione della mobilità automatica. Codice della 1.3.3 invariato.


### 29/12/2026 · DT-068 / DT-045 / DT-050 · 1.3.4
Estensione approvata dall’utente e implementata nel navigatore automatico del giocatore. In auto il percorso usa corsie direzionate a destra, svolte raccordate, rallentamento e ripresa progressiva. A piedi, avatar e accompagnatore usano marciapiedi, banchine e attraversamenti disegnati sulla stessa rete di percorsi. Sosta al bordo, controllo del traffico, messaggio educativo e precedenza durante il passaggio. Una meta pedonale sull’asfalto viene adattata a un punto vicino fuori dalla carreggiata. Nei prati e nel bosco restano possibili tratti liberi. Guida manuale e routine autonome degli altri personaggi invariate.
PASS locale automatico su f50c428. Da verificare fluidità, code e resa delle svolte su iPhone. Ripristino 1.3.3 da d85365bfd090b3013a86d7b8f285bf67e7619113. Prossimo ciclo prioritario PET.


🚀 29/12/2026 · DT-068 · 1.3.4 pubblicata su main 50cef48. 🟢 PASS avvio online su Chrome, versione 1.3.4 confermata nel titolo e nel gioco dopo ricarica. Collaudo utente iPhone aperto. Prossimo gruppo PET.

### 29/12/2026 · DT-068 · 1.3.5

Guida automatica in coda. Il giocatore identifica il veicolo più vicino nella stessa corsia e adegua la velocità al distacco, anche in arresto e ripartenza. Scelta la variante di accodamento senza sorpasso automatico del giocatore.

🚀 29/12/2026 · 1.3.5 su main 7d8e003. 🟢 PASS avvio Chrome su GitHub Pages, versione confermata nel titolo e nel gioco. 👤 Conferma iPhone aperta.

### 29/12/2026 · DT-068 · 1.3.6

Auto → scelta del veicolo e del passeggero. Cammino visibile fino al bordo strada, portiera animata, salita solo all’arrivo di entrambi. Joystick per interrompere. Veicolo temporaneo, senza modifiche alla proprietà.

🚀 29/12/2026 · 1.3.6 su main 3a50958. 🟢 PASS avvio Chrome su GitHub Pages, versione confermata nel titolo e nel gioco. 👤 Conferma iPhone aperta.

### 29/12/2026 · PET 1 · 1.4.0

DT-020/024/036 · Tre animali nella casa iniziale e uno in passeggiata, scelta utente. Adozione e cambio solo da Cuccioli. Sei esemplari già presenti, uno per specie con ID stabile, nome di fantasia e coccola interrompibile. Menu Animali con elenco, stato, lascia a casa e percorso verso Cuccioli. Salvataggio locale v1 limitato agli animali in questo browser. Nessun prezzo introdotto.

🚀 29/12/2026 · 1.4.0 su main 6a38789. 🟢 PASS Chrome su GitHub Pages, avvio e menu Animali 0/3 con Vai a Cuccioli. 👤 Conferma iPhone aperta.

### 29/12/2026 · PET · 1.5.0

DT-020/036 · Tre varianti grafiche per specie (18 esemplari), adozioni distinte, tre posti e un compagno attivo. Disegni Canvas, guinzaglio, esplorazione libera vicino al giocatore, richiamo, braccio, pappagallo sulla spalla con giro spontaneo o a comando. Gioca e tocca un punto libero vicino per il riporto. Rientro alla Villa moderna con tragitto pedonale e andature diverse oppure volo diretto. Salvataggi v1 letti come variante iniziale, v2 alla modifica. Movimento e rientro simulati in sessione, al riavvio gli animali congedati sono a casa.

🚀 29/12/2026 · 1.5.0 su main b309cb1. 🟢 PASS Chrome su GitHub Pages, avvio e menu Animali. 👤 Conferma iPhone aperta.

### 30/12/2026 · PET · 1.6.0

DT-020/024/036 · In Villa moderna gli animali esplorano la stanza e si fermano evitando i mobili. Tocca il cucciolo o scegli Porta con te sulla sua scheda in Animali. Un solo compagno attivo. Reparto Giochi per animali in Cuccioli e Supermercato, accessibile dal menu Animali o usando gli oggetti dei due negozi. Pallina e frisbee, 5 monete virtuali ciascuno, acquisto unico condiviso tra i cuccioli. Disponibili da Zaino e Animali → Gioca. Salvataggio locale v3 conserva i giochi e legge v1/v2. Saldo e altri oggetti restano di sessione.

🚀 30/12/2026 · 1.6.0 su main b805893. 🟢 PASS Chrome su GitHub Pages, avvio e menu Animali con istruzioni Villa moderna. 👤 Conferma iPhone aperta.

### 30/12/2026 · 1.7.0

DT-031/067 · Spesa consapevole. Supermercato, Cuccioli (giochi), pizzeria e gelateria usano il carrello della visita. Ogni articolo costa 5 monete virtuali. Toccare 🛒 per togliere prodotti o raggiungere la cassa a piedi. Compro e Lascio aggiornano il totale e le monete mancanti. Solo a pagamento concluso si ricevono gli articoli scelti e si liberano gli altri. Uscendo dalla porta o con la mappa, il commesso invita con gentilezza a pagare, lasciare tutto o continuare la spesa. Nessuna penalità. I giochi per animali restano acquisti unici salvati in locale v3. Saldo, carrello e alimenti restano di sessione.

🚀 30/12/2026 · 1.7.0 su main b246637. 🟢 PASS Chrome su GitHub Pages, avvio. 👤 Conferma iPhone aperta.

### 30/12/2026 · 1.8.0

DT-020/024/036 · PET 2. In Animali apri Bisogni e cure o il messaggio del singolo cucciolo. In Villa moderna puoi anche toccare un residente. Sei indicatori personali e kit gratuito a casa o in passeggiata a piedi. Alimento per specie, acqua, pulizia, riposino, coccole e cura del malessere con animazioni interrompibili nel pannello. Il riporto aumenta la felicità. Ogni 30 secondi di simulazione attiva i bisogni diminuiscono, più lentamente a casa. La salute cala solo con bisogni molto bassi e recupera con le attenzioni. Nessuna morte o penalità permanente. Nessun recupero del tempo trascorso fuori gioco. Salvataggio locale v3 esteso con campo opzionale care, compatibile con v1–3. Nessun acquisto richiesto.

🚀 30/12/2026 · 1.8.0 su main 3cbb814. 🟢 PASS Chrome su GitHub Pages, avvio. 👤 Conferma iPhone aperta.

### 30/12/2026 · 1.9.0

DT-071 approvata il 30/12/2026, integrazione PET 3 e DT-049. Se ha molta fame, sete, sonno o malessere, il cucciolo chiede cure prima di giocare e può fermarsi al sicuro. La bassa felicità da sola consente ancora il gioco. Guinzaglio di 68 unità con arresto dell’avatar, posizione laterale e profondità corretta. Da libero esplora fino a circa 190 unità e riprende a vagare dopo 3,5 secondi di attesa tra lanci. Pallina e frisbee senza limite numerico di lancio su percorsi liberi. Riporto verso la posizione aggiornata, anche in movimento nello stesso ambiente. Fine gioco attende la consegna se il lancio è in corso. In baia il cane nuota e riporta, il pappagallo vola, gli altri aspettano sulla riva. Fai un giro mantiene il pappagallo in esplorazione tra appoggi vicini fino al richiamo. Con un amico al seguito vicino a piedi su percorso libero, Animali propone coccole e lanci a turno. Salvataggi invariati, nessun servizio a pagamento.

🚀 30/12/2026 · 1.9.0 su main 0832494. 🟢 PASS Chrome su GitHub Pages, avvio. 👤 Conferma iPhone aperta.

### 30/12/2026 · 1.9.1

DT-071 · 🟢 PASS utente 1.9.0 per le modifiche, con segnalazione sulle chiome. In 1.9.1 il pappagallo in volo o su un appoggio alto viene disegnato dopo le chiome. Le zampe si posano sul bordo superiore in base alla scala dell’albero. Stessa regola per le pause spontanee. Invariati appoggi sui tetti, soste al suolo e profondità degli animali terrestri.

🚀 30/12/2026 · 1.9.1 su main f1d7d4e. 🟢 PASS Chrome su GitHub Pages, avvio. 👤 Conferma iPhone aperta.

### 30/12/2026 · 1.10.0

DT-020/024/036 · PET 4. Approvati e implementati allenamento positivo, comandi, crescita, gioco di memoria e gare. Aprire Allenamento da Animali con compagno a piedi o toccando un residente in Villa moderna. Due comandi comuni e una specialità per specie. Dopo l’animazione fai i complimenti. Tre stelle per imparare un comando. Una stella per ciascuno apre la Coppa delle zampe, 5 prove di precisione contro Pip, senza timer. Memoria con sequenze da 1 a 5. Crescita con lodi, cure utili, riporto e giochi. Giovane a 8 punti, adulto a 24, aumento visibile della taglia. Nessuna penalità per assenza. Progressi individuali locali v3 opzionali, nessun costo.

🚀 30/12/2026 · 1.10.0 su main 510da3f. 🟢 PASS Chrome su GitHub Pages, avvio. 👤 Conferma iPhone aperta.

### 30/12/2026 · 1.10.1

DT-020/024/036 · PET 4. A tre stelle il comando compare in Animali per il compagno a piedi e nella scheda del residente toccato in villa. Valgono anche le stelle già salvate. Le esibizioni rispettano i bisogni e non assegnano punti. Girati usa otto pose a intervalli di 45° sul posto per le sei specie, anche in allenamento. Vola in cerchio resta distinto.

🚀 1.10.1 · 67e1c2d · 🟢 PASS avvio online su Chrome. 🟢 PASS utente del 30/12/2026 · PET 5 completato (Cuccioli B3, Veterinario E1 e Pensione animali E2). Dispositivo non specificato nella conferma.

### 30/12/2026 · 1.11.0

DT-020/024/036 · PET 4. In Villa moderna aprire Animali → Un nuovo cucciolo. Due adulti della stessa specie (24 punti ciascuno), senza bisogni segnalati, rientrati o con il giocatore, un posto libero. Scegliere un nome di fantasia diverso da quelli dei genitori. Un solo piccolo, terza variante disponibile, senza costi. Schiusa per tartaruga e pappagallo. Uscire prima della fine annulla. Genitori nella scheda, dati locali v3 compatibili. Il compagno attivo rimane invariato.

🚀 1.11.0 · 93026d2 · 🟢 PASS avvio online su Chrome. 👤 Collaudo iPhone aperto.

### 30/12/2026 · 1.12.0

DT-072 · In chat locale scrivi «Vuoi adottare Luna?» oppure rispondi all’invito 💬🐾 del PNG. Apri proposta, accetta o proponi un altro animale, rivedi e conferma oppure annulla. Un posto per ciascuno dei sei residenti abilitati, Lino escluso. Animali in viaggio esclusi. Le adozioni definitive liberano spazio, conservano i nomi dei genitori e proteggono il salvataggio locale dalle modifiche concorrenti. I residenti alternano custodia a casa simulata, passeggiata e gioco. Quattro visitatori 🧳 a rotazione, 136 nomi, chat, seguito a piedi in esterni, attesa, gioco e adozione. Partenza definitiva con il piccolo, nessun archivio dei visitatori tra sessioni. Nessun servizio esterno o pagamento.

🚀 1.12.0 · 0b78b07 · 🟢 PASS avvio online su Chrome. 👤 Collaudo iPhone aperto.

### 30/12/2026 · 1.12.1

DT-072 · Otto visitatori esterni simultanei anziché quattro, otto punti di partenza. Invariati residenti, nomi, ricambio e adozioni. 

🚀 1.12.1 · 4ef0575 · 🟢 PASS avvio online su Chrome. 👤 Collaudo iPhone aperto.

### 30/12/2026 · 1.13.0

DT-020/024/036 · PET 5. Da Animali presso Cuccioli, visita animata del compagno in tre passaggi con scelta degli strumenti e possibilità di interrompere. Alla fine salute al 100%, conteggio visite e indicazione del prossimo bisogno. Pensione con ritiro sul posto senza altro compagno. Pet sitter in Villa moderna per i residenti. Custodia gratuita, progressiva durante la partita, nessuna perdita per assenza. Posti riservati, niente adozione o nido durante la custodia. Salvataggi locali v3 compatibili. DT-072 integrata la patch nomi inclusa Mako Mermaids, 203 nomi e 8 visitatori.

🚀 1.13.0 · 4b8b847 · 🟢 PASS avvio online su Chrome. 👤 Collaudo iPhone aperto.

### 30/12/2026 · 1.14.0

PET 5 · Due lotti boschivi senza edifici convertiti mantenendo la griglia 10×10 e le 16 sedi esistenti. Veterinario E1, banco 🩺 per le visite. Pensione animali E2, campanello 🛎️ per affido e ritiro. Entrambi disponibili sulla mappa, nella chat e dal menu Animali nella sede pertinente. Cuccioli B3 conserva adozioni, alimentazione e acquisti. Pet sitter in villa e custodie v3 invariati.

🚀 1.14.0 · 3772e3a · 🟢 PASS avvio online su Chrome e mappa con le due nuove destinazioni. 👤 Collaudo iPhone aperto.


### 30/12/2026 · 1.14.1

BUG-017 · Ogni banco ha gusti e decorazione propri. Il carrello, la cassa e lo zaino conservano la ricetta scelta. BUG-018 / DT-072 · I visitatori adulti possono accettare o rifiutare i passaggi. Se avete concordato una meta, scegli il loro nome in Auto. Saluto e uscita fuori campo. DT-073 · Versione accanto al nome anche sugli schermi piccoli.

🚀 1.14.1 · 478f70b · 🟢 PASS avvio, titolo e versione in gioco su Chrome all’indirizzo principale GitHub Pages. Il link con parametro ?v=1.14.1 mostrava ancora 1.14.0 durante la verifica. 👤 Collaudo utente aperto.

🟢 PASS utente 1.14.1 · 30/12/2026 · BUG-017, BUG-018 e DT-073. Collaudo chiuso.


### 30/12/2026 · 1.15.0

Nuovi profili locali con nome di fantasia, soprannome, genere facoltativo e compleanno senza anno. Editor con quattro schede, anteprima e scelta casuale. Fisionomie per residenti e visitatori. Villa, bici dal menu Auto e 200 monete nelle nuove partite. Se esiste solo un archivio animali precedente si mantiene il saldo iniziale storico di 250. Salvataggio automatico, manuale, backup JSON e reset in due passaggi da Avatar → Partita e backup.

🚀 1.15.0 · d4ad112 · GitHub Pages completato. 🟢 PASS online Chrome su indirizzo principale dopo ricarica. Confermati versione, 200 monete, apertura editor, campi compleanno e comando Partita e backup. 👤 Collaudo iPhone aperto.


### 30/12/2026 · 1.15.1

BUG-019 e BUG-020 · Campioni disegnati come l’anteprima e gambe del colore della pelle sotto la gonna. DT-055 · Pantaloni corti, canottiera, visiera, paglia, cappello elegante e berretto invernale. I valori delle opzioni precedenti sono invariati.

🚀 31/12/2026 · 1.15.1 · 1ad20df · GitHub Pages completato. 🟢 PASS online Chrome, versione in gioco e sei opzioni verificate in Avatar → Stile. 👤 Ricontrollo Safari iPhone aperto.


### 31/12/2026 · 1.16.0

Villa moderna · Dal letto del salotto si entra nella cameretta. Otto postazioni e anteprima di pareti, letto, mobile e decorazioni. Le scelte sono gratuite e persistenti per partita. Nuovi personaggi e cambio di partita con anteprime. La partita originale resta nelle sue chiavi. Ogni personaggio aggiuntivo ha salvataggio, cuccioli, progressi e backup separati. Alla riapertura si riprende l’ultimo selezionato.

🚀 1.16.0 · 0848434 · GitHub Pages completato. 🟢 PASS online Chrome per avvio, versione e pulsante I miei personaggi. Cameretta verificata in Chromium locale. 👤 Collaudo iPhone aperto.


### 31/12/2026 · 1.16.1

Villa moderna · Passaggio laterale fra salotto e cameretta. Apertura progressiva, attraversamento camminando o con il pulsante. Rimossi accessi dal letto e dai menu dei mobili. La navigazione automatica dalla camera ora attraversa il salotto. Nuove finiture interne e arredi disegnati per Villa moderna, Casa sul mare e Casa rosa. Nessuna modifica al formato dei salvataggi.

🚀 1.16.1 · 65ad993 · GitHub Pages completato. 🟢 PASS online Chrome per versione, ingresso villa e indicazione porta sulla parete destra. 👤 Collaudo iPhone aperto.


### 31/12/2026 · 1.17.0

Mappa → Case e residenti permette di consultare proprietario, abitanti e indirizzo e avviare il percorso. Avatar → La mia casa apre la scheda personale. Quattro nuove abitazioni, assegnazioni per profilo e compatibilità con i salvataggi precedenti.

🚀 1.17.0 · e258c6d · GitHub Pages completato. 🟢 PASS online Chrome per versione, mappa e registro delle sette case. 👤 Collaudo iPhone aperto.


### 31/12/2026 · 1.18.0

Villa moderna, cameretta. Tocco sullo specchio o Usa → Specchiati, avvicinamento a piedi e riflesso personalizzato. Piega, trucco sulle guance e lavaggio al lavabo con bersagli touch, modalità rapida, annullamento e salvataggio per profilo. Chat DT-074 con domande sulla casa, lotto e punti di riferimento.

🚀 1.18.0 · 2314819 · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Collaudo iPhone aperto.


### 31/12/2026 · 1.18.1

DT-074 · Risposte sulla posizione della casa più chiare, anche quando si chiede se è vicina a un luogo preciso. Invariati lotti, distanze e salvataggi.

🚀 1.18.1 · c36b19c · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Resta verifica utente BUG-021.


### 31/12/2026 · 1.19.0

Villa moderna · Nuovo bagno, porta a sinistra del salotto. Dal cesto degli asciugamani si raggiunge la doccia passando dalla porta. Doccia guidata con temperatura, risparmio d’acqua, spugna, risciacquo e asciugatura, oppure rapida. L’amico e il cucciolo restano fuori.

🚀 1.19.0 · ce79520 · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Collaudo bagno su iPhone aperto.


### 31/12/2026 · 1.20.0

Armadio interattivo con anteprima, cambio animato, preferiti per profilo e recupero del completo della Boutique. Sei nuovi capi acquistabili una sola volta per profilo a 5 monete virtuali ciascuno, con pagamento selettivo. Restano gratuite le opzioni precedenti.

🚀 1.20.0 · 5d34491 · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Collaudo armadio su iPhone aperto.


### 31/12/2026 · 1.21.0

Letto interattivo nella cameretta della Villa moderna, risveglio, riordino guidato e stato persistente per profilo. Energia iniziale 80%, consumo camminando su terra e ripristino fino al 100% durante il sonno. A zero si può continuare a giocare. Nessun consumo offline. Compatibilità con i salvataggi precedenti.

🚀 1.21.0 · f7e61bc · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Collaudo letto su iPhone aperto.


### 31/12/2026 · 1.21.1

BUG-022 · Eliminato il vecchio letto fisso del salotto della Villa moderna e liberato il passaggio. Nessun cambiamento ai salvataggi.

🚀 1.21.1 · dca2896 · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Verifica utente BUG-022 aperta.


### 31/12/2026 · 1.22.0

Cucina interattiva nella Villa moderna. Frullato di mela, insalata croccante, macedonia, vellutata e colazione. Preparazione animata, piatti conservabili, ricettario per profilo, recupero energia e spesa integrata con la cassa. La precedente animazione della colazione è sostituita dalla ricetta.

🚀 1.22.0 · b1fa242 · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 


### 01/01/2027 · 1.23.0

Nuova cucina con sala da pranzo della Villa moderna. L’avatar raccoglie gli ingredienti e li porta nella ciotola, poi trasporta la preparazione al forno o ai fornelli se necessario. Aggiunti focaccia al formaggio e spezzatino. Il piatto pronto è salvato nello zaino fino al servizio o alla conservazione. Il cornetto dei salvataggi precedenti passa dal frigo alla dispensa. Ripristino del codice dal commit ab842619f376109a13282d20e064c5ca948f2859 con backup partita precedente per i vecchi client.

🚀 1.23.0 · dfa0998 · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Collaudo cucina su iPhone aperto.

🟢 PASS utente · 01/01/2027 · 1.23.0 · Collaudo della cucina e sala da pranzo della Villa moderna completato.


### 01/01/2027 · 1.24.0

Villa moderna · Quattro coperti, inviti, pasti condivisi, credenza e lavello. I salvataggi 1.23.0 conservano il piatto già sul tavolo nel primo posto. Per tornare alla versione precedente usare il commit ddc3695e1ce46ade8c6090ad38aeae257f174bd4 e il relativo backup locale della partita.

🚀 1.24.0 · 67fd198 · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Collaudo utente aperto.


### 01/01/2027 · 1.24.1

BUG-024 · I visitatori esterni che seguono il giocatore entrano nella Villa moderna e compaiono nel menu degli invitati. Corretto il dialogo «Vieni da me?» seguito da «A mangiare». Nessuna variazione al formato dei salvataggi. Ripristino dal commit 32aa129b958498f555b82aa0e051993e06c25670.

🚀 1.24.1 · 0ec10c8 · GitHub Pages completato. 🟢 PASS avvio online Chrome e indicatore versione. 👤 BUG-024 in attesa di collaudo utente.


### 01/01/2027 · 1.24.2

Gli amici al seguito entrano in cucina e si muovono fra gli arredi. L’invito li accompagna dal punto corrente alla sedia. Bagno sempre privato. Ripristino alla revisione b01784f.

🚀 1.24.2 · 29bd638 · GitHub Pages completato. 🟢 PASS avvio online Chrome e indicatore versione. 👤 Collaudo utente aperto.


### 01/01/2027 · 1.25.0

Cinque ricette da imparare oltre alle sette già disponibili. Livelli per ricetta, fonte e voti persistenti. La ciotola apre Sperimenta, con nome, varianti e riconoscimento delle ricette esistenti. Dopo il pasto gli invitati valutano la propria porzione. Ripristino del codice alla revisione 32cc577 con backup della partita precedente.

🚀 1.25.0 · 847cbac · GitHub Pages completato. 🟢 PASS avvio online Chrome e indicatore versione. 👤 Collaudo utente aperto.


### 02/01/2027 · 1.26.0

DT-076 · 21 interni con due porte laterali, arredi a tema, percorsi e prima attività per stanza. Villa moderna e servizi attivi conservati. Aggiunte tre facciate chiuse con destinazione in mappa e versione prevista. Adeguati dialoghi e salvataggio della stanza. Ripristino del codice tramite versione precedente 12951bf. Prima di tornare indietro esportare il salvataggio e uscire dalle nuove stanze.

🚀 1.26.0 · b6e917c · GitHub Pages completato. 🟢 PASS avvio online Chrome e indicatore versione. 👤 Collaudo utente aperto.


### 02/01/2027 · 1.27.0

DT-075 · Aperta l’Accademia E3, con cinque corsi dal catalogo esistente. Nuove animazioni di preparazione, assaggio e avanzamento nel ricettario. Un corso per profilo, ripresa dal passaggio completato e cambio all’ingresso. Per ripristinare il codice usare fbda0dc con un backup precedente alla 1.27.0, poiché la 1.26.0 non riconosce E3 come interno né la nuova fonte.

🚀 1.27.0 · c411be2 · GitHub Pages completato con 33d916a. 🟢 PASS avvio online Chrome e indicatore versione. 👤 Collaudo utente aperto. E3 attuale su un piano, evoluzione modulare DT-076 da integrare.


### 02/01/2027 · 1.27.1

Accademia E3 · Iscrizione di 10 monete virtuali una tantum per ricetta e profilo, con conferma, saldo e annullamento. Ripetizioni gratuite. Un corso attivo alla volta. Cambiare corso azzera i passaggi in sospeso e conserva il diritto di iscrizione. Accesso riconosciuto per corsi già in svolgimento e ricette con fonte Accademia. I vecchi salvataggi non documentano eventuali ripetizioni di ricette apprese altrove. Ripristino del codice a dabbcb8 con backup precedente alla modifica.

🚀 1.27.1 · b14512e · GitHub Pages completato. 🟢 PASS avvio online Chrome e indicatore versione. 👤 Collaudo utente aperto.


### 02/01/2027 · 1.27.2

Dialogo in italiano con Giada per informazioni e iscrizioni senza aprire il menu Iscrizioni. Restano validi prezzo e acquisti precedenti. Ripristino del codice a f6baab7. Nessuna variazione al formato dei salvataggi.
