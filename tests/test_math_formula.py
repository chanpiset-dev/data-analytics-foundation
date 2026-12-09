import unittest

from math_formula import latex_numeric_value, matches_rmse_formula


class Figure54FormulaEquivalenceTests(unittest.TestCase):
    def test_accepts_slash_and_fraction_notation(self):
        equivalent = (
            r"\sqrt{(2t^2+(9-2t)^2)/3}",
            r"\sqrt{\frac{2t^2+(9-2t)^2}{3}}",
            r"\sqrt{\dfrac{2t^2+(9-2t)^2}{3}}",
            r"\sqrt{\tfrac{2t^2+(9-2t)^2}{3}}",
            r"\mathrm{RMSE}(t)=\sqrt{\left(2t^2+(9-2t)^2\right)/3}",
            r"((2t^2+(9-2t)^2)/3)^{1/2}",
        )
        for source in equivalent:
            with self.subTest(source=source):
                self.assertTrue(matches_rmse_formula(source))

    def test_rejects_a_different_curve(self):
        self.assertFalse(matches_rmse_formula(r"\sqrt{(2t^2+(9-2t)^2)/2}"))

    def test_evaluates_known_midpoint(self):
        value = latex_numeric_value(r"\sqrt{\frac{2t^2+(9-2t)^2}{3}}", 1.5)
        self.assertAlmostEqual(value, 3.6742346141747673, places=12)

    def test_rejects_unsupported_commands(self):
        self.assertFalse(matches_rmse_formula(r"\sqrt{\unknown{t}}"))


if __name__ == "__main__":
    unittest.main()
