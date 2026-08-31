PERSONNES = {
"info": [523, 208, 174, 180, 98],
"math": [103, 59, 48, 41, 37],
"geologie": [40, 32, 31, 27, 21]
}

LOCAUX = {
"Forum AB": 522,
"Forum C": 261,
"Forum D": 261,
"NO.506": 62
}


def locaux_possibles(section: str, annee: int) -> list[str]:
    l = []
    if not isinstance(section, str):
        raise ValueError("Le paramètre section doit être une chaîne")

    if not isinstance(annee, int):
        raise ValueError("Le paramètre annee doit être un entier")
    
    for pers, nb in PERSONNES.items():
        if pers == section:
            for local, place in LOCAUX.items():
                if nb[annee-1] <= place:
                    l.append(local)
    return(l)

def moyenne_par_annee() -> list[float]:
    i = 0
    ba1 = ba2 = ba3 = ma1 = ma2 = 0
    for etudiant in PERSONNES.values():
        ba1 += etudiant[0]
        ba2 += etudiant[1]
        ba3 += etudiant[2]
        ma1 += etudiant[3]
        ma2 += etudiant[4]
        i += 1
    return([ba1/i, ba2/i, ba3/i, ma1/i, ma2/i])
    
print(locaux_possibles("geologie", 2))
print(moyenne_par_annee())





