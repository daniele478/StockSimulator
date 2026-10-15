# Simulatore Portafoglio Investimento - Azure Cloud

Un'applicazione cloud-native per la gestione e simulazione di un portafoglio d'investimenti in tempo reale, progettata e distribuita con un'architettura Serverless multi-tier e Infrastructure as Code (IaC). L'obiettivo del progetto è dimostrare una soluzione end-to-end per la gestione di assets finanziari, combinando logiche di finanza personale/aziendale con un'infrastruttura cloud scalabile, sicura ed efficiente, sviluppata nel rispetto delle best practice ed entro i limiti del free tier.

## Architettura di Riferimento
[ Browser / Frontend Statico (Azure Static Web Apps) ]
                        │
                     (HTTPS)
                        ▼
             [ Azure Functions HTTP Trigger ] 
                        │
                        ▼
     [ Azure Function: Logica di Trading + chiamate API mercato ]
            │                                │
 (Lettura/Scrittura)                 (Chiamata API)
            ▼                                ▼
[ Azure Cosmos DB ] ◄── [ Azure Function Timer (Cron) ] ──► [ API Mercato Finanziario (es. Finnhub) ]

## Stack Tecnologico
- **Infrastructure as Code (IaC)**: Terraform (provider azurerm)
- **Compute (Serverless)**: Azure Functions (piano Consumption, Linux, worker runtime Python)
- **Database**: Azure Cosmos DB (Core SQL API, modalità serverless)
- **API & Routing**: Azure Functions HTTP Trigger
- **Frontend Hosting**: Azure Static Web Apps (container `$web` di Storage Account)
- **Integrazioni Esterne**: API di mercato finanziario gratuita (Finnhub selezionata per 60 richieste/minuto free tier)

## Limiti Noti (per dimostrazione didattica)
- **Dati Near Real-Time**: A causa delle restrizioni sui limiti di frequenza (Rate Limit) delle API di mercato gratuite, gli aggiornamenti dei prezzi vengono sincronizzati a intervalli di pochi minuti tramite un timer programmato (Funzione Timer-triggered).
- **Sicurezza**: Nessun segreto o chiave API è salvato all'interno del codice sorgente o tracciato da Git (.gitignore attivo). Le chiavi (es. Finnhub key, stringhe di connessione) vengono iniettate tramite le variabili d'ambiente delle Funzioni Azure.
- **Demo Single-User**: Per semplicità di dimostrazione, il progetto prevede un singolo utente demo con stato condiviso (in produzione avrebbe bisogno di autenticazione e partition per utente).

## Prerequisiti
- Azure CLI (connesso tramite `az login`)
- Git
- Python 3.11+
- Azure Functions Core Tools
- Terraform
- VS Code (consigliato con estensioni Azure)

## Passi per il Deploy
1. Effettuare login Azure: `az login`
2. Inizializzare Terraform: `cd infra && terraform init`
3. Eseguire il piano: `terraform plan`
4. Applicare le modifiche: `terraform apply`
5. Configurare le impostazioni dell'applicazione in Azure Portal (o tramite `az functionapp config appsettings set`) per:
   - Stringhe di connessione a Cosmos DB
   - Eventuali API key esterne (es. Finnhub)
6. Pubblicare il codice delle Funzioni: `func azure functionapp publish <nome-function-app>` (o tramite deploy dallo script)

## Come Testare (locale)
1. Avviare le Funzioni in locale: `func start` (nella directory src)
2. Testare gli endpoint HTTP (es.: `/api/hello`) con curl o Postman
3. Verificare la funzione timer-triggered controllando i log

## Struttura del Progetto
- `/infra`       → File Terraform per il provisioning delle risorse Azure
- `/src`         → Codice Python delle Azure Functions
- `/frontend`    → Sito statico (HTML/CSS/JS vanilla) da hostare in Static Web Apps
- `/docs`        → Documentazione aggiuntiva e diagrammi architetturali

## Miglioramenti Futuri
- Implementare autenticazione utente (es. Azure AD B2C)
- Aggiungere monitoring e logging dettagliati (Application Insights)
- Ottimizzare le chiamate API mercato con caching
- Estendere il modello dati per supportare più utenti e storico transazioni
- Implementare CI/CD con GitHub Actions
