import unittest

from fixture import weighted_checksum


class WeightedChecksumTests(unittest.TestCase):
    def test_empty_sequence(self):
        self.assertEqual(weighted_checksum([]), 0)

    def test_order_changes_checksum(self):
        self.assertEqual(weighted_checksum([2, 3, 5]), 23)
        self.assertEqual(weighted_checksum([5, 3, 2]), 17)

    def test_modulo_bounds(self):
        self.assertEqual(weighted_checksum([200]), 6)
        self.assertEqual(weighted_checksum([-1]), 96)


if __name__ == '__main__':
    unittest.main()
