import unittest
from desconto import calcular_desconto

class TestCalculoDesconto(unittest.TestCase):
    
    def test_sem_desconto(self):
        self.assertEqual(calcular_desconto(50), 50)
    
    def test_com_desconto(self):
        self.assertEqual(calcular_desconto(150), 135.0)

if __name__ == '__main__':
    unittest.main()
    
    
    