import unittest
from gilded_rose import Item, update_items


class GildedRoseTest(unittest.TestCase):
    def test_aged_brie(self):
        items = [Item("Aged Brie", 0, 0)]
        update_items(items)
        self.assertEqual("Aged Brie", items[0].name)
        self.assertEqual(2, items[0].quality)


if __name__ == '__main__':
    unittest.main()
