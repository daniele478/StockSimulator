"""
Definisce la classe. 
Rappresenta la fotografia del conto di un utente.
"""

from datetime import datetime, timezone
from typing import Any, Dict, List

from src.models.holding import Holding

class Portfolio:
    def __init__(
            self,
            user_id: str,
            holdings: List[Holding] | None = None,
            cash_balance: float = 0.0,
            updated_at: datetime | None = None
    ) -> None:
        # Controllo dati portafoglio
        if not user_id.strip():
            raise ValueError("user_id non può essere vuoto")
        if cash_balance < 0:
            raise ValueError("cash_balance non può essere negativo")

        # Se non passa una lista di posizione, partiamo da una vuota
        if holdings is None:
            holdings = []

        # Se non passa una data, usiamo l'ora attuale
        if updated_at is None:
            updated_at = datetime.now(timezone.utc)

        # SELF (salva i valori nell'oggetto)
        self.user_id = user_id
        self.holdings = holdings
        self.cash_balance = cash_balance
        self.updated_at = updated_at

    def valore_posizioni_corrente (self, prezzi_correnti: Dict[str, float]) -> float:
        """Calcola il valore delle posizioni usando i prezzi di mercato"""
        totale = 0.0
        for posizione in self.holdings:
            # Se c'è un prezzo aggiornato usiamo quello, sennò prezzo medio
            prezzo = prezzi_correnti.get(posizione.ticker, posizione.avg_price)
            totale += posizione.quantity * prezzo
        return round(totale, 2)

    def valore_totale(self, prezzi_correnti: Dict[str, float] | None=None) -> float:
        """Calcola il valore totale del conto: liquidità + valore azioni"""
        if prezzi_correnti is None:
            valore_azioni = self.valore_posizioni_medio()
        else:
            valore_azioni = self.valore_posizioni_corrente(prezzi_correnti)

        totale_conto = self.cash_balance + valore_azioni
        return round(totale_conto, 2)

    def to_dict(self, prezzi_correnti: Dict[str, float] | None = None) -> Dict[str, Any]:
        """Trasforma il portafoglio in un dizionario"""
        posizioni_dict = []
        for posizione in self.holdings:
            riga = posizione.to_dict()
            if prezzi_correnti is not None and posizione.ticker in prezzi_correnti:
                prezzo_attuale = prezzi_correnti[posizione.ticker]
                riga["current_price"] = prezzo_attuale
                riga["current_value"] = round(posizione.quantity * prezzo_attuale, 2)
            posizioni_dict.append(riga)

        return {
            "userId": self.user_id,
            "cash_balance": self.cash_balance,
            "holdings_value": (
                self.valore_posizioni_medio()
                if prezzi_correnti is None
                else self.valore_posizioni_corrente(prezzi_correnti)
            ),
            "total_value": self.valore_totale(prezzi_correnti),
            "holdings": posizioni_dict,
            "updated_at": self.updated_at.isformat(),
        }