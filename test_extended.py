import unittest
from math import pi
from main import normalized_power
class Extended(unittest.TestCase):
    def test_monotonic(self):
        values=[normalized_power(i*pi/200) for i in range(101)]
        self.assertTrue(all(a<=b for a,b in zip(values,values[1:])))
    def test_upper_bound(self):
        with self.assertRaises(ValueError): normalized_power(pi)
