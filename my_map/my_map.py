import random

def create_map(size, trapsNbr) -> dict:
    my_map = {}
    
    if size < 2 and size > 100:
        return
    if trapsNbr >= size*size:
        return
    
    x = random.randint(1, size)
    y = random.randint(1, size)
    t = (y, x)
    while t in my_map:
        x = random.randint(1, size)
        y = random.randint(1, size)
        t = (y, x)
    my_map[(y, x)] = 1
    
    for i in range(trapsNbr):
        while t in my_map:
            x = random.randint(1, size)
            y = random.randint(1, size)
            t = (y, x)   
        my_map[(y, x)] = -1

    
    return(my_map)


def play_game(map_size, treasure_map):
    y, x = map(int, input().split())
    t = (y, x)
    while t not in treasure_map:
        y, x = map(int, input().split())
        t = (y, x)
    if treasure_map[t] == -1:
        return(False)
    return(True)

print(play_game(10 ,create_map(10, 10)))


