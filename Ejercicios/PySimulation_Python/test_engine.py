import unittest
from engine import solve,defaults
class Tests(unittest.TestCase):
    def test_all(self):
        for i in range(6):
            rows,note,chart=solve(i,defaults(i)); self.assertTrue(rows and note and chart)
    def test_descriptive(self):
        r,_,_=solve(0,defaults(0)); self.assertAlmostEqual(r[0][2],6); self.assertAlmostEqual(r[1][2],2.5)
    def test_queue(self):
        r,_,_=solve(2,defaults(2)); self.assertAlmostEqual(r[4][2],8); self.assertAlmostEqual(r[3][2],12)
    def test_invalid(self):
        d=defaults(2);d['mu']='5';self.assertRaises(ValueError,solve,2,d)
if __name__=='__main__':unittest.main()
