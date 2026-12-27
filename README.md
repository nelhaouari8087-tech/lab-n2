# Lab 2 : manipuler les variables et les types

Ce dépôt regroupe mes exercices sur les types de base de Python : les conversions, la gestion des erreurs de saisie et le traitement de texte.

## Organisation

- `lab2_variables.py` : affiche les types, convertit un âge et compare un entier (immuable) à une liste (mutable).
- `calc.py` : calculatrice pour `+ - * /`. Elle redemande un nombre incorrect, refuse la division par zéro et permet d'enchaîner les calculs.
- `conversion.py` : convertit depuis les Celsius ou les Fahrenheit et refuse les valeurs sous le zéro absolu.
- `texte.py` : longueur, majuscules, minuscules, texte inversé et détection de palindrome.
- `test_lab2.py` : tests unitaires.
- `.github/workflows/tests.yml` : lance les tests à chaque `push`.

## Démarrage

Il suffit d'avoir Python 3.8 ou une version plus récente.

```bash
python lab2_variables.py
python calc.py
python conversion.py
python texte.py
```

## Fonctionnement

- `calc.py` lit deux nombres et un opérateur, calcule, puis propose de recommencer. La virgule est acceptée comme séparateur décimal.
- `conversion.py` demande le sens de conversion, ramène la valeur en Celsius, puis calcule les autres unités.
- `texte.py` retire les accents, les espaces et la ponctuation avant de tester le palindrome.

## Exemples

![Exemple de calculatrice](assets/calc.svg)

![Exemple de conversion](assets/conversion.svg)

![Exemple d'analyse de texte](assets/texte.svg)

## Tests

```bash
python -m unittest -v
```

Les 7 tests couvrent les quatre opérations, les erreurs, les conversions et les palindromes.

## À retenir

- `input()` donne une chaîne, qu'il faut convertir avant tout calcul.
- Une conversion impossible avec `int()` ou `float()` provoque une `ValueError`.
- Modifier un entier crée un nouvel objet, alors que `append()` garde la même liste.
- `bool("False")` vaut `True` car la chaîne n'est pas vide.
