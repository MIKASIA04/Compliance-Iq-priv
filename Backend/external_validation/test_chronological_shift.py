import unittest
import numpy as np
from external_validation.audit_chronological_shift import psi

class TestChronologicalShift(unittest.TestCase):
    def test_identical_distributions_have_zero_psi(self):
        values=np.asarray([0,1,2,3,4,5,6,7,8,9],dtype=float)
        self.assertAlmostEqual(psi(values,values),0.0,places=10)

    def test_shifted_distribution_has_positive_psi(self):
        train=np.asarray([0,1,2,3,4,5,6,7,8,9],dtype=float)
        test=np.asarray([10,11,12,13,14,15,16,17,18,19],dtype=float)
        self.assertGreater(psi(train,test),0.0)

if __name__ == "__main__":
    unittest.main()
