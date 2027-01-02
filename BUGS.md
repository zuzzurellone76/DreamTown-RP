# Anomalie

## BUG-001 · Alberi sulla strada · 27/12/2026

Segnalato durante A5. In prossimità delle facciate la posizione degli alberi invadeva la viabilità. Il centro della cella (235) comprendeva lo spazio della strada. Corretto in 1.0.0, centro dell’area verde a 180, con riposizionamento degli alberi e allineamento di porte, mappa e collisioni. Verifica automatica dei limiti e controllo visivo superati in locale. Verifica automatica ripetuta online con esito positivo. Da confermare su iPhone.

## BUG-002 · Bordo trasversale tra strade urbane e bosco · Correzione pubblicata, PASS utente

27/12/2026 · 1.1.0 · iPhone · Gravità grafica, transito possibile. Avvicinandosi alla Villa moderna dal raccordo F6–A1 il bordo chiaro urbano attraversa l’asfalto diagonale. Le strade appaiono separate. L’utente conferma che l’auto passa. Atteso asfalto continuo con bordi solo esterni. DT-015 prevede controllo visivo e di transito anche sugli altri innesti. Nessuna correzione applicata.

## BUG-003 · PNG torna istantaneamente alla posizione iniziale · Aperto

28/12/2026 · Segnalazione utente: dopo un viaggio in auto con un PNG, alla discesa il personaggio ritorna immediatamente alla posizione originaria. Atteso: posizione di discesa conservata e successivo movimento coerente. Versione/dispositivo da confermare, riproduzione tecnica non ancora eseguita. Collegato a DT-042.

### BUG-003 · Approvazione 28/12/2026

Correzione autorizzata, priorità alta, ciclo P1. Anomalia ancora aperta; riproduzione e collaudo non eseguiti.

### BUG-002 · Correzione P0 28/12/2026

Riprodotto sulla 1.1.0 nel modello di disegno Node: bordi sovrapposti all’asfalto ai tre raccordi (84 campioni per vista F2 e C6; 96 per vista F6). Causa: ogni copia del mondo disegnava separatamente bordo, asfalto e segnaletica, coprendo l’asfalto della copia precedente. In 1.1.1 candidata, composizione globale per strati anche nell’atlante. PASS 15.746 campioni nel modello, raster reale Canvas e trasferimenti nei due sensi in Chromium. [PR #1](https://github.com/zuzzurellone76/DreamTown-RP/pull/1), [test CI](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52274457811). 1.1.1 pubblicata (f78192c), raccordo F6 osservato in Chrome desktop senza bordo trasversale. Rimane aperto fino a verifica su iPhone e conferma utente.

### 28/12/2026 · P0 chiuso · 1.1.1

🟢 PASS utente generale sul collaudo proposto della 1.1.1, inclusa la correzione BUG-002 (DT-015). Dispositivo, ascolto e singole prove DT-014/A2–A5 non specificati. Supera le precedenti note di attesa per P0. P1 avviato con DT-041 come prima release intermedia.

### 28/12/2026 · P1 · 1.1.3 · BUG-004 / DT-041 / DT-016 / DT-017

🔴 FAIL 1.1.2 su iPhone, riprodotto in Node. Il saluto ammetteva solo alcuni nomi e l’invito richiedeva una meta. Ora la presentazione riceve un saluto senza memorizzare il nome nel contesto. L’invito generico chiede la destinazione e accetta una risposta breve. Il PNG non segue ancora a piedi. Auto al 49% delle dimensioni originarie, partenza laterale e guida libera entro il margine di sicurezza dell’asfalto.

🟢 [PASS Node e Playwright Chromium](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52296951568) su d988548. Chat touch con pseudonimi, negazioni e inviti, regressione ambienti, joystick simulato con puntatore e tastiera. Separazione geometrica di due ingombri su segmenti e curve, senza traffico reale. Ripristino 2f284a1. 👤 Da confermare su iPhone. Prossimo P1 BUG-003.


### 1.1.4 · P1 · 28/12/2026 · BUG-003, DT-042 e DT-043

BUG-003 dipendeva dal disegno fisso presso gli edifici. Corretto per la sessione corrente. 👤 In attesa di verifica utente.


### 1.1.5 · 28/12/2026 · P1 · DT-042 e DT-043

BUG-005 · 1.1.4. Gli alberi delle facciate erano disegnati in un unico passaggio e alle chiome del bosco mancava la traslazione della copia del mondo. Corretto in 1.1.5. BUG-003 confermato risolto dall’utente per discesa e seguito.


### 1.1.6 · P1 · 28/12/2026 · DT-046 e DT-042

BUG-006 · Nella 1.1.5 lo spostamento fisso di 48 unità poteva lasciare il passeggero sulla carreggiata. Ora la ricerca radiale usa la distanza dagli assi stradali anche agli incroci. 👤 Collaudo utente.


### 1.1.7 · P1 · 28/12/2026 · DT-047 e DT-042

BUG-007 · Aspetta qui cancellava il percorso in strada. Ora usa la ricerca del bordo stradale già usata per la discesa. 👤 Collaudo utente.


### 1.1.8 · P1 · 28/12/2026 · DT-042, DT-047 e DT-048

BUG-008 · Mia al parco era disegnata separatamente dalla posizione davanti all’ospedale. Ora il gioco con la palla e la salita in auto consultano lo stesso personaggio. 👤 Collaudo utente.


### 1.1.9 · P1 · 28/12/2026 · BUG-009

Il disegno del nuoto era limitato al giocatore e la sovrapposizione di un’onda lasciava visibili le scarpe. Corretto con controllo individuale e ritaglio alla linea dell’acqua.

🟢 PASS utente · 28/12/2026 · Nuoto e ritorno a riva alla Baia delle stelle. BUG-009 chiuso nella 1.1.9.


### 1.2.0 · P1 · 28/12/2026 · DT-030/037 e DT-045

Durante il collaudo la cessione di precedenza prolungata poteva innescare l’inversione. Separato il tempo di attesa da quello di blocco. PASS automatico dopo correzione.


### 1.2.1 · P1 · 28/12/2026 · DT-045 · BUG-010

Il segno della velocità e l’orientamento venivano invertiti dopo circa tre secondi di blocco. Eliminata la rotazione di 180°. Le auto automatiche mantengono il senso del circuito. Dopo un blocco prolungato arretrano gradualmente fino a 34 unità, con luci bianche e controllo dello spazio posteriore. In coda e in attesa di precedenza restano ferme. Ripartono in avanti quando il passaggio è libero. Rotazione progressiva in curva. Nessun cambio ai comandi del giocatore. Un ostacolo permanente può mantenere ferma la fila. 👤 Collaudo utente.


### 1.2.2 · P1 · 28/12/2026 · DT-045 · BUG-011

Il blocco della retromarcia in coda impediva alla seconda auto di lasciare spazio. Introdotta retromarcia coordinata. 👤 Collaudo utente.


### 1.2.3 · P1 · 28/12/2026 · DT-045 · BUG-012

Il controllo della distanza già percorsa impediva una seconda retromarcia e mancava il recupero a metà manovra. Ogni veicolo automatico rivaluta il blocco ogni 10 secondi di immobilità nel gioco attivo. Può ripetere la retromarcia, liberare la precedenza o ripercorrere gradualmente una manovra interrotta. Se non c’è spazio attende. Il traffico anticipa il passo dei pedoni consentendo ai mezzi di allontanarsi. 👤 Collaudo utente.

### BUG-013 · P1 · Incrocio pedonale occupato (1.2.5 candidata)
🟠 Durante la regressione CI il lavoratore Elio è rimasto fermo sul percorso verso il parco, a fronte di un attraversamento occupato. Runner 52439694480. Aggiunta ricerca di una breve deviazione dopo 2 s di blocco, con campioni di collisione e controllo distanza dai veicoli, senza teletrasporti; il waypoint originale resta in coda. Aggiunto test deterministico su veicolo fermo e ripetizione regressione. Da verificare.

🟢 BUG-013: correzione superata in [CI 52440119363](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52440119363), prova mirata e regressione completa. Dieci simulazioni JS di itinerari superate. Collaudo utente ancora aperto.

### BUG-014 · Braccia doppie durante il surf · 1.2.6 · 29/12/2026
🔴 Segnalazione iPhone: avatar e Leo mostrano quattro braccia (due braccia normali più un secondo disegno aggiunto dal render surf). Correggere il disegno su una sola coppia di braccia in posa bilanciata; verificare giocatore e tutti i compagni, senza alterare nuoto e tavole.

### BUG-015 · Occlusione e ordine prospettico dei personaggi · 1.2.6 · 29/12/2026
🔴 Segnalazione iPhone: quando il giocatore si trova dietro Leo, appare sopra il suo volto. Rendering in ordine fisso anziché per profondità dei piedi. Ordinare i personaggi per coordinate di appoggio nel piano (anche negli interni), garantire spazio a distanza ravvicinata e preservare collisioni, etichette e chiome.

### 1.2.7 · Correzioni BUG-014 e BUG-015
🟢 Collaudo automatico [PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52504322944): nel surf un solo modello dell'avatar con due braccia in posa bilanciata; disegno dei personaggi in ordine crescente della profondità dei piedi, allontanamento a distanza ravvicinata e chiome preservate. Durante la prima regressione rilevata interferenza con routine dei lavoratori, rimossa distinguendo sede lavorativa da spazio dei quattro amici; prova aggiunta e regressione completa ripetuta. 👤 Collaudo iPhone aperto.


### DT-068 · 1.3.2 · 29/12/2026 · Variabilità dei test
Timeout del gesto sulla sabbia e due FAIL della prova temporizzata di discesa in presenza di traffico casuale. Il comando sulla spiaggia ora termina alla coordinata di arrivo. Verifica dei tempi del marciapiede a strada libera separata da una prova Node con ostacolo fermo, attesa e ripresa dopo rimozione. Il modello non esclude altri blocchi con traffico casuale. Da controllare manualmente agli incroci.


### BUG-016 · DT-068 · 29/12/2026
🔴 FAIL utente 1.3.2. I pulsanti sotto l’atlante richiamavano ancora le funzioni di posizionamento istantaneo, anche con uscita forzata dal veicolo. Nella 1.3.3 le destinazioni usano navigateTo con uscita dalla stanza tramite porta. Le vecchie funzioni travel e outing restano per preparare le prove automatiche e sono scollegate dai comandi. Da confermare su iPhone.


### 29/12/2026 · DT-068 · 1.3.3 · BUG-016
🟢 PASS generale utente su iPhone («Tutto pass»). BUG-016 chiuso. Le due schermate mostrano una nuova esigenza di educazione stradale nella navigazione automatica. Il PASS riguarda la versione attuale e non certifica le nuove regole di percorso.


### 29/12/2026 · DT-068 · candidata 1.3.4
Durante lo sviluppo, tratti lunghi interpretati dal lato opposto della mappa e interferenza tra pedone sul marciapiede e corsia a B3. Corretti i raccordi e portato il percorso pedonale da 64 a 69 unità dall’asse, mantenendo le distanze di collisione. Ripetizione positiva su percorso B3 e combinazioni tra le 25 mete.

### 29/12/2026 · DT-068 · 1.3.5

Segnalazione utente C3 su 1.3.4. Alternanza di accelerazione e arresto alla soglia di collisione. Corretto anticipando la frenata. 🟢 PASS automatico, da confermare su iPhone.

### 29/12/2026 · DT-068 · 1.3.6

Il comando Auto assegnava direttamente le coordinate stradali al giocatore. Rimosso il salto. Verifica automatica positiva.

### 30/12/2026 · PET · 1.6.0

1.5.0 · Animali fermi e impossibilità di ripartire con un cucciolo da casa. Risolti con movimento e scelta in villa in 1.6.0. 🟢 PASS automatico. Conferma utente aperta.

### 30/12/2026 · 1.9.0

DT-071 · Segnalazione utente sul criceto davanti al viso. Causa: disegno dei pet dopo tutti gli attori. Ora profondità per posizione dei piedi e affiancamento quando libero il passaggio. Risolta anche la scomparsa in baia. 🟢 PASS automatico. Conferma utente aperta.

### 30/12/2026 · 1.9.1

DT-071 · 🟢 PASS utente 1.9.0 per le modifiche, con segnalazione sulle chiome. In 1.9.1 il pappagallo in volo o su un appoggio alto viene disegnato dopo le chiome. Le zampe si posano sul bordo superiore in base alla scala dell’albero. Stessa regola per le pause spontanee. Invariati appoggi sui tetti, soste al suolo e profondità degli animali terrestri. Causa: ordine di disegno e appoggio al centro della chioma. 🟢 PASS automatico.

🟢 PASS utente 1.9.1 · DT-071. Confermata la correzione del volo e delle soste del pappagallo sulle chiome. Anomalia chiusa.

### 30/12/2026 · 1.12.0

DT-072 · Risolte in sviluppo la collisione fra i nomi delle funzioni del parco e degli animali adottati e la presenza di visitatori fuori campo nel disegno. Ripetuti i test di adozione e ordinamento dei personaggi.


### BUG-017 · Gelateria — associazione gusti · 30/12/2026
🔴 Segnalazione utente iPhone: tutti i gusti vengono caricati nel primo tipo di gelato. Screenshot Gelateria ore 21:41; versione non visibile, ultima release documentata 1.13.0. Priorità alta. Verificare associazione tra prodotto selezionato, gusto, variante e carrello, identificativi e gestori dei menu. Atteso: ciascun gusto associato al prodotto scelto, quantità e saldo corretti, nessuna confluenza indebita nel primo tipo. Test ogni tipo/gusto, acquisti misti, rimozione, cassa, inventario e regressione altri negozi. Causa da accertare; correzione e collaudo non ancora eseguiti. Integrare nella prossima patch correttiva.

### 30/12/2026 · 1.14.0

Il test DT-068 con taxi B3 ha fallito una volta dopo la verifica delle 27 mete. Ripetuto integralmente senza modifiche, PASS. Causa non accertata, monitorare.


### BUG-018 · Visitatori occasionali — congedo improvviso · 30/12/2026
🔴 Segnalazione utente: visitatori talvolta spariscono mentre seguono il giocatore; non possono salire in auto (limitazione attuale documentata DT-072, non regressione accertata). Priorità alta. Verificare timer di ricambio e stato seguito. Atteso: congedo comunicato, allontanamento fisico, nessuna sparizione visibile. Causa da verificare; nessun test o correzione eseguiti.


### 30/12/2026 · Approvazione patch BUG-017 / BUG-018 e DT-072
🔵 Approvazione esplicita utente: correggere associazione gusti gelateria e congedo improvviso visitatori; autorizzata anche estensione trasporto e coerenza sociale DT-072/042/054/068 secondo criteri sopra registrati. Priorità alta, unica patch prima del ciclo AVATAR/SAVE, mantenendo autonomia, consenso, sicurezza minori e otto visitatori. Verificare cause, test mirati e regressione Chromium, aggiornare registri e pubblicare secondo autorizzazione permanente AGENTS.md. Nessun costo esterno autorizzato. Questa registrazione non attesta implementazione, test o deploy.


### 30/12/2026 · 1.14.1

BUG-017 · Riprodotto su Chromium a 390×844. Un array condiviso e il disegno a coordinate fisse trasferivano tutto sul cono. Ora stato separato per banco e ricetta memorizzata all’acquisto. BUG-018 · Il seguito si interrompeva senza risposta per distanza, ingresso o auto e il ricambio ignorava la visibilità. Ora attesa fuori dagli interni, pausa durante il viaggio, saluto prima del ricambio e rimozione fuori campo. 🟢 PASS automatico. 👤 In attesa di conferma utente.


### 30/12/2026 · 1.15.1

🔴 FAIL utente 1.15.0 · BUG-019 · Campioni pelle visivamente invertiti su iPhone. I valori erano ordinati correttamente, ma i campioni CSS e l’avatar canvas apparivano diversi. Campioni ora su canvas per tutte le palette.
🔴 FAIL utente 1.15.0 · BUG-020 · Pantaloni visibili sotto la gonna. Il disegno delle gambe ora tiene conto dell’abito e della pelle, anche per i PNG. 👤 Ricontrollo su iPhone aperto per entrambi.

🟢 PASS utente · 31/12/2026 · 1.15.1 · Collaudo avatar concluso. Chiusi BUG-019 (colori) e BUG-020 (gonna). Confermati i nuovi capi e cappelli della patch DT-055.


### 31/12/2026 · 1.16.1

Osservazione di regressione DT-068 · Un esito negativo su taxi e svolta B3 in parallelo, due ripetizioni isolate positive. Da monitorare.


### 31/12/2026 · 1.17.0

Risolto errore di sintassi nella scheda casa durante lo sviluppo. Monitorare le asserzioni intermittenti sul taxi e sul posto libero per il secondo ospite. Le prove isolate sono passate, causa non accertata.


### 31/12/2026 · 1.18.0

Allineato il controllo del titolo. homes17 ora campiona la partenza nell’evento di clic e canopy controlla il posatoio nello stesso aggiornamento, per evitare interferenze dei fotogrammi successivi. DT-068 taxi intermittente in parallelo, ripetizione originale e isolata positive, causa non accertata. Nessuna modifica al traffico.


### 31/12/2026 · 1.18.1

BUG-021 · 🔴 FAIL utente su 1.18.0. Dopo «Dove abiti?» la seconda frase di «Dov’è?» spostava il soggetto sul punto di riferimento. Ora la casa resta il soggetto e la distanza completa la stessa frase. 👤 In attesa di riconferma.


🟢 31/12/2026 · PASS utente 1.18.1 · Confermata la correzione delle risposte a «Dov’è?» in DT-074. BUG-021 chiuso.


### 31/12/2026 · 1.19.0

Monitoraggio secondo passeggero patch141 · Esito intermittente come nella 1.17.0, ripetizione isolata positiva. Nessuna modifica alla gestione dei passeggeri.


### 31/12/2026 · 1.21.1

BUG-022 · La Villa moderna mostrava ancora un letto fisso accanto alla TV nella sala principale. Il salotto conservava l’arredo originale e condivideva gli ingombri con le stanze laterali. Rimosso il mobile fisso, esclusi comando, collisione e posatoio. Percorsi distinti. Verifica utente della correzione in attesa.


### 31/12/2026 · Villa moderna

🟢 PASS utente 1.21.1 · BUG-022 chiuso. Confermata la rimozione del letto fisso dal salotto della Villa moderna.


### 01/01/2027 · 1.23.0

BUG-023 · Collaudo cucina. Un errore di arrotondamento sul percorso di ritorno dal frigo faceva rilevare un ostacolo sul bordo della ciotola. Corretto il margine degli arredi. Limitato anche il comando di ingresso alla soglia per mantenere libero lo spazio del vecchio letto. 🟢 PASS touch e cameretta.


### 01/01/2027 · 1.24.1

🔴 FAIL utente 1.24.0 · BUG-024 · I visitatori esterni in modalità Seguimi restavano fuori dalla Villa e non figuravano tra gli invitati. La risposta «A mangiare» perdeva il contesto dell’invito. Le routine di ingresso e del tavolo consideravano solo i residenti. Correzione 1.24.1 in collaudo utente.

🟢 PASS utente · 01/01/2027 · 1.24.2 · BUG-024 chiuso con il collaudo complessivo della 1.24.2. Prova specifica del visitatore esterno documentata nei test automatici.


### 01/01/2027 · 1.25.0

Durante il collaudo DT-041 il riconoscimento di «come si fa» intercettava «come faccio a prendere la pizza?». Delimitata la parola intera per conservare le indicazioni verso la pizzeria.


### 02/01/2027 · 1.27.0

DT-075 · L’accesso a E3 chiamava il disegno delle case per tutti gli edifici a partire dal numero interno 18. Limitato il ramo alle quattro case 18–21. Verifica in tests/academy27.py.


### 02/01/2027 · 1.27.2

DT-041 · Segnalazione 1.27.1. La reception mostrava un’addetta che non era raggiungibile in Chat. Correzione mirata alla reception pubblica E3, entro la normale distanza di voce. Verifica tests/desk272.py.
