MINIMUM_CELSIUS = -273.15


def en_fahrenheit(celsius):
    return 32 + celsius * 9 / 5


def en_celsius(fahrenheit):
    ecart = fahrenheit - 32
    return ecart * 5 / 9


def en_kelvin(celsius):
    return celsius + 273.15


def afficher_menu():
    lignes = (
        "=== Conversion de températures ===",
        "1. Celsius → Fahrenheit et Kelvin",
        "2. Fahrenheit → Celsius et Kelvin",
    )
    print("\n".join(lignes))


def main():
    afficher_menu()
    option = input("Votre choix : ").strip()

    if option == "1" or option == "2":
        texte_saisi = input("Température : ").strip().replace(",", ".")
        try:
            temperature = float(texte_saisi)
        except ValueError:
            print("Saisie invalide, merci d'entrer un nombre.")
        else:
            if option == "2":
                temperature = en_celsius(temperature)

            if temperature < MINIMUM_CELSIUS:
                print("Impossible : température sous le zéro absolu.")
            else:
                print(f"{temperature:.2f}°C = "
                      f"{en_fahrenheit(temperature):.2f}°F = "
                      f"{en_kelvin(temperature):.2f}K")
    else:
        print("Choix invalide.")


if __name__ == "__main__":
    main()
