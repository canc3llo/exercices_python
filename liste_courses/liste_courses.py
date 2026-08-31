def acheter(liste_courses):
    tot = 0
    with open("produits.txt", "r") as f:
        mots = f.read()
        mots = mots.replace(",", "\n")
        mots = mots.split()
        
        for i in range(0, len(mots), 3):
            for j in range(len(liste_courses)):
                produit, nbr = liste_courses[j]
                if produit == mots[i]:
                    mots[i+1] = int(mots[i+1]) - nbr
                    tot += float(mots[i+2])
                    
        for i in range(len(mots)):
            mots[i] = str(mots[i])
        
    with open("produits_new.txt", "w") as f:
        for i, mot in enumerate(mots):
            f.write(mot)
            if ((i+1) % 3 == 0):
                f.write("\n")
            else:
                f.write(", ")
    print(tot)
        
                        
                


acheter([("pomme", 5), ("poire", 2), ("pain", 1)])