import unittest
from statistics import mean, median

class LossTest(unittest.TestCase):
    def test_minimizers(self):
        for v in range(5, 21):
            x = [1, 2, 3, 4, v]
            for p, a in [(1, median(x)), (2, mean(x))]:
                loss = lambda t: sum(abs(b-t)**p for b in x)/len(x)
                for i in range(201):
                    self.assertLessEqual(loss(a), loss(i/10)+1e-10)

    def test_even_median_interval(self):
        x = [1, 2, 4, 9]
        self.assertEqual(sum(abs(b-2) for b in x), sum(abs(b-4) for b in x))
