def words_by_length(fileName):
    dic = {}
    with open(fileName, "r") as f:
        for mot in f.read().split():
            if mot not in dic.values():
                if len(mot) in dic:
                    dic[len(mot)].append(mot.lower())
                else:
                    dic[len(mot)] = [mot.lower()]
    return(dic)
        
        
def file_histogram(fileName):
    dic = {}
    suivant = 0
    
    with open(fileName, "r") as f:
        for c in f.read():
            if c in dic:
                dic[c] += 1
            else:
                dic[c] = 1
    return(dic)
        
print(file_histogram("test.txt"))
print(words_by_length("test.txt"))
