

def smallest_average(person1: dict, person2: dict, person3: dict):
    total1 = 0
    total2 = 0
    total3 = 0
    for value in person1.values():
        if isinstance(value, int):
            total1 += value
    avg1 = total1 / 3
    for value in person2.values():
        if isinstance(value, int):
            total2 += value
    avg2 = total2 / 3
    for value in person3.values():
        if isinstance(value, int):
            total3 += value
    avg3 = total3 / 3
    if avg1 < avg2 and avg1 < avg3:
        return person1
    elif avg2 < avg1 and avg2 < avg3:
        return person2
    else:
        return person3

person1 = {"name": "Mary", "result1": 2, "result2": 3, "result3": 3}
person2 = {"name": "Gary", "result1": 5, "result2": 1, "result3": 8}
person3 = {"name": "Larry", "result1": 3, "result2": 1, "result3": 1}
print(smallest_average(person1, person2, person3))