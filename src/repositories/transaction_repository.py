"""
Definisce la classe TransactionRepository.
Gestisce salvataggio e lettura delle transaction su Cosmos DB
"""

from typing import Any, List
from azure.cosmos import ContainerProxy

from src.models.transaction import Transaction

class TransactionRepository:
    def __init__(self, container: ContainerProxy) -> None:
        # salva il riferimento al container 'transactions' di Cosmos DB
        self.container = container

    def salv(self, transaction: Transaction) -> Transaction:
        """Salva una nuova Transaction (o aggiorna un documento esistente) su Cosmos DB"""
        # trasforma l'oggetto Transaction in un diz JSON-compatibile
        documento = transaction.to_dict()
        
        # upsert_item salva il documento nel container "transactions"
        self.container.upsert_item(body=documento)

        # restituisce la Transaction salvata
        return transaction

    def trova_per_utente(self, user_id: str, limit: int | None = None) -> List[Transaction]:
        """Restituisce lo storico delle Transactions di un utente"""
        query = (
            "SELECT * FROM c"
            "WHERE c.userId = @user_id"
            "ORDER BY c.created_at DESC"
        )
        parametri = [{"name": "@user_id", "value": user_id}]

        # esegue la query passando partition_key
        risultati: List[dict[str, Any]] = list(
            self.container.query_items(
                query=query,
                parameters=parametri,
                partition_key=user_id,
            )
        )

        # se è stato richiesto un limite (es. ultime 20), taglia la lista
        if limit is not None and limit >0 :
            risultati = risultati[:limit]

        # converte ogni documento letto da Cosmos DB in un oggetto Transaction
        transazioni: List[Transaction] = []
        for documento in risultati:
            transazioni.append(Transaction.transaction_da_cosmos(documento))

        return transazioni

    def trova_per_ticker(self, user_id: str, ticker: str) -> List[Transaction]:
        """Restituisce tutte le Transaction di un utente relative a un singolo ticker"""
        ticker_pulito = ticker.strip().upper()

        query = (
            "SELECT * FROM c"
            "WHERE c.userId = @user_id AND c.ticker = @ticker" \
            "ORDER BY c.created_at DESC"
        )
        parametri = [
            {"name": "@user_id", "value": user_id},
            {"name": "@ticker", "value": ticker_pulito}
        ]
        
        risultati: List[dict[str, Any]] = list(
            self.container.query_items(
                query=query,
                parameters=parametri,
                partition_key=user_id,
            )
        )

        transazioni: List[Transaction] = []
        for documento in risultati:
            transazioni.append(Transaction.transaction_da_cosmos(documento))

            return transazioni