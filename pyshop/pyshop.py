def import_stock(fichier):
    matrice = []
    with open(fichier, "r") as f:
        for i, ligne in enumerate(f, start=1):
            elements = ligne.strip().split(", ")
            elements[1] = int(elements[1])      # quantité
            elements[2] = float(elements[2])
            elements.insert(0, i)
            matrice.append(elements)    
    return matrice
    
def get_product_by_id(stock, i_d):
    for el in stock:
        if el[0] == i_d:
            tup = (el[1], el[2], el[3])
    return(tup)
        
def add_product(stock, produit):
    ligne = list(produit)
    ligne.insert(0, len(stock)+1)
    stock.append(ligne)
    
    return(stock)

def get_total_stock_value(stock):
    tot = 0
    for el in stock:
        tot += el[2] * el[3]
    return(tot)

def sort_product_by_price(stock):
    liste = []
    min_price = stock[0][3]
    for i in range(len(stock)):
        for j in range(len(stock)):
            if min_price > stock[j][3] and stock[j][3] not in liste:
                min_price = stock[j][3]
        liste.append(min_price)
            
    return(liste)



produit = ("blocnote", 30, 10)
stock = import_stock("fichier.txt")

#print(get_product_by_id(stock, 2))

print(add_product(stock, produit))
print(get_total_stock_value(stock))
print(sort_product_by_price(stock))