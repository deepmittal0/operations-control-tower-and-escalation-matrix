import unittest
from escalation import owner
class TestEscalation(unittest.TestCase):
    def test_zero(self): self.assertEqual(owner(0),"operations analyst")
    def test_below(self): self.assertEqual(owner(3.99),"operations analyst")
    def test_boundary(self): self.assertEqual(owner(4),"operations lead")
    def test_high(self): self.assertEqual(owner(24),"incident manager")
    def test_custom(self): self.assertEqual(owner(6,[(0,"a"),(5,"b")]),"b")
    def test_negative(self):
        with self.assertRaises(ValueError): owner(-1)
