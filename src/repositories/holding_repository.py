"""
Definisce la classe HoldingRepository.
Gestisce il salvataggio e la lettura delle Holding su Cosmos DB
"""

from typing import Any, List
from azure.cosmos import ContainerProxy
from azure.cosmos.exceptions import CosmosResourceNotFoundError

from src.models.holding import Holding

class HoldingRepository:
    def __init__(self, container: ContainerProxy) -> None:
        # salva il riferimento al container 'holdings' di Cosmos DB
        self.container = container

    def salva(self, holding: Holding) -> Holding:
        """Inserisce o aggiorna una Holding su Cosmos DB (upsert) """
        # trasforma l'oggetto Holding in un dizionario JSON-compatibile
        documento = holding.to_dict()

        # upsert_item crea il documento se non esiste o lo sovrascrive
        self.container.upsert_item(body=documento)

        # restituisce la Holding salvata
        return holding

    def trova_per_ticker(self, user_id: str, ticker: str) -> Holding | None:
        """Cerca la Holding di un utente per uno specifico ticker"""
        ticker_pulito = ticker.strip().upper()

        # scrive una query SQL filtrata per userId e ticker
        query = (
            "SELECT * FROM c "
            "WHERE c.userId = @userid AND c.ticker = @ticker"
        )
        parametri = (
            {"name": "@user_id", "value": user_id},
            {"name": "@ticker", "value": ticker_pulito},
        )

        # esegue la query passando partition_key
        risultati: List[dict[str, Any]] = list(
            self.container.query_items(
                query=query,
                parameters=parametri,
                partition_key=user_id,
            )
        )

        # se non si trova nulla, restituisce None
        if not risultati:
            return None
        # ricostruisce l'oggetto Holding a partire dal primo documento
        return Holding.holding_da_cosmos(risultati[0])

    def trova_tutte_per_utente(self, user_id: str) -> List[Holding]:
        """Restituisce tutte le Holding di un utente"""
        query = "SELECT * FROM c WHERE c.userId = @user_id"
        parametri = [{"name": "@user_id", "value": user_id}]

        risultati: List[dict[str, Any]] = list(
            self.container.query_items(
                query=query,
                parameters=parametri,
                partition_key=user_id,
            )
        )

        # converte ogni documento letto da cosmos DB in un oggetto Holding
        posizioni: List[Holding] = []
        for documento in risultati:
            posizioni.append(Holding.holding_da_cosmos(documento))

        return posizioni

    def elimina(self, holding_id: str, user_id: str) -> bool:
        """Elimina un aHolding usando l'id e la partition_key"""
        try:
            self.container.delete_item(item=holding_id, partition_key=user_id)
            return True
        except CosmosResourceNotFoundError:
            # se il documento non eisste già su cosmos DB, restituisce False
            return False
    