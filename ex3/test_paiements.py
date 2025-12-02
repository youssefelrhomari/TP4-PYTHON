import unittest
from paiements import CarteBancaire, PayPal, Crypto, Paiement

class TestSystemePaiement(unittest.TestCase):

    def test_montant_negatif(self):
        """Vérifie qu'on ne peut pas créer de paiement négatif"""
        with self.assertRaises(ValueError):
            CarteBancaire(-50, "1234567812345678", "123")

    def test_polymorphisme_cb(self):
        """Vérifie le format du message de la CB"""
        cb = CarteBancaire(100.0, "1111222233334444", "000")
        msg = cb.payer()
        self.assertIn("100.00 €", msg)
        self.assertIn("************4444", msg) 

    def test_polymorphisme_paypal(self):
        """Vérifie le format du message PayPal"""
        pp = PayPal(50.0, "test@mail.com", "token")
        msg = pp.payer()
        self.assertIn("test@mail.com", msg)

    def test_heritage(self):
        """Vérifie que les classes sont bien des enfants de Paiement"""
        c = Crypto(10, "wallet", "BTC")
        self.assertIsInstance(c, Paiement)

if __name__ == '__main__':
    unittest.main()