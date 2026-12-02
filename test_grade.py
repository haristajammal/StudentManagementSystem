import unittest
from grade import calculate_grade


class TestGrade(unittest.TestCase):

    # Normal value test
    def test_normal_mark(self):
        self.assertEqual(calculate_grade(85), "A")

    # Boundary value test
    def test_boundary_mark(self):
        self.assertEqual(calculate_grade(80), "A")

    # Invalid value test
    def test_invalid_mark(self):
        with self.assertRaises(ValueError):
            calculate_grade(120)


if __name__ == "__main__":
    unittest.main()