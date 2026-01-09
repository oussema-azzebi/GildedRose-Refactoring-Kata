from abc import ABC, abstractmethod
from typing import List


class Item:
    """
    Class to represent a single item of the GildedRose
    """
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)


class ItemUpdater(ABC):
    """
    Abstract class that updates the quality of the GildedRose
    """
    def __init__(self, item: Item):
        self.item = item

    @abstractmethod
    def update_quality(self):
        pass


class AgedBrieUpdater(ItemUpdater):
    """
    Class to update 'Aged Brie' item
    """
    def __init__(self, item: Item):
        super().__init__(item)

    def update_quality(self) -> None:
        if self.item.quality < 50:
            self.item.quality += 1
        self.item.sell_in -= 1
        if self.item.sell_in < 0 and self.item.quality < 50:
            self.item.quality += 1


class BackstageUpdater(ItemUpdater):
    """
    Class to update 'Backstage passes to a TAFKAL80ETC' item
    """
    def __init__(self, item: Item):
        super().__init__(item)

    def update_quality(self) -> None:
        if self.item.quality < 50:
            self.item.quality += 1
            if self.item.sell_in < 11:
                self.item.quality += 1
            if self.item.sell_in < 6:
                self.item.quality += 1

            self.item.quality = min(50, self.item.quality)

        self.item.sell_in -= 1
        if self.item.sell_in < 0:
            self.item.quality = 0


class NormalItemUpdater(ItemUpdater):
    """
        class to update other item
        Tous sauf Sulfuras, Hand of Ragnaros
    """
    def __init__(self, item: Item):
        super().__init__(item)

    def update_quality(self) -> None:
        if self.item.quality > 0:
            self.item.quality -= 1
        self.item.sell_in -= 1
        if self.item.sell_in < 0 and self.item.quality > 0:
                self.item.quality -= 1


class SulfurasUpdater(ItemUpdater):
    """
    Class to update 'Sulfuras, Hand of Ragnaros' item
    """
    def update_quality(self):
        pass


def get_updater(item: Item) -> ItemUpdater:
    if item.name == "Aged Brie":
        return AgedBrieUpdater(item)
    if item.name == "Backstage passes to a TAFKAL80ETC concert":
        return BackstageUpdater(item)
    if item.name == "Sulfuras, Hand of Ragnaros":
        return SulfurasUpdater(item)
    return NormalItemUpdater(item)

def update_items(items: List[Item]) -> None:
    for item in items:
        updater = get_updater(item)
        updater.update_quality()