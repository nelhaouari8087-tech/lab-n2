nombre_entier = 42
nombre_reel = 3.14
mot = "Python"
booleen = True

for valeur in (nombre_entier, nombre_reel, mot, booleen):
    print(f"{valeur} → {type(valeur)}")

saisie = input("Quel âge as-tu ? ")
print(f"Tu as saisi : {saisie} → {type(saisie)}")
try:
    annees = int(saisie)
except ValueError:
    print("Saisie invalide, merci d'entrer un entier.")
else:
    print(f"Après conversion : {annees} → {type(annees)}")
    dans_cinq_ans = annees + 5
    print(f"Dans 5 ans tu auras {dans_cinq_ans} ans.")

compteur = 10
ancien_id = id(compteur)
compteur += 5
meme_objet = id(compteur) == ancien_id
print(f"nombre : {compteur} | même objet ? {meme_objet}")

chiffres = [1, 2, 3]
ancien_id = id(chiffres)
chiffres.append(4)
meme_objet = id(chiffres) == ancien_id
print(f"liste : {chiffres} | même objet ? {meme_objet}")

conversions = (float("7.5"), str(1234), int(3.99), round(3.99))
print(*conversions)
print(bool("False"))
print(isinstance(nombre_entier, int))
