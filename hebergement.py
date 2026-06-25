
class Hebergement:
    """Un hébergement de la centrale de réservation.

    Un hébergement est identifié de façon unique par son CODE DE
    RÉSERVATION (deux hébergements de même code sont considérés comme le
    même hébergement, même si leur nom diffère). Ses caractéristiques
    sont fixées une fois pour toutes à la création ; seul l'état
    « libre / réservé » change ensuite.
    """
  

    def __init__(self, nom, localite, code_reservation, capacite_personnes,
                 annee_construction):
        if not isinstance(nom, str):
            raise TypeError("nom doit être une chaîne")
        if not nom.strip():
            raise ValueError("nom ne peut pas être vide")

        if not isinstance(localite, str):
            raise TypeError("localite doit être une chaîne")
        if not localite.strip():
            raise ValueError("localite ne peut pas être vide")

        if not Hebergement.code_valide(code_reservation):
            raise ValueError("code_reservation invalide")

        if isinstance(capacite_personnes, bool) or not isinstance(capacite_personnes, int):
            raise TypeError("capacite_personnes doit être un entier")
        if not (1 <= capacite_personnes <= 50):
            raise ValueError("capacite_personnes doit être entre 1 et 50")

        if isinstance(annee_construction, bool) or not isinstance(annee_construction, int):
            raise TypeError("annee_construction doit être un entier")
        if not (1800 <= annee_construction <= 2026):
            raise ValueError("annee_construction doit être entre 1800 et 2026")



        self._nom = nom
        self._localite = localite
        self._code_reservation = code_reservation
        self._capacite_personnes = capacite_personnes
        self._annee_construction = annee_construction
        self._libre = True

    @property
    def nom(self):
        return self._nom

    @property
    def localite(self):
        return self._localite

    @property
    def code_reservation(self):
        return self._code_reservation

    @property
    def capacite_personnes(self):
        return self._capacite_personnes

    @property
    def annee_construction(self):
        return self._annee_construction

    @property
    def libre(self):
        return self._libre

    @staticmethod
    def code_valide(chaine):
        if not isinstance(chaine, str):
            return False
        if len(chaine) != 17:
            return False
        return chaine.isalnum()

    @classmethod
    def depuis_csv(cls, ligne):
        champs = ligne.split(";")
        if len(champs) != 5:
            raise ValueError("Nombre de champs incorrect")
        nom, localite, code, capacite, annee = champs
        return cls(nom, localite, code, int(capacite), int(annee))

    def to_dict(self):
        return {
            "type": "Hebergement",
            "nom": self._nom,
            "localite": self._localite,
            "code_reservation": self._code_reservation,
            "capacite_personnes": self._capacite_personnes,
            "annee_construction": self._annee_construction,
            "libre": self._libre,
        }

    @classmethod
    def from_dict(cls, donnees):
        h = cls(
            donnees["nom"],
            donnees["localite"],
            donnees["code_reservation"],
            donnees["capacite_personnes"],
            donnees["annee_construction"],
        )
        Hebergement._restaurer_etat(h, donnees)
        return h

    @staticmethod
    def _restaurer_etat(hebergement, donnees):
        if not donnees.get("libre", True):
            hebergement.reserver()

    def reserver(self):
        if not self._libre:
            raise ValueError("Déjà réservé")
        self._libre = False

    def liberer(self):
        if self._libre:
            raise ValueError("Déjà libre")
        self._libre = True

    def fiche_resume(self):
        return f"{self._capacite_personnes} personnes"

    def __str__(self):
        etat = "libre" if self._libre else "réservé"
        return (f"{self._nom} ({self._localite}) "
                f"[{self._code_reservation}] — {self.fiche_resume()} — {etat}")

    def __repr__(self):
        return (f"Hebergement({self._nom!r}, {self._localite!r}, "
                f"{self._code_reservation!r}, {self._capacite_personnes!r}, "
                f"{self._annee_construction!r})")

    def __eq__(self, autre):
        if not isinstance(autre, Hebergement):
            return NotImplemented
        return self._code_reservation == autre._code_reservation

    def __hash__(self):
        return hash(self._code_reservation)


class Gite(Hebergement):
    """Un gîte : hébergement avec nombre de chambres."""

    def __init__(self, nom, localite, code_reservation, capacite_personnes,
                 annee_construction, nombre_chambres):
        super().__init__(nom, localite, code_reservation, capacite_personnes,
                         annee_construction)
        if isinstance(nombre_chambres, bool) or not isinstance(nombre_chambres, int):
            raise TypeError("nombre_chambres doit être un entier")
        if nombre_chambres <= 0:
            raise ValueError("nombre_chambres doit être strictement positif")
        self._nombre_chambres = nombre_chambres

    @property
    def nombre_chambres(self):
        return self._nombre_chambres

    @classmethod
    def depuis_csv(cls, ligne):
        champs = ligne.split(";")
        if len(champs) != 6:
            raise ValueError("Nombre de champs incorrect")
        nom, localite, code, capacite, annee, chambres = champs
        return cls(nom, localite, code, int(capacite), int(annee), int(chambres))

    def to_dict(self):
        d = super().to_dict()
        d["type"] = "Gite"
        d["nombre_chambres"] = self._nombre_chambres
        return d

    @classmethod
    def from_dict(cls, donnees):
        g = cls(
            donnees["nom"],
            donnees["localite"],
            donnees["code_reservation"],
            donnees["capacite_personnes"],
            donnees["annee_construction"],
            donnees["nombre_chambres"],
        )
        Hebergement._restaurer_etat(g, donnees)
        return g

    def fiche_resume(self):
        return f"{super().fiche_resume()} [gîte, {self._nombre_chambres} chambres]"

    def __str__(self):
        etat = "libre" if self._libre else "réservé"
        return (f"{self._nom} ({self._localite}) "
                f"[{self._code_reservation}] — {self.fiche_resume()} — {etat}")

    def __repr__(self):
        return (f"Gite({self._nom!r}, {self._localite!r}, "
                f"{self._code_reservation!r}, {self._capacite_personnes!r}, "
                f"{self._annee_construction!r}, {self._nombre_chambres!r})")


class EmplacementCamping(Hebergement):
    """Un emplacement de camping avec surface en m²."""

    def __init__(self, nom, localite, code_reservation, capacite_personnes,
                 annee_construction, surface_m2):
        super().__init__(nom, localite, code_reservation, capacite_personnes,
                         annee_construction)
        if isinstance(surface_m2, bool) or not isinstance(surface_m2, (int, float)):
            raise TypeError("surface_m2 doit être un nombre")
        if surface_m2 <= 0:
            raise ValueError("surface_m2 doit être strictement positive")
        self._surface_m2 = float(surface_m2)

    @property
    def surface_m2(self):
        return self._surface_m2

    @classmethod
    def depuis_csv(cls, ligne):
        champs = ligne.split(";")
        if len(champs) != 6:
            raise ValueError("Nombre de champs incorrect")
        nom, localite, code, capacite, annee, surface = champs
        return cls(nom, localite, code, int(capacite), int(annee), float(surface))

    def to_dict(self):
        d = super().to_dict()
        d["type"] = "EmplacementCamping"
        d["surface_m2"] = self._surface_m2
        return d

    @classmethod
    def from_dict(cls, donnees):
        e = cls(
            donnees["nom"],
            donnees["localite"],
            donnees["code_reservation"],
            donnees["capacite_personnes"],
            donnees["annee_construction"],
            donnees["surface_m2"],
        )
        Hebergement._restaurer_etat(e, donnees)
        return e

    def fiche_resume(self):
        return f"{self._surface_m2} m² d'emplacement"

    def __str__(self):
        etat = "libre" if self._libre else "réservé"
        return (f"{self._nom} ({self._localite}) "
                f"[{self._code_reservation}] — {self.fiche_resume()} — {etat}")

    def __repr__(self):
        return (f"EmplacementCamping({self._nom!r}, {self._localite!r}, "
                f"{self._code_reservation!r}, {self._capacite_personnes!r}, "
                f"{self._annee_construction!r}, {self._surface_m2!r})") 