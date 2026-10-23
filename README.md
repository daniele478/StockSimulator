# Simulatore Portafoglio Investimento - Azure Cloud

Un'applicazione per la gestione e simulazione di un portafoglio d'investimenti in tempo semi-reale, progettata e distribuita con un'architettura Serverless multi-tier e Infrastructure as Code (IaC). L'obiettivo del progetto è una soluzione end-to-end per la gestione di assets finanziari a livello scolastico, combinando logiche di finanza personale/aziendale con un'infrastruttura cloud scalabile, sicura, sviluppata nei limiti del free tier Azure.

# Architettura di Riferimento
[ Browser / Frontend (Azure Static Web Apps) ]
                        │
                     (HTTPS)
                        ▼
             [ Azure Functions HTTP Trigger ] 
                        │
                        ▼
     [ Azure Function: Logica + chiamate API al mercato ]
            │                                │
 (Lettura/Scrittura)                 (Chiamata API)
            ▼                                ▼
[ Azure Cosmos DB ] ◄── [ Azure Function Timer (Cron) ] ──► [ API Mercato Finanziario (Finnhub) ]

# Stack Tecnologico
- **Infrastructure as Code (IaC)**: Terraform (provider azure)
- **Compute (Serverless)**: Azure Functions (piano Consumption, Linux, runtime Python)
- **Database**: Azure Cosmos DB 
- **API & Routing**: Azure Functions HTTP Trigger
- **Frontend Hosting**: Azure Static Web Apps 
- **Integrazioni Esterne**: API di mercato finanziario gratuita (Finnhub)

# Limiti Noti
- **Dati Near Real-Time**: A causa delle restrizioni sui limiti di frequenza delle API di mercato gratuite, gli aggiornamenti dei prezzi vengono sincronizzati a intervalli di pochi minuti tramite un timer programmato.
- **Sicurezza**: Nessun segreto o chiave API è salvato all'interno del codice sorgente o tracciato da Git. Le chiavi (Finnhub key, stringhe di connessione) vengono iniettate tramite le variabili d'ambiente delle Funzioni Azure.
- **Demo Single-User**: Per semplicità di dimostrazione, il progetto prevede un singolo utente.

# Miglioramenti Futuri
- Autenticazione utente con Microsoft EntraID
- Ottimizzare le chiamate API mercato con caching, così da ridurre le chiamate esterne e i tempi per la risposte
- Estendere il modello dati per supportare più utenti e storico transazioni
- Implementare CI/CD con GitHub Actions, quindi automattizare build,test e deploy
