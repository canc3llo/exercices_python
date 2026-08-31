def options(grid, i, j) -> list:
    opt = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    for k in range(len(grid[i])):
        if grid[i][k] in opt:
            opt.remove(grid[i][k])
            
    for k in range(len(grid)):
        if grid[k][j] in opt:
            opt.remove(grid[k][j])
    
    row = (j // 3) * 3
    col = (i // 3) * 3
    
    for k in range(3):
        for l in range(3):
            if grid[col + k][row + l] in opt:
                opt.remove(grid[col + k][row + l])
    
    return(opt)


def naked_single(grid) -> tuple[bool, list]:
    while any(0 in row for row in grid):
        change = False
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 0:
                    pos = options(grid, i, j)
                    if len(pos) == 1:
                        grid[i][j] = pos[0]
                        change = True
        if not change:
            return(False, None)
                 
    return(True, grid)          
                


print(naked_single([[4, 0, 3, 0, 9, 6, 0, 1, 0],
              [0, 0, 2, 8, 0, 1, 0, 0, 3],
              [0, 1, 0, 0, 0, 0, 0, 0, 7],
              [0, 4, 0, 7, 0, 0, 0, 2, 6],
              [5, 0, 7, 0, 1, 0, 4, 0, 9],
              [1, 2, 0, 0, 0, 3, 0, 8, 0],
              [2, 0, 0, 0, 0, 0, 0, 7, 0],
              [7, 0, 0, 2, 0, 9, 8, 0, 0],
              [0, 6, 0, 1, 5, 0, 3, 0, 2]]))


print(naked_single([[0, 0, 6, 0, 4, 0, 1, 0, 0],
              [0, 5, 0, 0, 9, 0, 0, 6, 0],
              [8, 0, 0, 0, 0, 0, 0, 0, 5],
              [0, 0, 0, 3, 0, 4, 0, 0, 0],
              [3, 1, 0, 0, 0, 0, 0, 4, 8],
              [0, 0, 0, 8, 0, 7, 0, 0, 0],
              [6, 0, 0, 0, 0, 0, 0, 0, 9],
              [0, 2, 0, 0, 3, 0, 0, 5, 0],
              [0, 0, 1, 0, 5, 0, 7, 0, 0]]))