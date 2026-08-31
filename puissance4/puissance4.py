def check(grille, i, j) -> bool:
    direction = [(0, 1), (1, 0), (1, 1), (1, -1)]
    joueur = grille[j][i]
    
    for a, b in direction:
        dj, di = j, i
        for c in range(3):
            dj += a
            di += b
            if dj < 0 or dj > 5 or di < 0 or di > 6:
                break
            if joueur != grille[dj][di]:
                break
        else:
            return(True)
    return(False)
    

def gagnant(grille) -> str:

    for j in range(6):
        for i in range(7):
            if grille[j][i] != 'V':
                if check(grille, i, j) == True:
                    return(grille[j][i])
    return(None)


print(gagnant([['V', 'V', 'V', 'J', 'R', 'R', 'J'],
         ['V', 'V', 'V', 'R', 'J', 'R', 'R'],
         ['V', 'V', 'V', 'V', 'R', 'J', 'J'],
         ['V', 'V', 'V', 'V', 'V', 'V', 'J'],
         ['V', 'V', 'V', 'V', 'V', 'V', 'V'],
         ['V', 'V', 'V', 'V', 'V', 'V', 'V']]))

    