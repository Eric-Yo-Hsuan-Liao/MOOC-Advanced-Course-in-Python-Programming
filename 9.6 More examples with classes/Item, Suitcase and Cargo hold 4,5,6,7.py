

class Item:
    def __init__(self, name: str, weight: int):
        self.__name = name
        self.__weight = weight
    
    def name(self):
        return self.__name
    
    def weight(self):
        return self.__weight
    
    def __str__(self):
        return f'{self.__name} ({self.__weight} kg)'

class Suitcase:
    def __init__(self, max_weight: int):
        self.__max_weight = max_weight
        self.__items = []
    
    def add_item(self, item: Item):
        if len(self.__items) == 0:
            if item.weight() <= self.__max_weight:
                self.__items.append(item)
        else:
            summed = 0
            for i in self.__items:
                summed += i.weight()
            if item.weight() + summed <= self.__max_weight:
                self.__items.append(item)
    
    def print_items(self):
        for i in self.__items:
            print(f'{i.name()} ({i.weight()} kg)')
    
    def weight(self):
        total = 0
        for i in self.__items:
            total += i.weight()
        return total

    def heaviest_item(self):
        if len(self.__items) == 0:
            return None
        else:
            heaviest = 0
            heaviest_item = self.__items[0]
            for i in self.__items:
                if i.weight() > heaviest:
                    heaviest = i.weight()
                    heaviest_item = i
        return heaviest_item


class CargoHold:
    def __init__(self, max_weight: int):
        self.__max_weight = max_weight
        self.__suitcases = []
        self.__weight_left = max_weight
    
    def add_suitcase(self, suitcase: Suitcase):
        if suitcase.weight() <= self.__max_weight:
            self.__suitcases.append(suitcase)
            self.__weight_left -= suitcase.weight()
    
    def print_items(self):
        for i in self.__suitcases:
            i.print_items()
    
    def __str__(self):
        return f'{len(self.__suitcases)} suitcases, space for {self.__weight_left} kg'


book = Item("ABC Book", 2)
phone = Item("Nokia 3210", 1)
brick = Item("Brick", 4)

adas_suitcase = Suitcase(10)
adas_suitcase.add_item(book)
adas_suitcase.add_item(phone)

peters_suitcase = Suitcase(10)
peters_suitcase.add_item(brick)

cargo_hold = CargoHold(1000)
cargo_hold.add_suitcase(adas_suitcase)
cargo_hold.add_suitcase(peters_suitcase)

print("The suitcases in the cargo hold contain the following items:")
cargo_hold.print_items()




