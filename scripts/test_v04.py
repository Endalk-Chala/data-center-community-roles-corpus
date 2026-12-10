"""Synthetic tests only; no advertisement text or empirical results."""
import unittest
from build_units_v04 import split_units, suffix, sha1_short
from reliability_v04 import metric
class Tests(unittest.TestCase):
    def test_split(self):
        self.assertEqual(split_units("First duty; second duty. Third duty!"),
                         ["First duty;","second duty.","Third duty!"])
    def test_decimal(self):
        self.assertEqual(split_units("Use 2.5 units. Next."),["Use 2.5 units.","Next."])
    def test_abbreviation(self):
        self.assertEqual(split_units("Meet Dr. Smith. Next."),["Meet Dr. Smith.","Next."])
    def test_suffix(self):
        self.assertEqual([suffix(i) for i in (1,26,27)],["a","z","aa"])
    def test_kappa(self):
        self.assertEqual(metric([("1","1"),("0","0")]),(2,1.0,1.0))
        self.assertEqual(metric([("1","1"),("1","1")])[2],"undefined_constant")
        self.assertEqual(metric([]),(0,"",""))
        self.assertEqual(metric([("0","1"),("1","0")])[2],-1.0)
if __name__=="__main__": unittest.main()
