"""
Definisce la classe.
Rappresenta la quotazione di un singolo titolo.
"""

from datetime import datetime, timezone
from typing import Any, Dict

class StockQuote:
    def __init__(
        self,
        ticker: str,
        price: float,
        currency: str = "USD",
        previous_close: float | None = None,
        updated_at: datetime | None = None,  
    ) -> None:
        #1. Pulisco e controllo i dati
        ticker_pulito = ticker.strip().upper()
        currency_pulita = currency.strip().upper()

        if not ticker_pulito:
            raise ValueError("ticker non può essere vuoto")
        if price <= 0:
            raise ValueError("price deve essere maggiore di zero")
        if not currency_pulita:
            raise ValueError("currency non può essere vuota")
        if previous_close is not None and previous_close < 0:
            raise ValueError("previous_close non può essere negativo")

        # 2. Se la data non è stata passata, usiamo l'ora attuale in UTC
        if updated_at is None:
            updated_at = datetime.now(timezone.utc)

        # 3. Salviamo i valori dentro l'oggetto (self)
        self.ticker = ticker_pulito
        self.price = price
        self.currency = currency_pulita
        self.previous_close = previous_close
        self.updated_at = updated_at

        def variazione_percentuale(self) -> float | None:
            """Calcola la variazione in % rispetto alla chiusura precedente"""
            # Se non abbiamo il prezzo di chiusura precedente o è zero, non possiamo calcolare la %
            if self.previous_close is None or self.previous_close == 0:
                return None

            differenza = self.price - self.previous_close
            percentuale = (differenza / self.previous_close) * 100
            return round(percentuale, 2)

        def to_dict(self) -> Dict[str, Any]:
            """Trasfroma l'oggeyyo in un dizionario pronto per essere salvato o inviato in JSON"""
            return {
            "id": self.ticker,
            "ticker": self.ticker,
            "price": self.price,
            "currency": self.currency,
            "previous_close": self.previous_close,
            "change_percent": self.variazione_percentuale(),
            "updated_at": self.updated_at.isoformat(),
        }

        @staticmethod
        def quote_da_finnhub(ticker: str, payload: Dict[str, Any]) -> "StockQuote":
            """Crea una StockQuote a partire dalla risposta JSON di Finnhub"""
            # Finnhub usa chiavi brevi: 'c' = prezzo corrente, 'pc' = chiusura precedente
            price = float(payload.get("c", 0.0))
            raw_prev_close = payload.get("pc")
            previous_close = float(raw_prev_close) if raw_prev_close is not None else None

            return StockQuote(
                ticker=ticker,
                price=price,
                currency="USD",
                previous_close=previous_close,
                updated_at=datetime.now(timezone.utc),
            )

    @staticmethod
    def quote_da_dict(data: Dict[str, Any]) -> "StockQuote":
        """Ricostruisce una StockQuote da un dizionario salvato (es. cache o Cosmos DB)"""
        # 1. Recupero data aggiornamento
        raw_updated_at = data.get("updated_at")

        if isinstance(raw_updated_at, datetime):
            updated_at = raw_updated_at
        elif isinstance(raw_updated_at, str) and raw_updated_at:
            updated_at = datetime.fromisoformat(raw_updated_at)
        else:
            updated_at = datetime.now(timezone.utc)

        # 2. Recupero chiusura precedente (se presente)
        raw_prev_close = data.get("previous_close")
        previous_close = float(raw_prev_close) if raw_prev_close is not None else None

        # 3. Costruisco e restituisco l'oggetto StockQuote
        return StockQuote(
            ticker=str(data.get("ticker") or data.get("id") or ""),
            price=float(data.get("price", 0.0)),
            currency=str(data.get("currency", "USD")),
            previous_close=previous_close,
            updated_at=updated_at,
        )