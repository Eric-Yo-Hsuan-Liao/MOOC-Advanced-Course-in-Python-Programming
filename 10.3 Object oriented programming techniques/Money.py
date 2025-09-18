

class Money:
    def __init__(self, euros: int, cents: int):
        self.__euros = euros
        self.__cents = cents

    def __retrieve(self):
        return self.__euros + (self.__cents/100)
    
    def __str__(self):
        return f'{self.__euros}.{self.__cents:02d} eur'
    
    def __eq__(self, another):
        return self.__retrieve() == another.__retrieve()
    
    def __lt__(self, another):
        return self.__retrieve() < another.__retrieve()
    
    def __gt__(self, another):
        return self.__retrieve() > another.__retrieve()
    
    def __ne__(self, another):
        return self.__retrieve() != another.__retrieve()

    def __add__(self, another: 'Money'):
        new_euros = self.__euros + another.__euros
        new_cents = self.__cents + another.__cents
        if new_cents >= 100:
            new_euros += 1
            new_cents = new_cents % 100
        new = Money(new_euros, new_cents)
        return new

    def __sub__(self, another: 'Money'):
        new_euros = self.__euros - another.__euros
        new_cents = self.__cents - another.__cents
        if new_cents <= 0:
            new_euros -= 1
            new_cents = new_cents % 100
        new = Money(new_euros, new_cents)
        if new.__euros >= 0:
            return new
        else:
            raise ValueError('A negative result is not allowed')


e1 = Money(4, 5)
e2 = Money(2, 95)

e3 = e1 + e2
e4 = e1 - e2

print(e3)
print(e4)

e5 = e2-e1

# print(e1)
# e1.__euros = 1000
# print(e1)