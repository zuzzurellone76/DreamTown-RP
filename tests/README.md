# Collaudo DreamTown RP · P0 (1.1.1)

- `node tests/p0-road-geometry.cjs` — test geometrico del codice reale in Node, con modello semplificato Canvas. Non sostituisce Chromium.
- `python -m pip install playwright==1.51.0`
- `python -m playwright install chromium`
- `python tests/p0_browser.py` — regressione su Chromium via Playwright (touch simulato 390×844, tastiera, 16 ambienti, attività A2–A5, canvas e raccordi). Impostare `CHROMIUM_PATH` solo se si usa un browser già installato.
- Verificare su iPhone reale il gioco e i tre raccordi DT-014 in entrambi i sensi. Nessun test automatico sostituisce l'ascolto dei suoni o il collaudo utente.

Il workflow GitHub Actions è limitato al branch P0 e non contiene alcun deploy. Usa un runner standard del repository pubblico.

Per la 1.2.4: `node tests/p1-dialogue.cjs` controlla risposte contestuali, protezione del bambino e dati personali; `tests/p0_browser.py` include anche chat di prossimità, gioco pubblico e lavoratori. Workflow sul branch `develop/p1-124`. Non sostituisce collaudo su iPhone.

Per la 1.2.5: `python tests/p1_beach.py` verifica comandi touch contestuali, surf, schizzi, castello progressivo, interruzione, gioco con un amico, raccolta unica, inventario e dialoghi. Il workflow esegue entrambe le suite Chromium e le prove Node sul branch develop/p1-125.

1.2.6: `node tests/p1-companion.cjs` modello JS del codice reale per reazioni e seguito dei quattro amici; `python tests/p1_companion.py` prova Chromium touch, surf, spruzzi, riva, gesti, marciapiede, interruzione, passeggero. Workflow develop/p1-126 include anche tutte le prove precedenti.

1.2.7: `node tests/p1-interiors.cjs` prova i 16 interni (percorsi e collisioni, uscita e rientro autonomo). `python tests/p1_interiors.py` verifica comandi touch/porte, chat, rendering con due braccia e ordinamento dei piedi in entrambi i sensi. Workflow develop/p1-127.

1.3.0 DT-014: griglia 10×10, posizione invariata dei 16 edifici, raccordi prolungati e anello boschivo. Il workflow develop/dt-014-130 include i test geometrici, raster, tastiera, atlante e le regressioni precedenti.

1.3.1: eliminazione delle etichette duplicate nell’atlante, legenda dei raccordi invariata.
