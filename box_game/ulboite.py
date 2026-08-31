#Angheben Gaetan 634213

from sys import argv
from getkey import getkey
        

def move(game: dict, direction: str) -> bool:
    x, y = game["player"]

    if direction == 'UP':
        target = (x, y-1)
        next_pos = (x, y-2)
    elif direction == 'DOWN':
        target = (x, y+1)
        next_pos = (x, y+2)
    elif direction == 'LEFT':
        target = (x-1, y)
        next_pos = (x-2, y)
    elif direction == 'RIGHT':
        target = (x+1, y)
        next_pos = (x+2, y)
    else:
        return(False)

    tx, ty = target
    
    #collision mur
    if game["room"][ty][tx] == '#':
        return(False)
    
    #deplacement box
    if target in game["boxes"]:
        nx, ny = next_pos
        if game["room"][ny][nx] != '#' and next_pos not in game["boxes"]:
            game["boxes"].remove(target)
            game["boxes"].add(next_pos)
            game["player"] = target
            return(True)
        else:
          return(False)
    #deplacement player
    else:
        game["player"] = target
        return(True)


def get_game_str(game: dict) -> str:
    map_s = ""
    m = game["room"]
    
    for i, line in enumerate(m):
        for j, valeur in enumerate(line):
            pos = (j, i)
            if pos in game["boxes"] and valeur == 'o':
                map_s += '0'
            elif game["player"] == pos:
                map_s += 'J'
            elif pos in game["boxes"]:
                map_s += '@'
            else:
                map_s += valeur
        map_s += "\n"
        
    return(map_s)

def parse_game(game_file_path: str) -> dict:
    matrix = []
    ligne = []
    game = {
    "boxes": set(),  
    "player": None,   
    "room": []          
    }
    
    with open(game_file_path, 'r', encoding='utf-8') as f:
        contenu = f.read()
        for c in contenu:
            if c == "\n":
                matrix.append(ligne)
                ligne= []  
            else:
                ligne.append(c)            
    if ligne:
        matrix.append(ligne)   
                
    for i, line in enumerate(matrix):
        for j, valeur in enumerate(line):
            if valeur == 'J':
                game["player"] = (j, i)
                matrix[i][j] = '.'
            elif valeur == '@':
                game["boxes"].add((j, i))
                matrix[i][j] = '.'
            elif valeur == '0':
                game["boxes"].add((j, i))
                matrix[i][j] = 'o'
                
    game["room"] = matrix
    return(game)

def is_win(game: dict) -> bool:
    for i, line in enumerate(game["room"]):
        for j, valeur in enumerate(line):
            if valeur == 'o':
                if (j, i) not in game["boxes"]:
                    return False
    return True


def play_game(game: dict) -> None:
    print()
    print("Welcome to the ULBox game!")
    print("Use arrow keys to move the player (J) and push boxes (@) onto goals (o).")
    print("Press ESCAPE to exit the game.")
    print()
    print(get_game_str(game))
    while(1):
        k = getkey()
        if k == "ESCAPE":
            break
        move(game, k)
        print(get_game_str(game))
        if (is_win(game)):
            print("Congratulation! You won!")
            break
    

def main():
    if len(argv) != 2:
        print("Need ONE map")
        exit(1)
    fichier = argv[1]
    game = parse_game(fichier)
    play_game(game)

if __name__ == "__main__":
    main()
