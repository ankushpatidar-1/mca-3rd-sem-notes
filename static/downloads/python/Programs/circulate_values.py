def circulate_right(values):
    if not values:
        return []
    return values[-1:] + values[:-1]

numbers = [10, 20, 30, 40]
print("Before:", numbers)
print("After:", circulate_right(numbers))
