def check_ch(ligne) -> bool:
    return len(ligne) == len(set(ligne))

def check_rows(grid) -> bool:
    ligne = []
    
    for e in range(9):
        ligne = grid[e]
        if check_ch(ligne) == False:
            return(False) 
    return(True)
   
   
def check_cols(grid) -> bool:
    ligne = []
    for i in range(9):
        for j in range(9):
            ligne.append(grid[j][i])
        if check_ch(ligne) == False:
            return(False)
        ligne = []
    return(True)


def check_regions(grid) -> bool:
    ligne = []
    for a in range(3):
        for b in range(3):
            ligne = []
            for c in range(3):
                for d in range(3):
                    ligne.append(grid[c + 3 * a][d + 3 * b])
            if check_ch(ligne) == False:
                return(False)
    return(True)


def check_sudoku(grid) -> bool:
    if not check_rows(grid):
        return False
    if not check_cols(grid):
        return False
    if not check_regions(grid):
        return False
    return True

    