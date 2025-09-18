

class SimpleDate:
    def __init__(self, day: int, month: int, year: int):
        self.day = day
        self.month = month
        self.year = year
    
    def __str__(self):
        return f'{self.day}.{self.month}.{self.year}'
    
    def __lt__(self, another):
        if self.year == another.year:
            if self.month == another.month:
                return self.day < another.day
            else:
                return self.month < another.month
        else:
            return self.year < another.year
    
    def __gt__(self, another):
        if self.year == another.year:
            if self.month == another.month:
                return self.day > another.day
            else:
                return self.month > another.month
        else:
            return self.year > another.year
    
    def __eq__(self, another):
        return (self.year == another.year) and (self.month == another.month) and (self.day == another.day)
    
    def __ne__(self, another):
        if self.year == another.year:
            if self.month == another.month:
                if self.day == another.day:
                    return self.day != another.day
        else:
            return self.year != another.year
    
    def __add__(self, another: int):
        new_days = self.day + another
        if new_days <= 30:
            new_date = SimpleDate(new_days, self.month, self.year)
            return new_date
        else:
            new_months = round(another / 30, 0)
            new_months = int(new_months)
            new_days = another % 30
            total_days = self.day + new_days
            total_days = total_days % 30
            total_months = new_months + self.month
            if total_months > 12:
                new_years = round(total_months / 12, 0)
                more_months = total_months % 12
                final_year = self.year + new_years
                final_year = int(final_year)
                final_months = total_months + more_months
                final_months = final_months % 12
                new_date = SimpleDate(total_days, final_months, final_year)
                return new_date
            else:
                new_date = SimpleDate(total_days, total_months, self.year)
                return new_date

    def __sub__(self, other: 'SimpleDate'):
        # for self
        s_totaldays = (self.year * 360) + (self.month * 30) + self.day
        o_totaldays = (other.year * 360) + (other.month * 30) + other.day
        difference = abs(s_totaldays - o_totaldays)
        return difference


d1 = SimpleDate(4, 10, 2020)
d2 = SimpleDate(2, 11, 2020)
d3 = SimpleDate(28, 12, 1985)

print(d2-d1)
print(d1-d2)
print(d1-d3)