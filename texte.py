from unicodedata import normalize


def simplifier(phrase):
    lettres = []
    for caractere in normalize("NFD", phrase.lower()):
        if caractere.isalnum():
            lettres.append(caractere)
    return "".join(lettres)


def verifier_palindrome(phrase):
    lettres = simplifier(phrase)
    if not lettres:
        return False
    return lettres == "".join(reversed(lettres))


def main():
    print("=== Analyse de texte ===")
    phrase = input("Entrez un mot ou une phrase : ")

    if verifier_palindrome(phrase):
        verdict = "oui"
    else:
        verdict = "non"

    rapport = {
        "Longueur": len(phrase),
        "Majuscules": phrase.upper(),
        "Minuscules": phrase.lower(),
        "Inversé": "".join(reversed(phrase)),
        "Palindrome": verdict,
        "Original": f"{phrase} (inchangé)",
    }
    for titre, contenu in rapport.items():
        print(f"{titre:<11}: {contenu}")


if __name__ == "__main__":
    main()
