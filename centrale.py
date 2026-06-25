

from hebergement import Hebergement


class CentraleReservation:
    """Contient des hébergements, dans leur ordre d'ajout, sans doublon."""


    def __init__(self):
        self._hebergements = []

    def ajouter(self, hebergement):
        if not isinstance(hebergement, Hebergement):
            raise TypeError("Seul un Hebergement peut être ajouté")
        if hebergement in self:
            raise ValueError("Un hébergement avec ce code existe déjà")
        self._hebergements.append(hebergement)

    def retirer(self, hebergement):
        if not isinstance(hebergement, Hebergement):
            raise TypeError("Seul un Hebergement peut être retiré")
        if hebergement not in self:
            raise KeyError("Hébergement absent de la centrale")
        self._hebergements.remove(hebergement)

    def __len__(self):
        return len(self._hebergements)

    def __contains__(self, item):
        if isinstance(item, Hebergement):
            return any(h == item for h in self._hebergements)
        if isinstance(item, str):
            return any(h.code_reservation == item for h in self._hebergements)
        return False

    def __iter__(self):
        return iter(self._hebergements)

    def trouver_par_code(self, code_reservation):
        for h in self._hebergements:
            if h.code_reservation == code_reservation:
                return h
        raise KeyError(f"Aucun hébergement avec le code {code_reservation!r}")

    def hebergements_libres(self):
        return [h for h in self._hebergements if h.libre]

    @property
    def nombre_libres(self):
        return len(self.hebergements_libres())

    def __repr__(self):
        return (f"CentraleReservation("
                f"{len(self)} hébergements, "
                f"{self.nombre_libres} libres)")