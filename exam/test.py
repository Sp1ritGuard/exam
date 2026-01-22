import unittest
from main import find_min


class TestFindMin(unittest.TestCase):

    def test_integers_and_floats(self):
        data = [10, -3, 4.5, 2, -7.2, 0]
        self.assertEqual(find_min(data), -7.2)


if __name__ == "__main__":
    unittest.main()
