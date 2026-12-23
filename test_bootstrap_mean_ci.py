import unittest
from bootstrap_mean_ci import mean_interval


class BootstrapTests(unittest.TestCase):
    def test_constant(self):
        r = mean_interval([3, 3, 3], resamples=100)
        self.assertEqual((r["mean"], r["lower"], r["upper"]), (3, 3, 3))

    def test_seeded_repeatability(self):
        x = mean_interval([1, 2, 3, 4, 5], seed=19, resamples=100)
        self.assertEqual(x, mean_interval([1, 2, 3, 4, 5], seed=19, resamples=100))

    def test_range_and_sample_mean(self):
        r = mean_interval([-1, 2, 3, 8], resamples=200)
        self.assertEqual(r["mean"], 3)
        self.assertGreaterEqual(r["lower"], -1)
        self.assertLessEqual(r["upper"], 8)
        self.assertLessEqual(r["lower"], r["upper"])

    def test_higher_confidence(self):
        args = dict(observations=[0, 1, 2, 9], resamples=300, seed=2)
        a = mean_interval(confidence=.8, **args)
        b = mean_interval(confidence=.95, **args)
        self.assertLessEqual(b["lower"], a["lower"])
        self.assertGreaterEqual(b["upper"], a["upper"])

    def test_validation(self):
        for x, kwargs in [
            ([1], {}), ([1, float("inf")], {}), ([1, 2], {"confidence": 1}),
            ([1, 2], {"resamples": 10})
        ]:
            with self.subTest(x=x, kwargs=kwargs), self.assertRaises(ValueError):
                mean_interval(x, **kwargs)


if __name__ == "__main__":
    unittest.main()
