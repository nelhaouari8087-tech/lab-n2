def effectuer_operation(x, y, signe):
    if signe not in ("+", "-", "*", "/"):
        raise ValueError(f"opérateur inconnu « {signe} »")
    if signe == "/" and y == 0:
        raise ValueError("division par zéro impossible")

    if signe == "+":
        resultat = x + y
    elif signe == "-":
        resultat = x - y
    elif signe == "*":
        resultat = x * y
    else:
        resultat = x / y
    return resultat


def demander_nombre(invite):
    nombre = None
    while nombre is None:
        texte_saisi = input(invite).strip().replace(",", ".")
        try:
            nombre = float(texte_saisi)
        except ValueError:
            print("  Saisie invalide, merci d'entrer un nombre.")
    return nombre


def main():
    print("=== Mini-calculatrice ===")
    while True:
        x = demander_nombre("Premier nombre : ")
        signe = input("Opération (+, -, *, /) : ").strip()
        y = demander_nombre("Deuxième nombre : ")

        try:
            resultat = effectuer_operation(x, y, signe)
        except ValueError as probleme:
            print(f"  Erreur : {probleme}.")
        else:
            print(f"  {x:g} {signe} {y:g} = {resultat:g}")

        reponse = input("Autre calcul ? (o/n) ").strip().lower()
        if reponse != "o":
            break
    print("À bientôt !")


if __name__ == "__main__":
    main()
