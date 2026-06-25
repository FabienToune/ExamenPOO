from functools import total_ordering


@total_ordering
class TarifNuitee:
    """Un montant par nuitée, dans une devise donnée. Objet-valeur immuable."""

    def __init__(self, montant, devise="EUR"):
        if isinstance(montant, bool) or not isinstance(montant, (int, float)):
            raise TypeError("montant doit être un nombre")
        if montant < 0:
            raise ValueError("montant doit être positif ou nul")
        self._montant = float(montant)
        self._devise = devise

    @property
    def montant(self):
        return self._montant

    @property
    def devise(self):
        return self._devise

    def __eq__(self, autre):
        if not isinstance(autre, TarifNuitee):
            return NotImplemented
        return self._montant == autre._montant and self._devise == autre._devise

    def __hash__(self):
        return hash((self._montant, self._devise))

    def __lt__(self, autre):
        if not isinstance(autre, TarifNuitee):
            return NotImplemented
        
        if self._devise != autre._devise:
            raise ValueError("Impossible de comparer des tarifs de devises différentes")
        return self._montant < autre._montant

    def __add__(self, autre):
        if not isinstance(autre, TarifNuitee):

            raise TypeError("Impossible d'additionner un tarif avec un non-TarifNuitee")
        if self._devise != autre._devise:
            raise ValueError("Impossible d'additionner des tarifs de devises différentes")
        return TarifNuitee(self._montant + autre._montant, self._devise)
    


    def __str__(self):
        return f"{self._montant:.2f} {self._devise}" 
    


    def __repr__(self):
        return f"TarifNuitee({self._montant!r}, {self._devise!r})" 
    
