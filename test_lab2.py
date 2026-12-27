import unittest

import calc
import conversion
import texte


class CalculTest(unittest.TestCase):
    def test_quatre_operations(self):
        attendus = {"+": 6.5, "-": 2.5, "*": 9, "/": 2.25}
        for signe, attendu in attendus.items():
            with self.subTest(signe=signe):
                obtenu = calc.effectuer_operation(4.5, 2, signe)
                self.assertEqual(obtenu, attendu)

    def test_refus_division_par_zero(self):
        self.assertRaises(ValueError, calc.effectuer_operation, 5, 0, "/")

    def test_refus_signe_inconnu(self):
        self.assertRaises(ValueError, calc.effectuer_operation, 5, 2, "^")


class TemperatureTest(unittest.TestCase):
    def test_eau_bouillante(self):
        self.assertAlmostEqual(conversion.en_fahrenheit(100), 212)
        self.assertAlmostEqual(conversion.en_celsius(212), 100)
        self.assertAlmostEqual(conversion.en_kelvin(100), 373.15)

    def test_moins_quarante(self):
        self.assertAlmostEqual(conversion.en_fahrenheit(-40), -40)


class PalindromeTest(unittest.TestCase):
    def test_reconnus(self):
        for phrase in ("Kayak", "Ésope reste ici et se repose", "12321"):
            with self.subTest(phrase=phrase):
                self.assertTrue(texte.verifier_palindrome(phrase))

    def test_rejetes(self):
        for phrase in ("Python", "", "!!"):
            with self.subTest(phrase=phrase):
                self.assertFalse(texte.verifier_palindrome(phrase))


if __name__ == "__main__":
    unittest.main()
