def ajout_des_plaques_du_jour(dossier_imma, attribution):
    for nr, plaque in attribution:
        if nr in dossier_imma:
            dossier_imma[nr].insert(0, plaque)
        else:
            dossier_imma[nr] = [plaque, 10]

    print(dossier_imma)



dossier_imma = {
880412234980 : ["1 EOS 234", "1 SOS 567", 5],
991111098452 : ["7 FBI 666", 2]
}

attribution = [(991111098452, "1 AMC 301"), (991111098469, "2 ZEB 123")]
ajout_des_plaques_du_jour(dossier_imma, attribution)