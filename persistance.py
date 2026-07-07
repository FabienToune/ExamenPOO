import json

from hebergement import Hebergement, Gite, EmplacementCamping



_FABRIQUES = {
    "Hebergement": Hebergement,
    "Gite": Gite,
    "EmplacementCamping": EmplacementCamping,
}


def hebergement_depuis_dict(donnees):
    type_nom = donnees.get("type")
    if type_nom not in _FABRIQUES:
        raise ValueError(f"Type d'hébergemen  inconnu : {type_nom!r}")
    classe = _FABRIQUES[type_nom]
    return classe.from_dict(donnees)


def sauvegarder_centrale_json(hebergements, chemin):
    liste = [h.to_dict() for h in hebergements]
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(liste, f, ensure_ascii=False, indent=2)


def charger_centrale_json(chemin): 
    with open(chemin, "r", encoding="utf-8") as f:
        liste = json.load(f)
    return [hebergement_depuis_dict(d) for d in liste]
