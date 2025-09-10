
class NumberStats:
    def __init__(self):
        self.numbers = 0
        self.total = 0
    
    def add_number(self, number: int):
        self.total += number
        self.numbers += 1

    def count_numbers(self):
        return self.numbers
    
    def get_sum(self):
        if self.numbers == 0:
            return 0
        else:
            return self.total

    def average(self):
        if self.numbers == 0:
            return 0
        else:
            self.avg = self.total / self.numbers
            return self.avg



stats = NumberStats()
evens = NumberStats()
odds = NumberStats()
print('Please type in integer numbers:')
while True:
    user = int(input(''))
    if user == -1:
        break
    else:
        if user % 2 == 0:
            evens.add_number(user)
        elif user % 2 == 1:
            odds.add_number(user)
        stats.add_number(user)
print("Sum of numbers:", stats.get_sum())
print("Mean of numbers:", stats.average())
print("Sum of even numbers:", evens.get_sum())
print("Sum of odd numbers:", odds.get_sum())
