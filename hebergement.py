# hebergement.py - À COMPLÉTER
#
# Ce fichier contient la hiérarchie d'hébergements de la centrale de
# réservation : la classe de base Hebergement et ses deux sous-classes
# Gite et EmplacementCamping.
#
# Votre travail : remplacer chaque « ... » par le code attendu. La forme
# des classes (noms, signatures, propriétés) est déjà posée pour vous ;
# il vous reste à écrire l'intérieur des méthodes.
#
# RÈGLE D'OR : les fichiers test_*.py décrivent EXACTEMENT ce qui est
# attendu (valeurs de retour, bornes, types d'erreurs, formats de texte).
# Ils sont la référence. En cas de doute, lisez le test correspondant et
# lancez « python verifier.py » pour voir où vous en êtes.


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
        # Vérifier chaque information reçue AVANT de la ranger dans l'objet.
        #
        # Deux familles d'erreurs à distinguer :
        #   - mauvais TYPE  -> lever TypeError
        #     (exemple : une capacité donnée sous forme de texte) ;
        #   - bon type mais mauvaise VALEUR -> lever ValueError
        #     (exemple : une capacité égale à 0).
        #
        # À contrôler, dans l'ordre :
        #   - nom et localite : des chaînes de caractères, non vides ;
        #   - code_reservation : valide au sens de code_valide (plus bas) ;
        #     si le code n'est pas valide, lever ValueError ;
        #   - capacite_personnes : un entier (PAS un booléen) dans les
        #     bornes indiquées par l'énoncé et les tests ;
        #   - annee_construction : un entier (PAS un booléen) dans les
        #     bornes indiquées par l'énoncé et les tests.
        #
        # Astuce : en Python, True et False sont aussi des entiers. Il faut
        # donc les refuser explicitement là où on attend un « vrai » entier.
        #
        # Une fois TOUTES les vérifications passées : ranger chaque valeur
        # dans un attribut privé (préfixe « _ ») et marquer l'hébergement
        # comme libre.

        if not isinstance(nom, str):
            raise TypeError("le nom doit être une chaîne")

        if not nom.strip():
           raise ValueError("le nom ne peut pas être vide")

        if not isinstance(localite, str):
           raise TypeError("la localité doit être une chaîne")

        if not localite.strip():
            raise ValueError("la localité ne peut pas être vide")

        if not Hebergement.code_valide(code_reservation):
            raise ValueError("le code de réservation n'est pas valide")

        if not isinstance(capacite_personnes,int):
            raise TypeError("la capacité doit être un entier")

        if capacite_personnes < 1 or capacite_personnes > 50:
            raise ValueError("la capacité doit être comprise entre 1 et 50")

        if not isinstance(annee_construction,int):
            raise TypeError("l'année doit être un entier")

        if   annee_construction < 1800 and annee_construction > 2026:
             raise ValueError("l'année doit être comprise entre 1800 et 2026")

        self._nom = nom
        self._localite = localite
        self._code_reservation = code_reservation
        self._capacite_personnes = capacite_personnes
        self._annee_construction = annee_construction
        self._libre = True
            
    # ------------------------------------------------------------------
    # Propriétés en lecture seule
    # ------------------------------------------------------------------
    # Chaque propriété donne accès EN LECTURE à l'attribut privé
    # correspondant. Aucune ne permet de modifier l'objet (pas de setter) :
    # un hébergement est immuable, sauf pour son état libre / réservé.

    @property
    def nom(self):
      """lecteure seul pour le nom"""
      return self._nom

    @property
    def localite(self):
        """lecteure seul pour la localite"""
        return self._localite

    @property
    def code_reservation(self):
        """lecteur seul pour le code de reservayion"""
        return self._code_reservation

    @property
    def capacite_personnes(self):

        """lecteur seule pour la capacité des personnes"""
        return self._capacite_personnes
    @property
    def annee_construction(self):
        """lecteur seul pour l'annee"""
        return self._annee_construction
        

    @property
    def libre(self):
        """la lecteur seul pour l'etat d'ebergement libre ou reserver """
        return self._libre

    # ------------------------------------------------------------------
    # Méthode statique
    # ------------------------------------------------------------------

    @staticmethod
    def code_valide(chaine):
        # Renvoyer True si « chaine » est un code de réservation valide,
        # False sinon. Un code valide est une chaîne de caractères d'une
        # longueur précise, composée uniquement de lettres et de chiffres.
        # La longueur exacte et la nature des caractères sont fixées par
        # les tests. Une valeur qui n'est même pas une chaîne renvoie False
        # (et ne lève pas d'erreur).
        if not isinstance(chaine, str):
           return False

        return len(chaine) == 17 and chaine.isalnum() 

    # ------------------------------------------------------------------
    # Constructeur alternatif
    # ------------------------------------------------------------------

    @classmethod
    def depuis_csv(cls, ligne):
        # Construire un hébergement à partir d'une ligne de texte dont les
        # champs sont séparés par des points-virgules « ; ».
        # Vérifier d'abord que le nombre de champs est correct (sinon
        # ValueError), puis appeler le constructeur.
        #
        # Important : utiliser cls(...) et NON Hebergement(...). C'est ce
        # qui permettra aux sous-classes (Gite, EmplacementCamping) de
        # réutiliser cette logique en créant le bon type.
        champs=ligne.split(";")
        if len(champs)!=5:
            raise ValueError("La ligne doit contenir exactement 5 champs separes par ;")
        
        nom, localite, code_reservation, capacite_personnes,annee_construction=champs
        return cls(nom,localite, code_reservation, int(capacite_personnes),int(annee_construction))
        

    # ------------------------------------------------------------------
    # Sérialisation (transformation en dictionnaire)
    # ------------------------------------------------------------------

    def to_dict(self):
        # Renvoyer un dictionnaire décrivant l'hébergement, prêt à être
        # enregistré en JSON. Ce dictionnaire contient un champ "type" qui
        # mémorise le nom de la classe : il servira plus tard à recréer le
        # bon type d'objet. Les noms exacts des clés sont donnés par les
        # tests.
        return {
        "type": self.__class__.__name__,
        "nom": self.nom,
        "localite": self.localite,
        "code_reservation": self.code_reservation,
        "capacite_personnes": self.capacite_personnes,
        "annee_construction": self.annee_construction,
        "libre": self.libre
        }

    @classmethod
    def from_dict(cls, donnees):
        # Opération inverse de to_dict : recréer un hébergement à partir
        # d'un dictionnaire. Construire l'objet via cls(...), puis
        # restaurer son état libre / réservé.
        #
        # Pour restaurer l'état, passer par la MÉTHODE prévue (voir
        # _restaurer_etat), jamais en modifiant directement l'attribut
        # privé.
        hebergement = cls(
        donnees["nom"],
        donnees["localite"],
        donnees["code_reservation"],
        donnees["capacite_personnes"],
        donnees["annee_construction"]
        )

        cls._restaurer_etat(hebergement, donnees)

        return hebergement

    @staticmethod
    def _restaurer_etat(hebergement, donnees):
        # Si le dictionnaire indique que l'hébergement était réservé, le
        # replacer dans cet état EN APPELANT la méthode métier prévue à cet
        # effet (et non en écrivant l'attribut privé « à la main »).
        # Cette aide est commune à toutes les sous-classes.
        if not donnees["libre"]:
            hebergement.reserver()

    # ------------------------------------------------------------------
    # Méthodes métier (changement d'état)
    # ------------------------------------------------------------------

    def reserver(self):
        # Faire passer l'hébergement de « libre » à « réservé ».
        # S'il est déjà réservé, lever ValueError.
        if  not self._libre:
               raise ValueError("hébergemnt est déja reserver")

        self._libre = False

    def liberer(self):
        # Faire passer l'hébergement de « réservé » à « libre ».
        # S'il est déjà libre, lever ValueError.
        if self._libre:
         raise ValueError("l'hebergemnt n'est pas resever (libre )")

        self._libre = True

    def fiche_resume(self):
        # Renvoyer une courte description de la CAPACITÉ d'accueil.
        # Pour un hébergement générique, l'unité naturelle est la personne.
        # Le format exact est donné par les tests (voir l'énoncé pour un
        # exemple).
         return f"{self.capacite_personnes} personnes "

    # ------------------------------------------------------------------
    # Représentations textuelles
    # ------------------------------------------------------------------

    def __str__(self):
        # Texte lisible par un humain, qui mentionne notamment l'état
        # actuel (libre ou réservé). Format précisé par les tests/énoncé.
        etat = "libre" if self.libre else "réservé"
        return f"{self.nom} ({self.localite}) - {etat}"

    def __repr__(self):
        # Texte « technique » qui, recopié tel quel dans du code Python,
        # permettrait de reconstruire un hébergement équivalent. Format
        # précisé par les tests (il est vérifié qu'il est reconstructible).
        return (
        f"Hebergement({self.nom!r}, "
        f"{self.localite!r}, "
        f"{self.code_reservation!r}, "
        f"{self.capacite_personnes!r}, "
        f"{self.annee_construction!r})"
         )

    # ------------------------------------------------------------------
    # Identité (égalité et hachage)
    # ------------------------------------------------------------------

    def __eq__(self, autre):
        # Deux hébergements sont égaux s'ils ont le MÊME code de
        # réservation. Si « autre » n'est pas un Hebergement, renvoyer
        # NotImplemented (et non False) pour laisser Python gérer le cas.
        if not isinstance(autre, Hebergement):
             return NotImplemented

        return self.code_reservation == autre.code_reservation

    def __hash__(self):
        # Doit être cohérent avec __eq__ : fondé sur le code de réservation.
        # (Nécessaire pour utiliser un hébergement dans un set ou comme clé
        # de dictionnaire.)
        return hash(self.code_reservation)
class Gite(Hebergement):
    """Un gîte : un hébergement AVEC, en plus, un nombre de chambres.

    Un gîte est un hébergement comme un autre, auquel on AJOUTE une
    information (le nombre de chambres). On parle d'ENRICHISSEMENT : le
    gîte réutilise tout ce que fait Hebergement, et y ajoute sa part.
    """

    def __init__(self, nom, localite, code_reservation, capacite_personnes,
                 annee_construction, nombre_chambres):
        # 1) Laisser la classe parente valider et ranger les attributs
        #    communs (utiliser super()).
        # 2) Valider ensuite l'attribut PROPRE au gîte : nombre_chambres
        #    doit être un entier (PAS un booléen) strictement positif.
        #    Mauvais type -> TypeError ; mauvaise valeur -> ValueError.
        # 3) Ranger nombre_chambres dans un attribut privé.
        super().__init__(nom, localite, code_reservation, capacite_personnes,
                 annee_construction)
        if not isinstance(nombre_chambres,int) or isinstance(nombre_chambres, bool)  :
           raise TypeError("le nombre doit etre un entier")


        if  not nombre_chambres>0:
            raise ValueError(" le nombre doit etre strictement positif")

        self._nombre_chambres=nombre_chambres


    @property
    def nombre_chambres(self):
        """la lecteur seul de nombres de s chambres"""
        return self._nombre_chambres

    @classmethod
    def depuis_csv(cls, ligne):
        # Comme Hebergement.depuis_csv, mais avec un champ de plus
        # (le nombre de chambres). Adapter le nombre de champs attendu.
        champ=ligne.split(";")
        if len(champ)!=6:
            raise ValueError("La ligne doit contenir exactement 6 champs separes par ;")
        nom, localite, code_reservation, capacite_personnes,annee_construction, nombre_chambres=champ
        return cls(nom, localite, code_reservation, int(capacite_personnes),int(annee_construction), int(nombre_chambres))

    def to_dict(self):
        # ENRICHIR le dictionnaire du parent au lieu de tout réécrire :
        #   - récupérer le dictionnaire de base via super() ;
        #   - corriger le champ "type" ;
        #   - y ajouter le nombre de chambres.
        donnees = super().to_dict()

        donnees["type"] = "Gite"
        donnees["nombre_chambres"] = self.nombre_chambres

        return donnees

    @classmethod
    def from_dict(cls, donnees):
        # Recréer un gîte à partir d'un dictionnaire, puis restaurer son
        # état (même principe que pour Hebergement.from_dict).
        gite = cls(
        donnees["nom"],
        donnees["localite"],
        donnees["code_reservation"],
        donnees["capacite_personnes"],
        donnees["annee_construction"],
        donnees["nombre_chambres"]
          )

        cls._restaurer_etat(gite, donnees)

        return gite

    def fiche_resume(self):
        # ENRICHISSEMENT : on REPREND la fiche de base (la capacité reste
        # pertinente pour un gîte) et on la complète avec le nombre de
        # chambres. Réutiliser le travail du parent via super(). Format
        # exact donné par les tests / l'énoncé.
        return f"{super().fiche_resume()} [gîte, {self.nombre_chambres} chambres]"

    def __str__(self):
        # Reprendre le texte du parent et le compléter. Format donné par
        # les tests / l'énoncé.
        return f"{super().__str__()} [{self.nombre_chambres} chambres]"

    def __repr__(self):
        # Comme pour Hebergement, mais en incluant le nombre de chambres.
        # Doit rester reconstructible.
        return (
        f"Gite({self.nom!r}, "
        f"{self.localite!r}, "
        f"{self.code_reservation!r}, "
        f"{self.capacite_personnes!r}, "
        f"{self.annee_construction!r}, "
        f"{self.nombre_chambres!r})"
        )


class EmplacementCamping(Hebergement):
    """Un emplacement de camping : la bonne mesure est la SURFACE.

    Sur un emplacement nu, le client installe sa propre tente ou sa
    caravane : compter des « couchages » n'a plus de sens. La capacité de
    base n'est donc plus la mesure naturelle ; on la REMPLACE par la
    surface (en m²). C'est la différence avec le gîte : ici, fiche_resume
    ne réutilise PAS la fiche de base, elle la remplace.
    """

    def __init__(self, nom, localite, code_reservation, capacite_personnes,
                 annee_construction, surface_m2):
        # 1) Laisser la classe parente valider et ranger les attributs
        #    communs (super()).
        # 2) Valider l'attribut PROPRE : surface_m2 doit être un nombre
        #    (entier ou réel, mais PAS un booléen) strictement positif.
        #    Mauvais type -> TypeError ; mauvaise valeur -> ValueError.
        # 3) Ranger la surface dans un attribut privé, sous forme de
        #    nombre réel (float).
        super().__init__(nom, localite, code_reservation, capacite_personnes,annee_construction)  
        if  isinstance(surface_m2,bool) or not isinstance(surface_m2,(float,int)):
            raise TypeError(" le nombre doit etre un entier ou réel ")
        
        if not surface_m2 > 0:
            raise ValueError ("le nombre doit etre positif ")
        
        self._surface_m2=float(surface_m2)

    @property
    def surface_m2(self):
        """la lecteur seul de la surface"""
        return self._surface_m2

    @classmethod
    def depuis_csv(cls, ligne):
        # Comme Hebergement.depuis_csv, mais avec un champ de plus
        # (la surface). Adapter le nombre de champs attendu.
        champ=ligne.split(";")
        if len(champ)!=6:
            raise ValueError("La ligne doit contenir exactement 6 champs separes par ;")
        nom, localite, code_reservation, capacite_personnes,annee_construction, surface_m2=champ
        return cls(nom, localite, code_reservation, int(capacite_personnes),int(annee_construction), float(surface_m2))

    def to_dict(self):
        # ENRICHIR le dictionnaire du parent : récupérer la base via
        # super(), corriger "type", ajouter la surface.
        donnees = super().to_dict()

        donnees["type"] = "EmplacementCamping"
        donnees["surface_m2"] = self.surface_m2
        return donnees

    @classmethod
    def from_dict(cls, donnees):
        # Recréer un emplacement à partir d'un dictionnaire, puis restaurer
        # son état.
        emplacement = cls(
        donnees["nom"],
        donnees["localite"],
        donnees["code_reservation"],
        donnees["capacite_personnes"],
        donnees["annee_construction"],
        donnees["surface_m2"]
        )
        cls._restaurer_etat(emplacement, donnees)
 
        return emplacement

    def fiche_resume(self):
        # REMPLACEMENT : ici on N'UTILISE PAS la fiche de base. On décrit
        # la surface de l'emplacement. Format exact donné par les tests /
        # l'énoncé (attention au nombre de décimales).
        return f"{super().fiche_resume()} [gîte, {self.surface_m2} m2]"

    def __str__(self):
        # Reprendre le texte du parent et le compléter avec la description
        # de l'emplacement. Format donné par les tests / l'énoncé.
        return f"{super().__str__()} [{self.surface_m2:.1f} m²]"

    def __repr__(self):
        # Comme pour Hebergement, mais en incluant la surface. Doit rester
        # reconstructible.
        return (
        f"EmplacementCamping({self.nom!r}, "
        f"{self.localite!r}, "
        f"{self.code_reservation!r}, "
        f"{self.capacite_personnes!r}, "
        f"{self.annee_construction!r}, "
        f"{self.surface_m2!r})"
        )
