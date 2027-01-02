# Registro dei collaudi

## 27/12/2026 · DT-012 · 8743019

- Scuola, PASS utente sul pilota. Regressione Chromium superata per studio, interruzione, gesti e zaino.
- Altri 15 edifici, PASS automatico in sequenza su Chromium a 390 × 844. Ingresso dalla mappa, posizionamento simulato presso i sei oggetti per edificio, apertura del menu, campioni di animazione, annullamento e completamento con tempo simulato. Controllo del saldo e delle ricompense.
- Prove extra locali e online superate per arredo, premio unico della cassaforte, apertura dell’editor avatar, saldo insufficiente e cucciolo al seguito. HTML pubblicato identico a quello testato.

Da verificare su iPhone reale e con collaudo utente negli altri 15 edifici. Le [prove specifiche](AMBIENTI.md) restano da tracciare singolarmente. Non è stato verificato l’ascolto dei suoni.

### 27/12/2026 · Riscontro utente su DT-012

🟢 PASS generale per le animazioni osservate. L’utente ha ascoltato gli effetti e li trova troppo simili (DT-013). Dispositivo, versione provata e singoli ambienti non specificati. Restano aperte le prove per edificio e su iPhone.

## 27/12/2026 · 1.0.0 · A2–A5

Playwright e Chromium locale, viewport touch 390 × 844. Posizioni simulate e tempo accelerato per le prove delle azioni. Uso reale dei comandi browser per aperture, uscite e interruzioni.

- 🟢 PASS · A2. TV interrotta e accesa/spenta, pianta, doccia, trasferimenti frigo, piano interrotto, specchio, orsetto, conchiglia, tavola, chiave 101 respinta da 102 e restituita.
- 🟢 PASS · A3. Rimozione mela, saldo invariato dopo pagamento interrotto, acquisto, quattro porzioni, tre gusti e assaggio, annullamento e conferma look e taglio.
- 🟢 PASS · A4. Scheda e visita simulata, cibo e cambio cucciolo, deposito con doppio clic e prelievo, indizio unico, soluzione alla radio, film attivo dopo uscita, corona unica.
- 🟢 PASS · A5. Auto con Leo oltre il bordo, discesa, altalena e palla interrotte, surf e ritorno sulla sabbia. BUG-001 verificato con 44 alberi × 3 tempi, incluse chiome e ombre. Controllo visivo dell’incrocio presso la Scuola.
- 🟢 PASS · Regressione. Ingresso e uscita in 16 edifici, prossimità, menu e collisioni su 98 postazioni, interruzione per le azioni avviate, Scuola e libro nello zaino, joystick simulato con puntatore, arredo, cassaforte, saldo insufficiente. Nessun errore JavaScript osservato.
- 🟡 PARZIALE · Apertura parco anche a 320 × 568, 844 × 390, 1280 × 720. Nessuna prova esaustiva di tutte le combinazioni o dei percorsi manuali.
- ⚪ NON ESEGUITO · Safari su iPhone reale, ascolto e collaudo utente A2–A5. A6 in pausa.

### Verifica online · 7179b71 · 27/12/2026

🟢 PASS · GitHub Pages ha completato la pubblicazione. index.html e graphics.js identici ai file provati localmente. Su https://zuzzurellone76.github.io/DreamTown-RP/?v=1.0.0 ripetute con Chromium le prove mirate A2–A5, la regressione nei 16 edifici, la Scuola e il controllo dell’ingombro dei 44 alberi in tre istanti. Restano da verificare su iPhone reale il gioco e l’audio.

## 27/12/2026 · DT-014 · 1.1.0

- 🟢 PASS locale · Playwright e Chromium 390 × 844. Apertura Mappa e accessi F2 e F6 con tocco. Passaggi F2 ↔ A2 e C6 ↔ C1 con tastiera, prova F6 ↔ A1 e strada principale nei due versi con input simulato alla funzione di guida. Passeggero mantenuto, svolte anticipate, auto sulla strada, cammino nel verde. Controllate le distanze dei 592 alberi boschivi dal tracciato.
- 🟢 PASS regressione locale · Scuola, prove mirate A2–A5, ingresso, uscita e menu dei 16 edifici, joystick, saldo, arredo e apertura del Parco in tre formati. Nessun errore JavaScript osservato.
- ⚪ NON ESEGUITO · Safari su iPhone fisico, ascolto e collaudo utente. Il test geometrico delle strade non sostituisce la prova manuale di guida.

### Verifica online · 0a0b531 · 27/12/2026

🟢 PASS · HTML su GitHub Pages identico alla copia verificata. Playwright e Chromium hanno ripetuto i tre raccordi nei due sensi, inclusa la guida diagonale F6 ↔ A1 con tasti simultanei e passeggero. Superate le prove della strada principale, del bosco, della Scuola, delle attività A2–A5 e dei 16 edifici. Collaudo utente ancora aperto.

### DT-014 · Riscontro utente iPhone · 1.1.0 · 27/12/2026

🟢 PASS · Transito dell’auto sul raccordo F6–A1 confermato dall’utente.

🔴 FAIL · Solo grafica. Il bordo interrompe visivamente la strada presso la Villa (BUG-002).

🟡 PARZIALE · Guida percepita come vincolata alla mezzeria, auto troppo larga rispetto alla corsia. Registrate DT-015–020. Collaudo complessivo aperto.

## 28/12/2026 · P0 · 1.1.1 candidata · b584bf4

- 🔴 FAIL riprodotto sulla 1.1.0 nella prova geometrica del rendering (modello dei tratti Canvas): sovrapposizioni di bordo in F2–A2, C6–C1, F6–A1, in entrambe le rappresentazioni della mappa avvolgente.
- 🟢 PASS Node locale e CI sulla candidata: 15.746 campioni di superficie interna; nessun bordo sovrapposto. Geometria dei tre raccordi e strada principale percorsa nei due versi con input simulato a drive(), passeggero mantenuto, verifica di distanza per 592 alberi boschivi.
- 🟡 PARZIALE primo tentativo CI [#1](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52274317950): modello Node PASS; installazione Chromium fallita per incompatibilità Playwright 1.51 con Ubuntu 26.04, test browser NON ESEGUITO. Runner corretto a Ubuntu 24.04 e nuovo collaudo.
- 🟢 PASS [CI #2](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52274457811) Playwright 1.51.0/Chromium, viewport touch simulato 390×844: raster effettivo Canvas dei raccordi, F2–A2/C6–C1 e F6–A1 nei due sensi tramite tastiera, passeggero, discesa, Scuola, 16 edifici, attività A2–A5, inventario/saldo, interruzioni, joystick con puntatore; prova mappa/Parco anche a 320×568, 844×390 e 1280×720. Nessun pageerror osservato dalla suite. Alcune azioni verificano posizioni e tempi simulati, non una partita manuale completa.
- ⚪ NON ESEGUITO: controllo visivo manuale in Safari su iPhone reale, ascolto e collaudo utente A2–A5/DT-014. Nessuna verifica della 1.1.1 online perché non pubblicata.
- Test ripetibili nella [PR #1](https://github.com/zuzzurellone76/DreamTown-RP/pull/1); workflow GitHub Actions con sola lettura del repository e nessuna operazione di deploy. Main resta 1.1.0.

### Deploy 1.1.1 · 28/12/2026 · f78192c

- 🟢 PASS [GitHub Pages](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52279939673): pubblicazione del commit f78192c completata.
- 🟢 PASS smoke online in Chrome desktop: titolo e intestazione 1.1.1, avvio gioco, apertura mappa, selezione Bosco F6 e osservazione visiva del raccordo fino all’innesto urbano, asfalto continuo senza bordo trasversale. [Gioco](https://zuzzurellone76.github.io/DreamTown-RP/?v=1.1.1).
- 🟡 PARZIALE verifica online complessiva: non ripetuta online l’intera suite automatica, già PASS sul codice identico della candidata. Restano collaudo iPhone reale, ascolto e conferma utente A2–A5/DT-014.
- Ripristino disponibile: versione 1.1.0 del codice `index.html` al commit precedente alla release (76c7393, blob c44d767); revert del merge f78192c mantenendo registri e istruzioni di deploy.

### 28/12/2026 · P0 chiuso · 1.1.1

🟢 PASS utente generale sul collaudo proposto della 1.1.1, inclusa la correzione BUG-002 (DT-015). Dispositivo, ascolto e singole prove DT-014/A2–A5 non specificati. Supera le precedenti note di attesa per P0. P1 avviato con DT-041 come prima release intermedia.

### P1 · 1.1.2 · DT-041 · 28/12/2026

[CI Chromium e Node PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52286557294) su c8fd4d8. Risposte locali con contesto per amico, luoghi, alcuni refusi, negazioni e chiarimenti. Prove touch simulate di chat, saldo, cambio amico, dati personali e testo HTML, regressione P0. Nessuna IA esterna o azione automatica. Memoria di sessione. Ripristino dal commit 85a5796. Collaudo utente aperto. Restano guida, audio, mobilità PNG, salvataggi e separazione comandi P1.

🚀 1.1.2 pubblicata · f664f28 · [Pages PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52286833340). Chrome desktop online PASS avvio e invito al parco con Sofia, risposta pertinente con mappa e altalena. In attesa di prova utente. Prossimo intervento P1 BUG-003.

### 28/12/2026 · P1 · 1.1.3 · BUG-004 / DT-041 / DT-016 / DT-017

🔴 FAIL 1.1.2 su iPhone, riprodotto in Node. Il saluto ammetteva solo alcuni nomi e l’invito richiedeva una meta. Ora la presentazione riceve un saluto senza memorizzare il nome nel contesto. L’invito generico chiede la destinazione e accetta una risposta breve. Il PNG non segue ancora a piedi. Auto al 49% delle dimensioni originarie, partenza laterale e guida libera entro il margine di sicurezza dell’asfalto.

🟢 [PASS Node e Playwright Chromium](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52296951568) su d988548. Chat touch con pseudonimi, negazioni e inviti, regressione ambienti, joystick simulato con puntatore e tastiera. Separazione geometrica di due ingombri su segmenti e curve, senza traffico reale. Ripristino 2f284a1. 👤 Da confermare su iPhone. Prossimo P1 BUG-003.

🚀 1.1.3 a123336 pubblicata. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52297341787). Attesa conferma utente.


### 1.1.4 · P1 · 28/12/2026 · BUG-003, DT-042 e DT-043

🟢 [PASS Node e Playwright Chromium touch 390×844](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52300440488) su c2b19cd. Regressione ambienti, guida e chat, invito vicino e lontano, discesa, passo di seguito e arresto, ordine tronchi/avatar/chiome. ⚪ Da verificare su iPhone reale in F1 nei due sensi, anche di notte, e agli angoli degli edifici. Il seguito base non calcola percorsi alternativi.


### 1.1.5 · 28/12/2026 · P1 · DT-042 e DT-043

1.1.4 iPhone 🟢 PASS utente per distanza, discesa e seguito. 🔴 FAIL alberi singoli e passaggio di riquadro. 1.1.5 🟢 [PASS Node e Chromium touch](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52302772295) su 4e4e9bf. Regressione, filtro nomi, cambio Sofia/Leo con tempo simulato, rientro senza attraversare edifici, posizione chiome in A1 e al bordo, ordine dei livelli. 👤 Da confermare su iPhone.

🚀 1.1.5 · [Deploy 015d640](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52302999372) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52303163500). 👤 In attesa del collaudo utente.


### 1.1.6 · P1 · 28/12/2026 · DT-046 e DT-042

🟢 [PASS Node e Playwright Chromium touch 390×844](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52308276488) su cfab9fe. Regressione ambienti, guida, chat, pressione e rilascio con puntatore, Maiusc, ritorno a Salta, discesa su rettilinei, incroci e raccordi, attesa simulata e ripartenza, limiti 25/40/55. ⚪ Da verificare su iPhone con joystick e acceleratore simultanei.

🚀 1.1.6 · [Deploy b564d3f](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52308456926) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52308631285). 👤 In attesa del collaudo utente.


### 1.1.7 · P1 · 28/12/2026 · DT-047 e DT-042

🟢 [PASS Node e Playwright Chromium touch 390×844](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52313415844) su 4569ef9. Attesa da incrocio, cambio di gesto, ripresa del seguito, disegno animazioni, parco e gioco con Mia, salita e discesa di Emma a veicolo fermo, posto occupato, regressione guida, ambienti e chat. 👤 Da confermare su iPhone la resa visiva.

🚀 1.1.7 · [Deploy 0112921](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52313727633) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52313907910). 👤 In attesa del collaudo utente.


### 1.1.8 · P1 · 28/12/2026 · DT-042, DT-047 e DT-048

1.1.7 🟢 PASS utente generale con eccezione 🔴 BUG-008 Mia. 1.1.8 primi due tentativi interrotti per helper perso al reload e selettore ambiguo nel test, corretti con tocchi nel menu. 🟢 [PASS Node e Playwright Chromium touch 390×844](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52323060420) su d1435ad. Invito Mia alla partenza e da auto, rientro al parco, prossimità dei quattro amici, itinerari simulati di andata e ritorno per sei personaggi su tre mete, ingresso e lavoro nelle due sedi, regressione guida, ambienti e chat. 👤 Da confermare su iPhone.

🚀 1.1.8 · [Deploy e0433a3](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52323381933) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52323565892). 👤 In attesa del collaudo utente.


### 1.1.9 · P1 · 28/12/2026 · BUG-009

1.1.8 🔴 FAIL utente iPhone, accompagnatore in piedi sull’acqua. 1.1.9 🟢 [PASS Node e Playwright Chromium touch 390×844](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52328513726) su 759c021. Ingresso e uscita in seguito per i quattro amici, verifica pixel di testa e gambe nascoste per avatar e sei personaggi, surf e regressione generale.

🚀 1.1.9 · [Deploy a32c4ca](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52328743527) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52328958907).

🟢 PASS utente · 28/12/2026 · Nuoto e ritorno a riva alla Baia delle stelle. BUG-009 chiuso nella 1.1.9.


### 1.2.0 · P1 · 28/12/2026 · DT-030/037 e DT-045

🟢 [PASS Node e Playwright Chromium](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52331080752) su e296720. Regresso iniziale per parametro duplicato, vecchio test Dormi adattato alla luce locale, attesa di precedenza separata dal blocco e posizioni di prova inizializzate. Cambio data, ora legale italiana, fuso New York, pageshow, variazione stagionale, comandi Luci, pedone, accelerazione, simulazione 80 s, due arrivi simultanei, regressione guida, ambienti, nuoto, chat e routine. 👤 Da confermare fluidità e leggibilità su iPhone. Prove circoscritte, non esaustive.

🚀 1.2.0 · [Deploy e8e4591](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52331367414) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52331533545). 👤 In attesa del collaudo utente.


### 1.2.1 · P1 · 28/12/2026 · DT-045 · BUG-010

1.2.0 🔴 FAIL utente, inversione istantanea nella stessa corsia. Prima prova 1.2.1 fallita per arretramento anche del secondo veicolo, corretto. 🟢 [PASS Node e Chromium](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52332728634) su f45f19f. Spostamento per fotogramma, orientamento, attesa, ripartenza, due veicoli in coda, continuità angolare, precedenze e regressione generale. 👤 Da confermare su iPhone.

🚀 1.2.1 · [Deploy 5910482](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52333079165) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52333301722). 👤 In attesa del collaudo utente.


### 1.2.2 · P1 · 28/12/2026 · DT-045 · BUG-011

1.2.1 riscontro utente positivo sulla prima retromarcia, seconda auto ferma. 1.2.2 primo test di precedenza fallito per corsia residua, ripristinata nella preparazione del test. 🟢 [PASS Node e Chromium](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52335142217) su 768075b. Coda, sorpasso e rientro, inversione, raccordo delle due corsie sugli otto orientamenti, regressione generale. Simulazione separata semplificata C3 con due veicoli, coda e doppia inversione, distanza minima 54 unità. 👤 Da confermare su iPhone.

🚀 1.2.2 · [Deploy 1bb75e3](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52335406325) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52335617580). 👤 In attesa del collaudo utente.


### 1.2.3 · P1 · 28/12/2026 · DT-045 · BUG-012

1.2.2 🟢 PASS utente sulle manovre, 🔴 FAIL se il giocatore si riavvicina. 1.2.3 primi due collaudi interrotti per rientro di Elio al supermercato. Corretto il caso del taxi in allontanamento. 🟢 [PASS Node e Chromium](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52346418888) su 1ea377d. Due ulteriori retromarce con blocchi di 10 s simulati, ripartenza, sorpasso interrotto, pedoni e regressione generale. 👤 Da confermare su iPhone.

🚀 1.2.3 · [Deploy c36cbbb](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52347234005) riuscito. [Regressione Chromium online PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52347454368). 👤 In attesa del collaudo utente.

### 1.2.4 · P1 · 28/12/2026 · DT-049/050/053

🟢 [PASS Node e Playwright Chromium touch 390×844](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52360777389) commit 0f02705. Geometria 15.746 campioni e 592 alberi; raccordi nei due sensi, ambienti, scuola, traffico, dialoghi DT-041 e BUG-004. Nuovi test: filtro vicino/lontano, chiusura dialogo dopo cambio ambiente, nessuna chat remota, dialoghi con Lino e rifiuto di seguirlo/trasportarlo, gioco pubblico e interruzione, Nora in Polizia ed Elio al supermercato/fuori turno, chat con solo passeggero; test risposte Node e protezione dati. Il Chromium locale non è installato integralmente; verifica browser eseguita sul runner CI. ⚪ Ascolto non eseguito; 👤 iPhone reale e distanza vocale da confermare.

🚀 1.2.4 pubblicata · [PR #2](https://github.com/zuzzurellone76/DreamTown-RP/pull/2) · merge 5d48d8c · [GitHub Pages PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52361273071). Chrome desktop online: titolo/versione, avvio, filtro iniziale (solo Sofia) e risposta al saluto verificati. Collaudo iPhone reale in attesa; nessuna regressione online completa dichiarata.


### 29/12/2026 · 1.2.4 · riscontro utente
🟢 PASS generale utente («In generale va bene»); screenshot iPhone Baia delle stelle B5, avatar in acqua e pulsante Salta ancora presente. Richiesta modifica contestuale Nuota/Schizza (DT-065), ampliamento dialoghi dei lavoratori e giochi condivisi sulla spiaggia. Nessuna attestazione di singoli test ulteriori o verifica specifica della distanza vocale; nuova implementazione non avviata.

### 1.2.5 · Candidata P1 · 29/12/2026
- 🟢 PASS locale Node: geometria stradale e raccordi (15.746 campioni, 592 alberi), dialoghi minori e professionali ampliati.
- ⚪ NON ESEGUITO locale Chromium: il binario del browser non è installato nella directory attesa. Usare il workflow GitHub Actions sul branch di sviluppo per collaudo touch, spiaggia, regressione generale; in attesa di esito.
- ⚪ NON ESEGUITO collaudo iPhone reale, ascolto effetti e controllo visivo della nuova versione.

- 🟢 PASS CI [52439694480](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52439694480): Node e suite mirata DT-065/055/053.
- 🔴 FAIL CI stessa esecuzione: regressione generale, percorso del lavoratore Elio verso il parco bloccato; gli ambienti, scuola, raccordi e le prime prove precedenti risultano passati. BUG-013, deploy sospeso; correzione in verifica.

### 1.2.5 · Collaudo conclusivo · 29/12/2026
- 🟢 PASS [GitHub Actions 52440119363](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52440119363), codice collaudato ec9375388f5d482fa75505ad7f988b87aaf7f526: Node geometria e dialoghi; Playwright Chromium touch 390×844, nuove attività e comandi contestuali; test del pedone con veicolo fermo e intera regressione p0_browser.py (ambienti, scuola, traffico, avatar, chat, routine, inventario, movimento). Esito complessivo success. Correzione BUG-013 verificata.
- 🟢 PASS aggiuntivo locale: modello JS completo, 10 semi deterministici, tutti e sei i personaggi svolgono e completano tre itinerari di andata/ritorno senza collisione edificio. Non sostituisce Chromium.
- 👤 Collaudo utente iPhone reale e ascolto effetti ancora da eseguire.

- 🟢 PASS deploy [GitHub Pages 52440421510](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52440421510) build, deploy e report; Chrome online: titolo/versione 1.2.5, navigazione Mappa → Spiaggia B5, Salta sulla sabbia, Nuota e Schizza in acqua, feedback al tap Schizza verificati. Non è un collaudo completo su dispositivo iPhone.


### 1.2.5 · Riscontro utente · 29/12/2026
🟢 PASS generale comunicato dall'utente. Nuova richiesta migliorativa: accompagnatori reattivi durante seguito e sosta, con schizzi, surf e gesti contestuali (DT-049/042/047). Non è un FAIL della versione né una conferma di prove singole non documentate; nuove verifiche da effettuare dopo implementazione.

### 1.2.6 · Candidata P1
- 🟢 PASS locale Node: geometria 15.746 campioni e 592 alberi; dialoghi; nuovo test modello completo per quattro amici, spruzzi, evitamento, surf, riva, marciapiede, parco/prato/bosco, interruzione, passeggero e inventario invariato.
- ⚪ NON ESEGUITO locale Chromium: binario non presente nell'ambiente. Suite touch 390×844, spiaggia e regressione completa affidate al workflow GitHub Actions sul branch develop/p1-126.
- 👤 Collaudo iPhone reale e ascolto del fischio da svolgere.

### 1.2.6 · Collaudo automatico conclusivo · 29/12/2026
🟢 PASS [GitHub Actions 52494443672](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52494443672), codice 4f5dbc932835bd5d580a3d4a9d18cb0daa9185dd: Node geometria, dialoghi, modello accompagnatori; Chromium touch 390×844, spiaggia, reazioni reali ai comandi, due tavole distinte, rientro, attività contestuali e marciapiede, interruzione e auto; intera regressione p0_browser.py PASS. Prova locale aggiuntiva JS: ingresso/uscita della baia sui quattro lati, surf e distanza. iPhone reale e ascolto del fischio non verificati.

### Verifica pubblicazione 1.2.6 – 29/12/2026
- 🟢 PASS – [GitHub Pages](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52494755040), deploy completato.
- 🟢 PASS – gioco online in Chrome: avvio, versione 1.2.6, apertura chat con Sofia, comando Seguimi e conferma.
- ⚪ NON ESEGUITO – prova fisica iPhone e ascolto del fischiettio; in attesa di collaudo utente. Gli effetti contestuali sono verificati nei test automatici, non singolarmente nella prova online.

### 1.2.6 · Collaudo utente iPhone 29/12/2026
🟢 PASS utente per tutte le altre attività e reazioni contestuali. 🔴 FAIL grafica surf (quattro braccia), occlusione/prospettiva tra avatar e altri PNG; richiesta di seguito anche in interno. Screenshot forniti: avatar e Leo a B5 e sovrapposizione a F5. BUG-014/015 e DT-042/049 aperti per la patch 1.2.7; non dichiarato PASS totale né ascolto verificato separatamente.

### 1.2.7 · 29/12/2026 · Collaudo automatico
- 🟢 PASS – Node: geometria strade, dialoghi, accompagnatori e percorsi in tutti i 16 interni, collisioni, chat, rientro e separazione.
- 🟢 PASS – Chromium touch: spiaggia, reazioni accompagnatori, nuove verifiche BUG-014 (due braccia in pose diverse, giocatore e amico), BUG-015 (ordine effettivo di disegno nelle due direzioni in interno ed esterno), DT-042/049 (porta, movimento, chat, attesa, seconda entrata, uscita e rientro autonomo).
- 🔴 Prima candidata: [CI 52504146970](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52504146970) FAIL in regressione routine lavoratori, perché il campo room dei lavoratori indicava la sede e non la posizione attuale. Distinto il caso e aggiunta prova specifica.
- 🟢 PASS – [CI definitiva 52504322944](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52504322944), tutte le 18 fasi del job riuscite, regressione generale completa e nessun errore JS rilevato dai test. Code commit 7f589da1c0e7852e89f8e604c614f8aaf6ea414f.
- ⚪ NON ESEGUITO – prova fisica iPhone; da verificare visivamente il nuovo surf e le sovrapposizioni e provare un ingresso/uscita con amico.

### 1.2.7 · Verifica online 29/12/2026
🟢 PASS – [GitHub Pages](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52504712749), versione 1.2.7 e avvio in Chrome, chat «Seguimi» con Sofia, conferma «Ti seguo, anche negli edifici!», ingresso nella villa e chat Sofia con «Aspetta qui» in interno. ⚪ NON ESEGUITO online separatamente: verifica visiva surf/prospettiva e uscita (verificate nella CI); collaudo fisico iPhone in attesa.

### 29/12/2026 · DT-014 · 1.3.0 candidata
🟢 PASS locale Node: 25.904 campioni geometrici dell'asfalto, 3 raccordi nuovi, vecchi confini e nuovi incroci; guida bidirezionale, passeggero, tutti gli alberi fuori dalla carreggiata, 100 lotti e 80 lotti boschivi; suite dialoghi, accompagnatori e 16 interni superate. ⚪ Chromium locale non eseguito: eseguibile mancante nell'ambiente. 🟢 PASS Chromium su runner GitHub Actions: suite spiaggia, accompagnatori, interni, raster canvas, 100 lotti/16 posizioni, atlante e nuovi accessi, raccordi da tastiera e discesa, scuola, regressione generale, dialoghi, BUG-004, chat e protezione minori. Viewport touch 390×844, cambi di viewport 320×568, 844×390 e 1280×720. Nessuna misurazione FPS su dispositivo reale. Safari/iPhone reale, ascolto e verifica utente non eseguiti.

🟢 [Collaudo automatico GitHub Actions](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52516232145) completato con successo sulla candidata `504d93c9fd0e63284b25608d56a261a542679f26`: codice e test immutati nel successivo aggiornamento documentale. Collaudo utente non ancora eseguito; deploy da verificare.

### 29/12/2026 · DT-014 · pubblicazione 1.3.0 e patch grafica 1.3.1
🚀 1.3.0 pubblicata (merge `72a7f4b9176ce0c876acc39fdefc280cf127d4fb`, [deploy Pages PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52516562264)). Verifica online in Chrome: avvio, titolo, atlante 100 lotti e accesso J10 con raccordo A1 funzionanti. Nel controllo visivo rilevate quattro etichette duplicate sovrapposte ai codici dei lotti. La candidata 1.3.1 elimina queste scritte ridondanti, mantenendo la legenda dei tre raccordi. Nessun cambiamento a mappa, traffico, collisioni o gioco. Regressione automatica della patch superata; collaudo utente iPhone e prestazioni su dispositivo reale non eseguiti.

🟢 [1.3.1: PASS completo Node e Chromium](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52516957663) sul commit `347029025db4dcfcebe625484c1843d5910f262f`: raster, geometria, 100 lotti, 16 edifici, atlante, raccordi da tastiera, touch, spiaggia, interni, accompagnatori, chat e regressione. Deploy da verificare. Ripristino: 1.3.0 `72a7f4b9176ce0c876acc39fdefc280cf127d4fb`; 1.2.7 `822a4ad64e6e18f2d3efd944167bd8982e30e843`.

### 29/12/2026 · DT-014 · pubblicazione definitiva 1.3.1
🚀 Pubblicata su main, merge `9c74186a3cf671d0e8f38d890af574df85b2c3e3`, [deploy GitHub Pages PASS](https://github.com/zuzzurellone76/DreamTown-RP/actions/runs/52517258767). Verifica Chrome desktop online: titolo e avvio 1.3.1, apertura menu Mappa, 100 lotti, 16 pulsanti edificio, nuovi accessi e legenda J2↔A2, C10↔C1, J10↔A1; controllo visivo della correzione delle sovrapposizioni delle etichette superato. [Gioco](https://zuzzurellone76.github.io/DreamTown-RP/?v=1.3.1). 👤 Collaudo utente mirato ancora aperto: guida sui tre raccordi nei due sensi, esplorazione nuovo bosco, fluidità su iPhone reale (FPS non misurati), attività e accompagnatori. Prossimo sviluppo DT-068 secondo roadmap P1. Nessuna spesa, multiplayer invariato.

### 29/12/2026 · DT-014 PASS utente e ampliamenti DT-068/069/040/033

🟢 PASS utente DT-014 riferito alla 1.3.1, screenshot del 29/12/2026 con atlante 10×10 e 100 lotti visibili in ambiente iPhone. Collaudo generale accettato; singole manovre e FPS non misurati.

Criteri da collaudare: tap e mouse sul punto/lotto (incluse variazioni viewport e bordo), percorso del giocatore visibile senza salti, interruzione, ostacoli e auto, continuità raster e geometrica delle curve, corsie, traffico e PNG, titolarità e accesso delle residenze, fattorie raggiungibili lontane dal centro, conservazione dei lotti/16 edifici, regressione mobile. Per acquisto e trasloco: saldo, proprietà, doppio acquisto impossibile, annulla, salvataggi e migrazione. Nessun nuovo codice sviluppato né test eseguito in questo aggiornamento documentale.


### 29/12/2026 · DT-068 P1 · 1.3.2 · 8f71d33
- 🟢 PASS Node locale, geometria (25.904 campioni), dialoghi, accompagnatori, interni, tests/dt068.cjs. Percorsi ai 16 ingressi, aggiramento della baia, destinazione in acqua rifiutata, bordo, interruzione, auto su quattro tragitti, attesa e ripresa con ostacolo controllato per pedone e passeggero. Posizioni simulate.
- 🟢 PASS Playwright locale Chromium 131.0.6778.0, tests/dt068.py. Tocco su atlante 390×844 e 844×390, mouse 1280×720, destinazione scalata, interruzione con freccia e joystick, arrivo da clic sul mondo. PASS spiaggia, interni, accompagnatori dopo correzione del test sulla sabbia.
- 🔴 Due FAIL della prova di discesa temporizzata con traffico casuale. PASS alla ripetizione del blocco a strada libera con successivo ripristino del traffico, comprese le prove specifiche di traffico. Vedi BUGS.md.
- ⚪ Safari su iPhone fisico, ascolto ed esito utente non verificati. Nessun esito GitHub Actions attribuito ai test locali.
- 🟢 PASS finale integrale tests/p0_browser.py su Chromium locale dopo separazione delle prove. Raster, raccordi, scuola, 16 edifici, comandi, inventario, traffico, dialoghi, sicurezza minori e lavoro.

🚀 29/12/2026 · DT-068 P1 · 1.3.2 pubblicata su main e58bb9f. Chrome online PASS avvio, versione e apertura atlante 10×10 con invito al tocco. Percorsi testati localmente. Collaudo iPhone e utente aperto. Priorità successiva PET.


### 29/12/2026 · DT-068 · BUG-016 · 1.3.3 · 79dcb66
1.3.2 riscontro utente positivo sulla navigazione, FAIL pulsanti con screenshot iPhone.
🟢 PASS Node locale DT-068, geometria, dialoghi, accompagnatori e interni. PASS regressione completa p0_browser.py Chromium 131, inclusi raccordi, tastiera, 16 edifici, attività, traffico e chat. Le prove del bosco e del parco verificano ora la destinazione impostata.
🟢 PASS blocco pulsanti di tests/dt068.py isolato, Playwright Chromium touch 390×844, traffico rimosso per la prova. Tutti i 25 comandi attivati via DOM senza cambio immediato di coordinate. Tocco su Scuola e arrivo, partenza dall’interno verso Spiaggia con uscita e annullamento, Bosco J2 in auto con passeggero fino a destinazione.
🟡 PARZIALE esecuzione combinata di tests/dt068.py (timeout, blocco pulsanti verificato separatamente). Safari iPhone e conferma utente della patch da eseguire.
🟢 PASS ripetizione integrale tests/dt068.py sulla candidata definitiva, inclusi atlante in tre formati, mouse, touch, joystick e tutti i controlli dei pulsanti. Supera il precedente esito parziale.
🚀 29/12/2026 · 1.3.3 pubblicata c0ed083. Chrome online sulla pagina principale conferma 1.3.3 e apertura Mappa con Scuola. Verifica online del tragitto parziale per timeout del browser. PASS locale Chromium, collaudo utente aperto.


### 29/12/2026 · DT-068 · 1.3.3 · BUG-016
🟢 PASS generale utente su iPhone («Tutto pass»). BUG-016 chiuso. Le due schermate mostrano una nuova esigenza di educazione stradale nella navigazione automatica. Il PASS riguarda la versione attuale e non certifica le nuove regole di percorso.

⚪ Nuove prove di corsia, fluidità e attraversamento sulle strisce da eseguire dopo sviluppo.


### 29/12/2026 · 1.3.4 · f50c428
🟢 PASS Node locale. 625 combinazioni pedonali per disponibilità del percorso e 625 in auto con campioni sull’asfalto, quattro orientamenti a B3, 25.904 campioni geometrici, dialoghi, accompagnatori e interni. Prove aggiuntive locali con arresto e ripresa per entrambe le svolte e 12 partenze a piedi con traffico simulato a B3.
🟢 PASS Playwright e Chromium 131 locale. dt068.py con touch 390×844, 844×390 e mouse 1280×720, joystick, 25 pulsanti, Scuola, uscita e auto con passeggero. B3 con taxi controllato e tempo simulato, corsia, rallentamento in curva, attesa, attraversamento e compagno. Primo tentativo B3 fallito per vicinanza al marciapiede, corretto e ripetuto. Regressione p0_browser.py, p1_beach.py, p1_companion.py e p1_interiors.py superata.
⚪ Non eseguiti su iPhone fisico, FPS e ascolto. Il collaudo non copre tutte le combinazioni di traffico e partenza da posizioni manuali.


🚀 29/12/2026 · DT-068 · 1.3.4 pubblicata su main 50cef48. 🟢 PASS avvio online su Chrome, versione 1.3.4 confermata nel titolo e nel gioco dopo ricarica. Collaudo utente iPhone aperto. Prossimo gruppo PET.

### 29/12/2026 · DT-068 · 1.3.5

1.3.4 utente positivo salvo coda C3. Riprodotto distacco sotto 60 prima della correzione. 1.3.5 🟢 PASS Node (7 suite, incluse queue.cjs con quattro direzioni a 25/60/120 Hz, arresto, ripartenza e corsia opposta). 🟢 PASS Chromium 131 Playwright, DT-068, P0, spiaggia, accompagnatori e interni. C3 390×844 con taxi a 92, velocità rilevata 92,09–93,47 nei 35 campioni sul rettilineo e rallentamento alla svolta. Dispositivo iPhone reale da verificare.

🚀 29/12/2026 · 1.3.5 su main 7d8e003. 🟢 PASS avvio Chrome su GitHub Pages, versione confermata nel titolo e nel gioco. 👤 Conferma iPhone aperta.

### 29/12/2026 · DT-068 · 1.3.6

🟢 PASS utente 1.3.5 per accodamento. 1.3.6 🟢 PASS 8 suite Node incluse 22 partenze, continuità, interruzione e prenotazione. Chromium 131 Playwright, touch 390×844 da entrambi i lati, salita con Leo e discesa, P0, DT-068 e P1 spiaggia, accompagnatori e interni. Prova fisica iPhone aperta.

🚀 29/12/2026 · 1.3.6 su main 3a50958. 🟢 PASS avvio Chrome su GitHub Pages, versione confermata nel titolo e nel gioco. 👤 Conferma iPhone aperta.

### 29/12/2026 · PET 1 · 1.4.0

🟢 PASS utente 1.3.6 salita in auto. 1.4.0 🟢 PASS 8 suite Node e 7 Playwright Chromium 131 incluse regressione P0, DT-068, boarding, P1 spiaggia/accompagnatori/interni e tests/pets.py a 390×844 touch. Verificati percorso avviato, nome non valido, interruzione, tre adozioni, quarta bloccata, cambio, saldo e zaino invariati, riapertura, congedo e dati corrotti preservati. La 1.3.6 non aveva dati pet persistenti da migrare. Prova fisica iPhone aperta.

🚀 29/12/2026 · 1.4.0 su main 6a38789. 🟢 PASS Chrome su GitHub Pages, avvio e menu Animali 0/3 con Vai a Cuccioli. 👤 Conferma iPhone aperta.

### 29/12/2026 · PET · 1.5.0

🟢 PASS utente 1.4.0. 1.5.0 🟢 PASS 9 suite Node e 8 Playwright Chromium 131 incluse regressione P0, DT-068, boarding, P1 spiaggia/accompagnatori/interni, PET adozioni e petplay.py a 390×844 touch. Verificati migrazione v1, due cani distinti, riapertura, comandi libertà/richiamo/braccio, riporto touch, pappagallo su richiesta e autonomo, ritorno. Simulazioni Node senza traffico per le sei specie da Cuccioli al posto in villa e per tartaruga da 25 punti. Prova fisica iPhone aperta.

🚀 29/12/2026 · 1.5.0 su main b309cb1. 🟢 PASS Chrome su GitHub Pages, avvio e menu Animali. 👤 Conferma iPhone aperta.

### 30/12/2026 · PET · 1.6.0

1.6.0 🟢 PASS 10 suite Node e 9 Playwright Chromium 131 incluse regressione P0, DT-068, boarding, P1 spiaggia/accompagnatori/interni e PET. Villa con 3 animali, percorsi tra mobili, selezione touch 390×844 e cambio da menu. Acquisto pallina presso Cuccioli e frisbee al supermercato, saldo, annullamento, interruzione, monete insufficienti, duplicati tra negozi, zaino, riapertura, recupero v1/v2, lancio e riporto. Prova fisica iPhone aperta.

🚀 30/12/2026 · 1.6.0 su main b805893. 🟢 PASS Chrome su GitHub Pages, avvio e menu Animali con istruzioni Villa moderna. 👤 Conferma iPhone aperta.

### 30/12/2026 · 1.7.0

🟢 PASS utente 1.6.0. 🟢 PASS 1.7.0 su 10 suite Node e 10 Playwright Chromium (P0, tre P1, dt068, boarding, pets, petplay, pethome e shopping). Carrello misto, saldo insufficiente, selezione vuota e parziale, annullamento, percorso alla cassa, uscita da porta e mappa, persistenza giochi e regressione. Ripetuti shopping e P0 dopo il filtro articoli in pizzeria. ⚪ iPhone fisico da provare.

🚀 30/12/2026 · 1.7.0 su main b246637. 🟢 PASS Chrome su GitHub Pages, avvio.

🟢 30/12/2026 · PASS utente 1.7.0 · DT-031/067. Collaudo acquisti concluso per carrello, scelta alla cassa e promemoria del commesso. Dispositivo non specificato nella conferma.

### 30/12/2026 · 1.8.0

🟢 PASS 1.8.0 su 10 suite Node e 11 Playwright Chromium (P0, tre P1, dt068, boarding, pets, petplay, pethome, shopping e petcare). Touch 390×844, salvataggi precedenti, bisogni individuali, cure animate e interrotte, villa, recupero, felicità dopo riporto, pausa simulata tramite document.hidden, riapertura, protezione dati errati. ⚪ iPhone fisico da provare.

🚀 30/12/2026 · 1.8.0 su main 3cbb814. 🟢 PASS Chrome su GitHub Pages, avvio. 👤 Conferma iPhone aperta.

### 30/12/2026 · 1.9.0

🟢 PASS 1.9.0 su 10 suite Node e 12 Playwright Chromium (P0, tre P1, dt068, boarding, pets, petplay, pethome, shopping, petcare, petwalk). Touch 390×844, verifica visiva criceto al parco, profondità e lato, arresto, cura, riporto lungo ripetuto e in movimento, chiusura differita, esplorazione libera, attesa a riva e ricongiungimento, volo tra appoggi, coccole e turni con amico. Iniziale FAIL P0 alla salita di Mia, riposizionamento di test ora azzera anche il compagno animale, regressione ripetuta con successo. ⚪ iPhone fisico da provare.

🚀 30/12/2026 · 1.9.0 su main 0832494. 🟢 PASS Chrome su GitHub Pages, avvio. 👤 Conferma iPhone aperta.

### 30/12/2026 · 1.9.1

🟢 PASS utente 1.9.0 salvo chiome. 🟢 PASS 1.9.1 su 10 suite Node e 13 Playwright Chromium. Nuovo test canopy.py per villa, tetto, bosco J3, volo, sosta alta e al suolo, criceto. Verifica visiva villa e bosco a 390×844. Ripetuti canopy, petwalk e P0 dopo il ritocco delle pause spontanee. 

🚀 30/12/2026 · 1.9.1 su main f1d7d4e. 🟢 PASS Chrome su GitHub Pages, avvio.

🟢 PASS utente 1.9.1 · DT-071. Confermata la correzione del volo e delle soste del pappagallo sulle chiome. Anomalia chiusa.

### 30/12/2026 · 1.10.0

🟢 PASS 10 suite Node e 14 Playwright Chromium, incluse regressione P0, movimento e traffico, interni, acquisti, accompagnatori, spiaggia, pet e chiome. tests/academy.py su viewport mobile verifica interruzione, premi, memoria con errore e recupero, Coppa, progressi individuali cane e tartaruga, crescita, sete, migrazione e protezione dati non validi. ⚪ Non eseguito su iPhone fisico.

🚀 30/12/2026 · 1.10.0 su main 510da3f. 🟢 PASS Chrome su GitHub Pages, avvio. 👤 Conferma iPhone aperta.

### 30/12/2026 · 1.10.1

🟢 PASS 10 suite Node e 15 Playwright Chromium incluse regressione P0, academy.py e learned.py. Verificati comandi bloccati a due stelle, sblocco a tre, progressi invariati, villa, otto pose distinte con centro fisso per specie. Esaminate visivamente le 48 pose. ⚪ Non eseguito su iPhone fisico.

🚀 1.10.1 · 67e1c2d · 🟢 PASS avvio online su Chrome. 🟢 PASS utente del 30/12/2026 · PET 5 completato (Cuccioli B3, Veterinario E1 e Pensione animali E2). Dispositivo non specificato nella conferma.

🟢 PASS utente 1.10.1 · Comandi imparati e rotazione sul posto. 30/12/2026.

### 30/12/2026 · 1.11.0

🟢 PASS 10 suite Node e 16 Playwright Chromium incluse regressione generale, academy.py, learned.py e nursery.py. Verificate sei specie, nomi, capienza, adulti, specie diverse, bisogni, annullamento, conflitto tra schede, riapertura con genitori, giocattoli e compagno. ⚪ Non eseguito su iPhone fisico.

🚀 1.11.0 · 93026d2 · 🟢 PASS avvio online su Chrome. 👤 Collaudo iPhone aperto.

### 30/12/2026 · 1.12.0

DT-072 · Iniziale FAIL del disegno in p1_interiors.py e della chat dopo adozione, corretti. 🟢 PASS finale 11 suite Node e 18 Playwright Chromium, incluse regressione generale, exchange.py, guestcheck.py e visitors.cjs. Controllati scelta, annullamento, controproposta, iniziativa PNG, rifiuto, minore, conflitto, riapertura, parentela, gioco, casa, seguito e chat visitatori, 28 itinerari a strade libere. Esaminate schermate di proposta e conferma a 390×844. ⚪ Non eseguito su iPhone fisico.

🚀 1.12.0 · 0b78b07 · 🟢 PASS avvio online su Chrome. 👤 Collaudo iPhone aperto.

🟢 PASS utente 1.12.0 · DT-072 adozioni e visitatori.

### 30/12/2026 · 1.12.1

DT-072 · Otto visitatori esterni simultanei anziché quattro, otto punti di partenza. Invariati residenti, nomi, ricambio e adozioni. 🟢 PASS 11 suite Node e 18 Chromium, inclusi 56 itinerari a strade libere. Durata simulata per visita 38–115 s, media 72 s senza interazioni.

🚀 1.12.1 · 4ef0575 · 🟢 PASS avvio online su Chrome. 👤 Collaudo iPhone aperto.

🟢 PASS utente 1.12.1 · Otto visitatori.

DT-072 · 30/12/2026 · Patch approvata pronta sul ramo dt-072-nomi-visitatori, commit 72521160d16d4ed55f13ff590d1fcf927844d921. Integrare nel prossimo sviluppo prima della regressione e del deploy. 57 nuovi nomi singoli, da 136 a 193. Restano 8 visitatori originali senza identità, sembianze o comportamenti associati. Emma già residente, Lara e Mina già presenti. Nessuna pubblicazione della patch ora. 🟢 PASS locale visitors.cjs, guestcheck.py ed exchange.py. Regressione generale da eseguire con la prossima versione.

DT-072 · Aggiornamento patch in attesa. Integrare il ramo dt-072-nomi-visitatori fino al commit 90cdfae4adacc6d067c60f9d8880a6307e3984e3 incluso alla prossima versione. Dieci nomi aggiuntivi da Mako Mermaids, totale 203. Rita ed Erik già presenti. 🟢 PASS locale visitors.cjs, guestcheck.py, exchange.py.

### 30/12/2026 · 1.13.0

🟢 PASS finale 11 suite Node e 19 Playwright Chromium, incluse regressione generale, 203 nomi distinti, visita interrotta e completa, scelta errata, pensione, ritiro, pet sitter, cure, riapertura, conflitto e saldo. Primo test petservices.py fallito perché specie diverse impedivano di raggiungere il controllo custodia nel nido. Ripetuto con due cani, PASS. Esaminate schermate visita 390×844. ⚪ Non eseguito su iPhone fisico.

🚀 1.13.0 · 4b8b847 · 🟢 PASS avvio online su Chrome. 👤 Collaudo iPhone aperto.

🟢 PASS utente 1.13.0 · Servizi PET 5. Richiesta separazione delle sedi.

### 30/12/2026 · 1.14.0

🟢 PASS finale 11 suite Node e 19 Playwright Chromium. Aggiornate prove per versione, 18 sedi, 78 lotti boschivi, 27 destinazioni e dipendenza tile del modello stradale. Test B3 taxi inizialmente FAIL poi PASS senza modifiche. Verificati 729 percorsi a piedi e 729 in auto, interni, ingresso/uscita, chat, menu Cuccioli, visita, pensione, ritiro dopo riapertura, pet sitter. Esaminate schermate 390×844. ⚪ Non eseguito su iPhone fisico.

🚀 1.14.0 · 3772e3a · 🟢 PASS avvio online su Chrome e mappa con le due nuove destinazioni. 👤 Collaudo iPhone aperto.


### 30/12/2026 · 1.14.1

🟢 PASS finale 11 suite Node e 20 Playwright Chromium 131. Adeguati gli assert su versione e ricetta, e il contesto isolato del test geometria dopo il primo FAIL per chatNames mancante. Ripetizione geometria PASS. tests/patch141.py verifica HUD a 320/375/390/430/1280, 6×4 abbinamenti, varianti, reso, pagamento misto, zaino, rifiuto, accordo parco, posto occupato, salita insieme e ad auto ferma, marciapiede, saluto e ricambio fuori campo. Regressione inclusi taxi B3, chat minori, adozioni e negozi. ⚪ iPhone fisico non verificato.

🚀 1.14.1 · 478f70b · 🟢 PASS avvio, titolo e versione in gioco su Chrome all’indirizzo principale GitHub Pages. Il link con parametro ?v=1.14.1 mostrava ancora 1.14.0 durante la verifica. 👤 Collaudo utente aperto.

🟢 PASS utente 1.14.1 · 30/12/2026 · BUG-017, BUG-018 e DT-073. Collaudo chiuso.


### 30/12/2026 · 1.15.0

🟢 PASS finale 11 suite Node e 22 Playwright Chromium 131. tests/avatar15.py e tests/looks15.py coprono creazione, 29 febbraio, identità, amicizia, bici, chiusura e riapertura, monete, inventario, arredi, bisogni, auto, dati corrotti, backup e ripristino, conflitto, reset selettivo e annullamento, 320 px, 36 anteprime, otto visitatori, pagamento interrotto e completato. Primo test del giorno non riuscito per etichetta non univoca, aggiunte etichette accessibili e ripetuto con esito positivo. Regressione inclusi PET v1–3, touch, tastiera, surf, negozi, chat, taxi e visitatori. Test con 200 monete aggiornati e fasi indipendenti isolate nel contesto di prova. ⚪ Safari iPhone fisico non eseguito. Backup consigliato prima di cancellare i dati del sito.

🚀 1.15.0 · d4ad112 · GitHub Pages completato. 🟢 PASS online Chrome su indirizzo principale dopo ricarica. Confermati versione, 200 monete, apertura editor, campi compleanno e comando Partita e backup. 👤 Collaudo iPhone aperto.


### 30/12/2026 · 1.15.1

🔴 FAIL utente 1.15.0 · BUG-019/020. 🟢 PASS finale 1.15.1 · 11 suite Node e 23 Playwright Chromium 131. tests/style151.py su touch 390×844 scuro verifica i cinque campioni e i pixel del volto, tre abiti, canottiera, quattro cappelli distinti e persistenza. Prima prova del braccio coperta dai capelli, ripetuta a capelli corti. Test petplay e pethome inizialmente falliti sul saldo, ripetuti con il solo archivio animali precedente isolato dalla partita automatica. PASS regressione incluse città, animali, negozi, chat, auto e backup. ⚪ Safari iPhone fisico da ricontrollare.

🚀 31/12/2026 · 1.15.1 · 1ad20df · GitHub Pages completato. 🟢 PASS online Chrome, versione in gioco e sei opzioni verificate in Avatar → Stile. 👤 Ricontrollo Safari iPhone aperto.

🟢 PASS utente · 31/12/2026 · 1.15.1 · Collaudo avatar concluso. Chiusi BUG-019 (colori) e BUG-020 (gonna). Confermati i nuovi capi e cappelli della patch DT-055.


### 31/12/2026 · 1.16.0

🟢 PASS automatico finale · 11 suite Node e 25 Playwright Chromium 131. tests/bedroom16.py a 320×568 con touch verifica accesso, anteprima, annullamento, salvataggio, ripresa, compatibilità, rifiuto indici errati, piano e interruzione, uscita su due livelli. Prima prova interrotta sul selettore Pareti, aggiunte etichette accessibili e ripetuta con successo. tests/profiles16.py verifica due profili, saldo, animali, arredi, relazioni, zaino, riapertura e reset isolato. Corretta attesa dei visitatori mentre l’editor è aperto. PASS regressione generale, backup, negozi, viabilità e animali. ⚪ Safari iPhone da provare.

🚀 1.16.0 · 0848434 · GitHub Pages completato. 🟢 PASS online Chrome per avvio, versione e pulsante I miei personaggi. Cameretta verificata in Chromium locale. 👤 Collaudo iPhone aperto.


### 31/12/2026 · 1.16.1

🟢 PASS finale 11 suite Node e 26 Playwright Chromium 131. doors161.py a 390×844, bedroom16.py a 320×568, prova a piedi, interazione touch, muro laterale, uscita automatica via salotto, arredi e uscite di Casa rosa e Casa sul mare. Controllo visivo della porta. Ripetuti accessi e interni dopo le ultime finiture. DT-068 🔴 FAIL iniziale curva con taxi B3 durante esecuzione parallela, 🟢 PASS in due ripetizioni isolate senza modificare il traffico. Causa non confermata. ⚪ Safari iPhone da provare.

🚀 1.16.1 · 65ad993 · GitHub Pages completato. 🟢 PASS online Chrome per versione, ingresso villa e indicazione porta sulla parete destra. 👤 Collaudo iPhone aperto.


### Abitazioni · 31/12/2026

🟢 PASS utente · 31/12/2026 · 1.16.1 · Approvato il nuovo accesso della Villa moderna. Collaudo chiuso.


### 31/12/2026 · 1.17.0

🟢 PASS finale per 11 suite Node e 27 Playwright Chromium, incluse le ripetizioni. Verificati 7 immobili, 8 residenti, 24 postazioni, vecchio salvataggio, rifiuto duplicati, ingressi e ripresa, porte, profili, avatar, visitatori, animali, acquisti e movimento. 31 destinazioni, 961 coppie a piedi e 961 in auto. Primo giro 🔴 FAIL durante modifiche al codice e aggiornamento conteggi, ripetute con successo le suite interessate. DT-068 taxi e patch141 disponibilità posto falliti al primo giro e passati in isolamento. ⚪ iPhone fisico da verificare.

🚀 1.17.0 · e258c6d · GitHub Pages completato. 🟢 PASS online Chrome per versione, mappa e registro delle sette case. 👤 Collaudo iPhone aperto.

### 31/12/2026 · Collaudo 1.17.0

🟢 PASS utente per DreamTown 1.17.0, residenze, proprietari e lotti. Collaudo chiuso. Dispositivo non specificato nel riscontro.


### 31/12/2026 · 1.18.0

🟢 PASS finale 11 suite Node e 28 Chromium Playwright incluse ripetizioni. mirror18.py touch 320×568, accesso da Usa e tocco diretto, arrivo e orientamento, bersagli, conferma, annullamento, profilo dopo ricarica, lavaggio interrotto e completato, modalità rapida. Dialoghi dei sei residenti adulti, visita, minore, filtro privacy e chat di Sofia con seguito. Regressione su interni, percorsi, profili, stile, animali e negozi. 🔴 Primo giro negativo per versione attesa precedente, temporizzazione di homes17 e canopy e caso taxi DT-068. 🟢 PASS dopo aggiornamento test e ripetizione del caso taxi anche con test originale. ⚪ Dispositivo iPhone fisico e valutazione visiva utente da effettuare.

🚀 1.18.0 · 2314819 · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Collaudo iPhone aperto.


### 31/12/2026 · 1.18.1

🟢 PASS utente 1.18.0 salvo BUG-021. Patch 1.18.1 · Verifica della frase completa in chat per Sofia e delle varianti «Dov’è?», «Dove è?» e «Vicino a cosa?» per i sei residenti adulti, con lotto e riferimento. 🟢 PASS Chromium touch mirror18, inclusi specchio, visitatori, minori e privacy. 🟢 PASS 11 suite Node. 🟢 PASS regressione generale p0_browser Chromium.

🚀 1.18.1 · c36b19c · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Resta verifica utente BUG-021.


🟢 31/12/2026 · PASS utente 1.18.1 · Confermata la correzione delle risposte a «Dov’è?» in DT-074. BUG-021 chiuso.


### 31/12/2026 · 1.19.0

Villa moderna · 🟢 PASS Chromium touch 320×568, bagno da salotto e cesto, privacy del seguito, salvataggi con e senza bagno, temperatura, uso dell’acqua, spugna, asciugatura, annulla, interruzione, modalità rapida, saldo, tutte le postazioni e uscita automatica. 390×844, verifica visiva e ritorno con cucciolo. Prima prova 🔴 FAIL per confronto esatto di coordinate decimali, ripetuta con tolleranza sotto 0,1. Primo giro generale 🔴 FAIL dopo avvio del percorso dal cesto, ora il test controlla e interrompe il percorso prima del frigorifero. 🟢 PASS regressione generale p0_browser, porte, cameretta, specchio, dialoghi, case, profili, movimento, animali, acquisti e 11 suite Node. ⚪ Dispositivo fisico da verificare. Patch141 🔴 FAIL sul secondo passeggero in parallelo e 🟢 PASS in isolamento senza modifiche. Totale 37 suite con esito finale positivo.

🚀 1.19.0 · ce79520 · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Collaudo bagno su iPhone aperto.


🟢 31/12/2026 · PASS utente 1.19.0 · Collaudo del bagno e della doccia interattiva della Villa moderna chiuso.


### 31/12/2026 · 1.20.0

🟢 PASS locale. 11 suite Node e 30 suite Playwright/Chromium, comprese regressione generale, profili, avatar, cameretta, specchio, bagno, acquisti, animali e accompagnatori. tests/wardrobe20.py a 320×568 verifica selezione alla cassa con fondi insufficienti, acquisto unico, anteprima, preferiti, ricarica, interruzione, conferma, rimozione e dati invalidi. 🟢 PASS aggiuntivo tocco diretto sull’armadio a 390×844. 👤 Da collaudare su iPhone reale.

🚀 1.20.0 · 5d34491 · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Collaudo armadio su iPhone aperto.

### 31/12/2026 · Riscontro 1.20.0

🟢 PASS utente 1.20.0 · Armadio della cameretta della Villa moderna confermato. Collaudo armadio chiuso. La richiesta sulla Boutique riguarda il realismo della futura esperienza di acquisto.


### 31/12/2026 · 1.21.0

🟢 PASS locale · 42 suite distinte (11 Node e 31 Chromium), inclusa regressione generale, porte, bagno, armadio, profili, mobilità, negozi e animali. Esecuzioni bloccate di guestcheck, shopping e doors161 riprese in sessioni separate. Nursery oltre 95 s, poi PASS isolato. Nuovo tests/bed21.py a 320×568 per tocco, energia, interruzione, sonno, salvataggi, errore di sequenza e riordino. Verifica visiva a 390×844, corretta altezza del disegno nel minigioco e ripetuto bed21 con esito positivo. 👤 Collaudo iPhone aperto.

🚀 1.21.0 · f7e61bc · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Collaudo letto su iPhone aperto.


### 31/12/2026 · 1.21.1

🟢 PASS utente 1.21.0 letto cameretta con segnalazione separata BUG-022. 🟢 PASS 1.21.1 locale · 11 suite Node e 10 Chromium (p0_browser, p1_interiors, homes17, avatar15, pethome, doors161, bedroom16, bed21, bath19, wardrobe20). Confermato visivamente salotto senza letto fisso. Attraversamento, assenza comando e collisione della cameretta verificati. Dopo timeout di bedroom16 e bed21, esecuzioni separate positive. Corretta anche la lettura anticipata di clientHeight nel test bed21 attendendo la comparsa del minigioco. 👤 Da verificare su iPhone.

🚀 1.21.1 · dca2896 · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Verifica utente BUG-022 aperta.


### 31/12/2026 · Villa moderna

🟢 PASS utente 1.21.1 · BUG-022 chiuso. Confermata la rimozione del letto fisso dal salotto della Villa moderna.


### 31/12/2026 · 1.22.0

🟢 PASS locale · 11 suite Node e 14 Chromium (p0_browser, kitchen22, shopping, p1_interiors, homes17, profiles16, avatar15, pethome, doors161, bedroom16, bed21, bath19, mirror18, wardrobe20). Alcune esecuzioni parallele in timeout, ripetizioni separate positive. Aggiornata regressione per l’apertura del frigo e l’arrivo alla postazione prima di uscire. Controllo touch a 320×568, preparazione interrotta e completa, recupero dopo ricarica, cassa, errori di salvataggio, convalida inventario. Controllo aggiuntivo delle sequenze delle altre quattro ricette con animazioni accelerate. 

🚀 1.22.0 · b1fa242 · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Collaudo cucina su iPhone aperto.


### 01/01/2027 · 1.23.0

🟢 PASS utente 1.22.0. Note integrate nella 1.23.0.
🟢 PASS Chromium 131 Playwright, test touch 320×568 kitchen22 e kitchen23. Ingresso, prelievo dal frigo, ritorno alla ciotola, interruzione, ricette, acquisto e salvataggio. Sequenze accelerate per dispensa, zaino, fornelli, forno e tavolo con ricarica e uscita automatica. Risolti e ricollaudati blocco sul bordo e pulsante fuori soglia (BUG-023).
🟢 PASS p0_browser e 11 script Node, spesa, armadio, letto, cameretta, porte, specchio, bagno, interni, residenze, avatar, profili e animali in casa. Alcuni processi Chromium in parallelo scaduti e ripetuti separatamente. ⚪ NON ESEGUITO su iPhone fisico.

🚀 1.23.0 · dfa0998 · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Collaudo cucina su iPhone aperto.

🟢 PASS utente · 01/01/2027 · 1.23.0 · Collaudo della cucina e sala da pranzo della Villa moderna completato.


### 01/01/2027 · 1.24.0

🟢 PASS Chromium 131 e Playwright touch 320×568 · table24 e dining24. Quattro coperti e tre ospiti simulati con animazioni accelerate. Prova touch con Sofia, vellutata e insalata, attesa dell’amica anche con menu riaperto, consumo simultaneo, sparecchiatura, lavaggio, asciugatura e riordino. Verificati interruzioni, ricarica delle stoviglie bagnate e migrazione del piatto 1.23.0.
🟢 PASS kitchen22, kitchen23, p0_browser, 11 script Node, shopping, doors161, bedroom16, bath19, p1_interiors, profiles16, pethome, wardrobe20. Corretta una stringa nel test kitchen23. Alcune esecuzioni parallele scadute e ripetute separatamente. ⚪ NON ESEGUITO su iPhone fisico.

🚀 1.24.0 · 67fd198 · GitHub Pages completato. 🟢 PASS avvio online Chrome, titolo e indicatore versione. 👤 Collaudo utente aperto.


### 01/01/2027 · 1.24.1

🔴 FAIL utente 1.24.0 · BUG-024, visitatrice Mina rimasta fuori dalla Villa e invito non compreso.
🟢 PASS 1.24.1 Playwright Chromium 158, touch 320×568. villa241.py riproduce il dialogo con Mina, ingresso, invito al tavolo, pasto, uscita, Aspetta qui e ingresso con solo Seguimi. Controllo accelerato del secondo visitatore in ritardo. PASS anche guestcheck, dining24 con Sofia, table24, kitchen23, p1_interiors, doors161, p0_browser e 11 script Node. ⚪ NON ESEGUITO su iPhone fisico.

🚀 1.24.1 · 0ec10c8 · GitHub Pages completato. 🟢 PASS avvio online Chrome e indicatore versione. 👤 BUG-024 in attesa di collaudo utente.


### 01/01/2027 · 1.24.2

1.24.1 · Luigi ha verificato Sofia nel salotto e al tavolo dopo invito. Resta aperto il collaudo dei visitatori esterni.

1.24.2 · Errore di sintassi iniziale corretto prima di ripetere la regressione. 🟢 PASS Chromium touch 320×568 kitchen242.py con Sofia, visitatore al seguito, altro visitatore in attesa, spostamento alla preparazione e al tavolo, invito dalla posizione corrente e ritorno in salotto. 👤 Da verificare su iPhone.

🟢 PASS 11 suite Node e regressione Chromium p0_browser, villa241, guestcheck, dining24, table24, p1_interiors, doors161, kitchen23, bath19, bedroom16.

🚀 1.24.2 · 29bd638 · GitHub Pages completato. 🟢 PASS avvio online Chrome e indicatore versione. 👤 Collaudo utente aperto.

🟢 PASS utente · 01/01/2027 · 1.24.2 · Conferma complessiva per gli amici in cucina e l’invito al tavolo. Dispositivo e singole prove non specificati nel riscontro.


### 01/01/2027 · 1.25.0

🟢 PASS recipes25.py · Playwright Chromium 158, touch 320×568. Lettura, richiesta libera e consenso in chat, domanda sconosciuta, preparazione creativa, varianti con giudizi distinti, due assaggi dello stesso ospite, esclusione autovoto, ricarica, rifiuto voto oltre cinque, pratica in pizzeria, terza preparazione, riconoscimento del frullato. Corretto il test per attendere il percorso al frigo. 🟢 PASS proposta spontanea, rifiuto e lettura nella cameretta. 👤 Resta verifica su iPhone.

🟢 PASS 11 suite Node e Chromium villa241, kitchen242, dining24, table24, kitchen23, kitchen22, bedroom16. 🔴 FAIL iniziale p0_browser sulla domanda relativa alla pizza. 🟢 PASS p0_browser completo e recipes25 dopo correzione.

🚀 1.25.0 · 847cbac · GitHub Pages completato. 🟢 PASS avvio online Chrome e indicatore versione. 👤 Collaudo utente aperto.

🟢 PASS utente · 02/01/2027 · 1.25.0 · Prima fase del ricettario evoluto completata. Conferma complessiva, senza dettagli sul dispositivo o sulle singole prove.


### 02/01/2027 · 1.26.0

DT-076 · 🔴 FAIL iniziali su destinazione Parco in chat e uscita dagli edifici. Corrette associazioni dei luoghi e variabile fuori contesto. 🟢 PASS riesecuzione degli 11 script Node e dei 10 test Playwright Chromium (city26, p0_browser, p1_interiors, villa241, doors161, bedroom16, kitchen242, dining24, table24, recipes25). Verificati percorsi e menu delle 42 stanze, tre accessi bloccati, salvataggio, cassa, passaggio con Sofia e navigazione esterna. Interazioni touch simulate, nessuna prova su iPhone fisico. 👤 Da provare su dispositivo.

🚀 1.26.0 · b6e917c · GitHub Pages completato. 🟢 PASS avvio online Chrome e indicatore versione. 👤 Collaudo utente aperto.

🟢 PASS utente · 02/01/2027 · 1.26.0 · DT-076 · Approvata la prima fase di uniformazione degli edifici. Dispositivo non specificato.


### 02/01/2027 · 1.27.0

DT-075 · 🔴 FAIL iniziale ingresso E3 corretto (vedi BUGS.md). 🟡 Chromium 131, timeout ricettario e prova Accademia incompleta. 🟢 PASS sul codice finale con Chromium 158, 11 prove Node e 11 script Playwright (academy27, city26, villa241, kitchen242, dining24, table24, p1_interiors, doors161, bedroom16, recipes25, p0_browser). Schermo touch simulato 320×568 per E3, cinque corsi, errori, interruzione, ripresa da salvataggio, accesso degustazione, uscita automatica, fonte preesistente, inventario, monete, tre preparazioni. Nessun iPhone fisico.

🚀 1.27.0 · c411be2 · GitHub Pages completato con 33d916a. 🟢 PASS avvio online Chrome e indicatore versione. 👤 Collaudo utente aperto. E3 attuale su un piano, evoluzione modulare DT-076 da integrare.


### 02/01/2027 · 1.27.1

🟢 PASS utente · 1.27.0 · Accademia E3 approvata. Richiesti pagamento e controllo accessi nella revisione successiva.

🟢 PASS · 1.27.1 · 11 script Node e 12 Playwright Chromium 158 (access271, academy27, city26, villa241, kitchen242, dining24, table24, p1_interiors, doors161, bedroom16, recipes25, p0_browser). Prima asserzione sul follower troppo rigida prima del cambio stanza, corretta per verificare l’attesa in reception. E3 touch simulato 320×568, saldo insufficiente, annullamento, pagamento unico, errore di salvataggio, ripetizioni, cambio corso, migrazione, blocco porte, banco, scale, uscita automatica. Nessun dispositivo iOS fisico.

🚀 1.27.1 · b14512e · GitHub Pages completato. 🟢 PASS avvio online Chrome e indicatore versione. 👤 Collaudo utente aperto.


### 02/01/2027 · 1.27.2

DT-041 / DT-075 · 11 script Node e 13 Playwright Chromium 158. 🟢 PASS desk272 touch 320×568, corsi, prezzo, rifiuto, conferma, ripetizione, privacy, distanza e saldo insufficiente. 🟢 PASS altri script salvo primo 🔴 FAIL bedroom16 su !near&&!objects[0][2], non riprodotto in due riesecuzioni isolate entrambe 🟢 PASS. Causa non determinata. Nessun dispositivo iOS fisico.
