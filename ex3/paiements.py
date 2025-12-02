from abc import ABC, abstractmethod
from typing import List

# --- Classe Abstraite ---
class Paiement(ABC):
    def __init__(self, montant: float):
        if montant <= 0:
            raise ValueError("Le montant du paiement doit être positif.")
        # Attribut protégé (indiqué par l'underscore _)
        self._montant = montant

    @abstractmethod
    def payer(self) -> str:
        """Méthode abstraite qui devra être implémentée par les enfants"""
        pass

# --- Sous-classes ---

class CarteBancaire(Paiement):
    def __init__(self, montant: float, numero: str, cvv: str):
        super().__init__(montant)
        # Validation simple (contrainte demandée)
        if len(numero) != 16 or not numero.isdigit():
            raise ValueError("Numéro de carte invalide (doit contenir 16 chiffres).")
        
        self.numero = numero
        self.cvv = cvv

    def payer(self) -> str:
        # On masque le numéro pour la sécurité (ex: ************1234)
        num_masque = "*" * 12 + self.numero[-4:]
        return f"Traitement Carte Bancaire {num_masque} : débit de {self._montant:.2f} €"

class PayPal(Paiement):
    def __init__(self, montant: float, email: str, token: str):
        super().__init__(montant)
        if "@" not in email:
            raise ValueError("Adresse email invalide.")
            
        self.email = email
        self.token = token

    def payer(self) -> str:
        return f"Traitement PayPal (compte {self.email}) : débit de {self._montant:.2f} €"

class Crypto(Paiement):
    def __init__(self, montant: float, wallet_id: str, reseau: str):
        super().__init__(montant)
        self.wallet_id = wallet_id
        self.reseau = reseau

    def payer(self) -> str:
        # Exemple de logique spécifique : frais de gaz pour Ethereum
        frais = " (frais de gaz inclus)" if self.reseau == "ETH" else ""
        return f"Transfert Crypto sur {self.reseau}{frais} vers {self.wallet_id[:6]}... : {self._montant:.2f} €"

# --- Fonction Utilitaire (Polymorphisme pur) ---
def traiter_paiements(liste_paiements: List[Paiement]):
    print("--- Démarrage de la séquence de paiement ---")
    for p in liste_paiements:
        
        try:
            message = p.payer()
            print(f"[SUCCÈS] {message}")
        except Exception as e:
            print(f"[ERREUR] Échec du paiement : {e}")

# --- Programme Principal ---
if __name__ == "__main__":
    try:
        # Création d'une collection hétérogène
        panier = [
            CarteBancaire(49.99, "1234567812345678", "123"),
            PayPal(12.50, "client@example.com", "ABC-TOKEN"),
            Crypto(1500.00, "0x123abc...", "BTC"),
            CarteBancaire(9.99, "9876543210987654", "456"),
            Crypto(200.00, "0x999eth...", "ETH")
        ]

        traiter_paiements(panier)

        # Test d'une erreur de validation (montant négatif)
        p_erreur = CarteBancaire(-10, "123", "111") 

    except ValueError as e:
        print(f"Erreur de configuration : {e}")