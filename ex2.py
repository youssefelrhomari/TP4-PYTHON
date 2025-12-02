from abc import ABC, abstractmethod
import math
import unittest

# --- 1. Le Mixin (Extension : Gestion de la couleur) ---
class ColorMixin:
    def __init__(self, couleur="Blanc"):
        self.couleur = couleur

# --- 2. La Classe Abstraite ---
class Forme(ABC):
    @abstractmethod
    def aire(self):
        pass

    def __str__(self):
        info_couleur = f" [{self.couleur}]" if hasattr(self, 'couleur') else ""
        return f"{self.__class__.__name__}{info_couleur} – aire : {self.aire():.2f}"

# --- 3. Les Formes Concrètes ---

class Cercle(Forme, ColorMixin):
    def __init__(self, rayon, couleur="Rouge"):
        ColorMixin.__init__(self, couleur) 
        self.rayon = rayon

    def aire(self):
        return math.pi * self.rayon ** 2

class Rectangle(Forme, ColorMixin):
    def __init__(self, largeur, hauteur, couleur="Bleu"):
        ColorMixin.__init__(self, couleur)
        self.largeur = largeur
        self.hauteur = hauteur

    def aire(self):
        return self.largeur * self.hauteur

class Triangle(Forme): 
    def __init__(self, base, hauteur):
        self.base = base
        self.hauteur = hauteur

    def aire(self):
        return 0.5 * self.base * self.hauteur

# Extension : Le Carré hérite de Rectangle (car un carré EST un rectangle spécial)
class Carre(Rectangle):
    def __init__(self, cote, couleur="Vert"):
        super().__init__(cote, cote, couleur)

# --- 4. Tests Unitaires (Extension : Vérification automatique) ---
class TestFormes(unittest.TestCase):
    
    def test_aire_rectangle(self):
        r = Rectangle(4, 5)
        self.assertEqual(r.aire(), 20)

    def test_aire_cercle(self):
        c = Cercle(3)
        self.assertAlmostEqual(c.aire(), 28.2743, places=4)

    def test_carre_logique(self):
        k = Carre(4)
        self.assertEqual(k.aire(), 16)
        self.assertEqual(k.largeur, 4)
        self.assertEqual(k.hauteur, 4)

# --- 5. Exécution ---
if __name__ == "__main__":
    # Partie Affichage
    print("--- Démonstration des Formes ---")
    formes = [
        Cercle(3),               
        Rectangle(4, 5, "Jaune"),
        Triangle(6, 2),         
        Carre(4)                 
    ]

    for f in formes:
        print(f)

    print("\n--- Exécution des Tests Unitaires ---")
    
    unittest.main(argv=[''], exit=False)