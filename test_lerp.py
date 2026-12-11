import unittest
import lerp as m

class T(unittest.TestCase):
    def test_quarter(self):
        self.assertAlmostEqual(m.lerp(0.0, 10.0, 0.25), 2.5)

    def test_ends(self):
        self.assertEqual(m.lerp(2.0, 5.0, 0.0), 2.0)
        self.assertEqual(m.lerp(2.0, 5.0, 1.0), 5.0)

    def test_outside(self):
        with self.assertRaises(ValueError):
            m.lerp(0.0, 1.0, 1.2)


    def test_smoothstep_mid(self):
        self.assertAlmostEqual(m.smoothstep(0.0, 10.0, 0.5), 5.0)

if __name__ == "__main__":
    unittest.main()
