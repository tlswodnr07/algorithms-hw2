import unittest

from src.hash_table import HashTable


class HashTableResizeBoundaryTests(unittest.TestCase):
    def test_resizes_only_above_default_load_factor(self):
        table = HashTable(initial_capacity=4)
        entries = (("a", 1), ("e", 2), ("b", 3), ("c", 4))
        for key, value in entries[:3]:
            table[key] = value

        self.assertEqual(len(table), 3)
        self.assertEqual(table.capacity, 4)

        table["c"] = 4

        self.assertEqual(len(table), 4)
        self.assertEqual(table.capacity, 8)
        for key, value in entries:
            self.assertEqual(table[key], value)
