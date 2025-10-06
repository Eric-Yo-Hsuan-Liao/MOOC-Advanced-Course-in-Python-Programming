

products = [("banana", 5.95, 12), ("apple", 3.95, 3), ("orange", 4.50, 2), ("watermelon", 4.95, 22), ("kale", 0.99, 1)]


def search(products: list, criterion: callable):
    new_list = []
    for product in products:
        if criterion(product):
            new_list.append(product)
    return new_list


for product in search(products, lambda t: t[2]>10):
    print(product)