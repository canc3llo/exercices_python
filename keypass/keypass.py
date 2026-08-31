from typing import List, Dict

class keyPass:
    def __init__(self, code_pin: List[int]):
        self.key: List[int] = code_pin
        self.keyPass: Dict[str, str] = {}
        
    def add_password(self, app: str, mdp_en_clair: str):
        res = ""
        for i, c in enumerate(mdp_en_clair):
            res += chr(ord(c) + self.key[i % len(self.key)])
        self.keyPass[app] = res
    
    def remove_password(self, app: str):
        self.keyPass.pop(app, None)
        
    def get_password(self, app: str) -> str:
        mdp_clean = ""
        mdp = self.keyPass.get(app)
        for i, c in enumerate(mdp):
            mdp_clean += chr(ord(c) - self.key[i % len(self.key)])
        return(mdp_clean)
    
    def encrypt(self, mdp_en_clair: str) -> str:
        res = ""
        for i, c in enumerate(mdp_en_clair):
            res += chr(ord(c) + self.key[i % len(self.key)])
        return(res)
    
    def decrypt(self, mdp_encrypte: str) -> str:
        res = ""
        for i, c in enumerate(mdp_encrypte):
            res += chr(ord(c) - self.key[i % len(self.key)])
        return(res)
    
    def export_file(self, nom_fichier: str):
        f = open(nom_fichier, "w")
        for app, mdp in self.keyPass.items():
            f.write(f"{app} : {mdp}\n")
        f.close()
    
    def get_vulnerable_passwords(self, mot_de_passe: str) -> list[str]:
        liste_vul = []
        mdp = self.encrypt(mot_de_passe)
        for app, mdp_app in self.keyPass.items():
            if mdp == mdp_app:
                liste_vul.append(app)
        return(liste_vul)
        
""" 
ok = keyPass([1, 3, 3])
ok.add_password("Facebook", "123ULB")
ok.add_password("Twitter", "okok")
ok.add_password("TikTok", "okok")
ok.add_password("Instagram", "binks")
print(ok.keyPass)
print(ok.get_password("Instagram"))
ok.remove_password("Twitter")
print(ok.keyPass)
print(ok.encrypt("okok"))
print(ok.decrypt("pnrl"))
print(ok.get_vulnerable_passwords("okok"))
ok.export_file("test.txt")
"""

