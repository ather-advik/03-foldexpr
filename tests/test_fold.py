import unittest
from src.fold import fold
class Fold(unittest.TestCase):
 def test_arithmetic(self): self.assertEqual(fold('2 + 3 * 4'),'14')
 def test_variable_boundary(self): self.assertEqual(fold('x + 2 * 3'),'x + 6')
 def test_division_by_zero_retained(self): self.assertIn('/',fold('1 / 0'))
 def test_calls_rejected(self):
  with self.assertRaises(ValueError): fold('__import__("os")')
 def test_power(self): self.assertEqual(fold('2 ** 5'),'32')
if __name__=='__main__': unittest.main()
