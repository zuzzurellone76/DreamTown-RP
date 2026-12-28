# Multiplayer · simulazione del 27/12/2026

Ipotesi storiche da verificare prima di ogni decisione. Nessuna spesa autorizzata. Solo traffico dei movimenti.

| Parametro | Valore | Unità | Ipotesi e limiti |
| --- | --- | --- | --- |
| Tempo giornaliero | 1 | ore | Una stanza con tutti i giocatori attivi. |
| Giorni di utilizzo | 30 | giorni al mese | Per più stanze sommare il traffico di ciascuna. |
| Frequenza | 5 | invii al secondo | Ogni giocatore invia la posizione a tutti gli altri. |
| Dimensione | 100 | byte per destinatario | Esclusi protocollo, chat, salvataggi e riconnessioni. |
| Quota Spark | 10 | GB al mese | Quota condivisa dal progetto. Il superamento può sospendere il servizio. |

GB mensili = N × (N − 1) × ore × 3600 × giorni × frequenza × byte / 10⁹. Quota utilizzata = GB mensili / quota mensile.

| Giocatori | GB al mese | Quota utilizzata | Confronto con Spark |
| --- | --- | --- | --- |
| 2 | 0,11 | 1,1% | Entro quota stimata |
| 5 | 1,08 | 10,8% | Entro quota stimata |
| 10 | 4,86 | 48,6% | Entro quota stimata |
| 15 | 11,34 | 113,4% | Oltre quota |
| 20 | 20,52 | 205,2% | Oltre quota |

| Voce | Riferimento | Dettaglio | Nota o fonte |
| --- | --- | --- | --- |
| Piano Spark | 0 € | 1 GB di archivio | 100 connessioni simultanee. Nessun piano a pagamento autorizzato. |
| Fonte | Google | Tariffe | https://firebase.google.com/pricing |
| Fonte | Google | Traffico | https://firebase.google.com/docs/database/usage/billing |
| Fonte | Google | Quote | https://firebase.google.com/docs/projects/billing/firebase-pricing-plans |

## P0 · 28/12/2026

Collaudo automatico in GitHub Actions sul repository pubblico: runner standard Ubuntu 24.04, nessun servizio a pagamento attivato, nessun deploy; utilizzo del runner standard gratuito per repository pubblici secondo [documentazione GitHub](https://docs.github.com/en/actions/concepts/billing-and-usage). Nessun costo esterno di gioco introdotto.
