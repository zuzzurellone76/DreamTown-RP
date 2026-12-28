# Anomalie

## BUG-001 · Alberi sulla strada · 27/12/2026

Segnalato durante A5. In prossimità delle facciate la posizione degli alberi invadeva la viabilità. Il centro della cella (235) comprendeva lo spazio della strada. Corretto in 1.0.0, centro dell’area verde a 180, con riposizionamento degli alberi e allineamento di porte, mappa e collisioni. Verifica automatica dei limiti e controllo visivo superati in locale. Verifica automatica ripetuta online con esito positivo. Da confermare su iPhone.

## BUG-002 · Bordo trasversale tra strade urbane e bosco · Aperto

27/12/2026 · 1.1.0 · iPhone · Gravità grafica, transito possibile. Avvicinandosi alla Villa moderna dal raccordo F6–A1 il bordo chiaro urbano attraversa l’asfalto diagonale. Le strade appaiono separate. L’utente conferma che l’auto passa. Atteso asfalto continuo con bordi solo esterni. DT-015 prevede controllo visivo e di transito anche sugli altri innesti. Nessuna correzione applicata.

## BUG-003 · PNG torna istantaneamente alla posizione iniziale · Aperto

28/12/2026 · Segnalazione utente: dopo un viaggio in auto con un PNG, alla discesa il personaggio ritorna immediatamente alla posizione originaria. Atteso: posizione di discesa conservata e successivo movimento coerente. Versione/dispositivo da confermare, riproduzione tecnica non ancora eseguita. Collegato a DT-042.

### BUG-003 · Approvazione 28/12/2026

Correzione autorizzata, priorità alta, ciclo P1. Anomalia ancora aperta; riproduzione e collaudo non eseguiti.
