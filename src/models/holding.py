"""
Definisce la classe.
Rappresenta la posizione corrente su un singolo titolo.
"""

from datetime import datetime, timezone
from typing import Any, Dict
import uuid

class Holding:
    def __init__(
            self,
            user_id: str,
            ticker: str,
            quantity: float,
            avg_price: float,
            holding_id: str | None = None,
            updated_at: datetime | None = None,
    )   -> None:
        #Puliamo e validiamo i dati appena viene creata la Holding
        ticker_pulito = ticker.strip().upper()
        if not user_id.strip():
            raise ValueError("user_id non può essere vuoto")
        if not ticker_pulito:
            raise ValueError("ticker non può essere vuoto")
        if quantity < 0:
            raise ValueError("quantity non può essere negativa")
        if avg_price < 0:
            raise ValueError("avg_price non può essere negativo")

        #Se holding_id non è stato passato, ne creiamo uno nuovo qui
        if holding_id is None:
            holding_id = str(uuid.uuid4())
        #Se updated_at non è stato passato, ne creiamo uno nuovo qui
        if updated_at is None:
            updated_at = datetime.now(timezone.utc)

        #Salviamo i valori dentro l'oggetto (self)
        self.user_id = user_id
        self.ticker = ticker_pulito
        self.quantity = quantity
        self.avg_price = avg_price
        self.holding_id = holding_id
        self.updated_at = updated_at

    def valore_medio(self) -> float:
        """Calcola il valore basato sul rpezzo medio"""
        valore = self.quantity * self.avg_price
        return round(valore, 2)

    def to_dict(self) -> Dict[str, Any]:
        """Trasforma l'oggetto in un diz pronto per Cosmos DB"""
        return {
            "id": self.holding_id,
            "holding_id": self.holding_id,
            "userId": self.user_id,
            "ticker": self.ticker,
            "quantity": self.quantity,
            "average_price": self.avg_price,
            "updated_at": self.updated_at.isoformat()
        }

    @staticmethod
    def holding_da_cosmos(data: Dict[str, Any]) -> "Holding":
        """Crea una Holding a partire da un diz letto da Cosmos DB"""
        # 1. Recupero data aggiornamento
        raw_updated_at = data.get("updated_at")

        if isinstance(raw_updated_at, datetime):
            updated_at = raw_updated_at
        elif isinstance(raw_updated_at, str) and raw_updated_at:
            updated_at = datetime.fromisoformat(raw_updated_at)
        else:
            updated_at = datetime.now(timezone.utc)

        # 2. Recupero ID ( o genero)
        holding_id = data.get("holding_id") or data.get("id")
        if not holding_id:
            holding_id = str(uuid.uuid4()) #UUID = Universally Unique Identifier (es. 550e8400-e29b-41d4-a716-446655440000)

        # 3. Recuperp user_id e ticker
        user_id = str(data.get("userId") or data.get("user_id") or "")
        ticker = str(data.get("ticker", ""))

        # 4. Recupero quantità e prezzo medio come numeri decimali (float)
        quantity = float(data.get("quantity", 0.0))
        avg_price = float(data.get("average_price", 0.0))

        # 5. Costruisco e restituisco l'oggetto Holding
        return Holding(
            user_id=user_id,
            ticker=ticker,
            quantity=quantity,
            avg_price=avg_price,
            holding_id=str(holding_id),
            updated_at=updated_at,
        )