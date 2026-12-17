"""
Definisce la classe.
Rappresenta un singolo movimento di acquisto o vendita.
"""

from datetime import datetime, timezone
from typing import Any, Dict
import uuid

class Transaction:
    def __init__(
            self, 
            user_id: str,
            ticker: str,
            side: str,
            quantity: float,
            price: float,
            transaction_id: str | None = None,
            created_at: datetime | None = None,
    )   -> None:
        #1. Pulire e controllare i dati 
        ticker_pulito = ticker.strip().upper()
        side_pulito = side.strip().upeer()
        
        if not user_id.strip():
            raise ValueError("user_id non può essere vuoto")
        if not ticker_pulito:
            raise ValueError("ticker non può essere vuoto")
        if side_pulito not in ("BUY", "SELL"):
            raise ValueError("side deve essere 'BUY' oppure 'SELL'")
        if quantity <= 0:
            raise ValueError("quantity deve essere maggiore di zero")
        if price <= 0:
            raise ValueError("price deve essere maggiore di zero")

        #2. Se l'ID non è stato passato, ne genera uno nuovo
        if transaction_id is None:
            transaction_id = str(uuid.uuid4())
        #3. Se la data non è passata, suaimo l'roa attuale UTC
        if created_at is None:
            created_at = datetime.now(timezone.utc)

        #4. Salviamo i valori dentro l'oggetto (self)
        self.user_id = user_id
        self.ticker = ticker_pulito
        self.side = side_pulito
        self.quantity = quantity
        self.price = price
        self.transaction_id = transaction_id
        self.created_at = created_at

        def totale(self) -> float:
            """Calcola il controvalore totale dell'operazione (qta * prezzo)"""
            importo = self.quantity * self.price
            return round(importo, 2)

        def to_dict(self) -> Dict[str, Any]:
            """Trasforma l'oggetto in un diz pronto per Cosmos DB"""
            return {
                "id": self.transaction_id,
                "transaction_id": self.transaction_id,
                "userId": self.user_id,
                "ticker": self.ticker,
                "side": self.side,
                "quantity": self.quantity,
                "price": self.price,
                "total": self.totale(),
                "created_at": self.created_at.isoformat(),
            }

        @staticmethod
        def transaction_da_cosmos(data: Dict[str, Any]) -> "Transaction":
            """Crea una Transaction a partire da un diz letto da Cosmos DB"""
            #1. Recupero data creazione
            raw_created_at = data.get("created_at")
            if isinstance(raw_created_at, datetime):
               created_at = raw_created_at
            elif isinstance(raw_created_at, str) and raw_created_at:
                created_at = datetime.fromisoformat(raw_created_at)
            else:
                created_at = datetime.now(timezone.utc)

            # 2. Recupero ID (oppure ne genero uno nuovo)
            transaction_id = data.get("transaction_id") or data.get("id")
            if not transaction_id:
                transaction_id = str(uuid.uuid4())

            # 3. Recupero user_id, ticker e tipo ordine (BUY / SELL)
            user_id = str(data.get("userId") or data.get("user_id") or "")
            ticker = str(data.get("ticker", ""))
            side = str(data.get("side", "BUY"))

            # 4. Recupero quantità e prezzo come numeri decimali (float)
            quantity = float(data.get("quantity", 0.0))
            price = float(data.get("price", 0.0))

            # 5. Costruisco e restituisco l'oggetto Transaction
            return Transaction(
                user_id=user_id,
                ticker=ticker,
                side=side,
                quantity=quantity,
                price=price,
                transaction_id=str(transaction_id),
                created_at=created_at,
            )