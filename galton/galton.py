N_LEVEL = 10
list_result = [0] * (N_LEVEL+ 1)

def galton(level, position, nb_billes, list_result):
    if level == N_LEVEL:
        indice = position - int(N_LEVEL * (N_LEVEL + 1) / 2)
        list_result[indice] += nb_billes
    else:
        nb_g = nb_billes//2
        nb_d = nb_billes - nb_g
        pos_g = position + level + 1
        pos_d = position + level + 2
        galton(level + 1, pos_g, nb_g, list_result)
        galton(level + 1, pos_d, nb_d, list_result)


galton(0, 0, 4096, list_result)
print(list_result)