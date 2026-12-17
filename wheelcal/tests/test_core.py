import unittest
from wheelcal.core import calibrate, Speed


class TestEncoder(unittest.TestCase):
    def setUp(self):
        self.speed = Speed(*calibrate(2, 365, 367))
        self.assertIsNone(self.speed.update(0, 0, 0))

    def test_scale(self):
        self.assertEqual(calibrate(2, 365, 367), (2/365, 2/367))

    def test_roll(self):
        self.assertAlmostEqual(self.speed.update(2, 365, 367), 1)

    def test_reverse(self):
        self.assertAlmostEqual(self.speed.update(2, -365, -367), -1)

    def test_stop(self):
        self.speed.update(.25, 50, 50)
        self.assertEqual(self.speed.update(.5, 50, 50), 0)

    def test_irregular_sampling(self):
        self.assertIsNone(self.speed.update(.1, 10, 10))
        self.assertAlmostEqual(self.speed.update(.3, 365, 367), 2/.3)

    def test_clock(self):
        for t in (0, -1, float("nan")):
            with self.assertRaises(ValueError):
                self.speed.update(t, 0, 0)

    def test_invalid_roll(self):
        for args in [(0,1,1), (2,0,1), (2,1,-1)]:
            with self.assertRaises(ValueError):
                calibrate(*args)

    def test_window(self):
        with self.assertRaises(ValueError):
            Speed(1,1,0)
