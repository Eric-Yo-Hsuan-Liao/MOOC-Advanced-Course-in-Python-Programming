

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
        self.__total_items = 0
        self.__total_weight = 0
        self.__items = []
    
    def add_item(self, item: Item):
        if item.weight() + self.__total_weight <= self.__max_weight:
            self.__total_items += 1
            self.__total_weight += item.weight()
            self.__items.append(item.name())
    
    def print_items(self):
        return self.__items
    
    def weight(self):
        return self.__total_weight

    def __str__(self):
        if self.__total_items % 2 == 0:
            return f'{self.__total_items} items ({self.__total_weight} kg)'
        else:
            return f'{self.__total_items} item ({self.__total_weight} kg)'

book = Item("ABC Book", 2)
phone = Item("Nokia 3210", 1)
brick = Item("Brick", 4)

suitcase = Suitcase(5)
print(suitcase)

suitcase.add_item(book)
print(suitcase)

suitcase.add_item(phone)
print(suitcase)

suitcase.add_item(brick)
print(suitcase)