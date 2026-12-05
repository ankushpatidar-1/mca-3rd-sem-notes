def bubble_sort(values):
    values = values.copy()
    for end in range(len(values) - 1, 0, -1):
        swapped = False
        for j in range(end):
            if values[j] > values[j + 1]:
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True
        if not swapped:
            break
    return values

numbers = [95, 79, 23, 5, 8, 2, 87, 3, 19, 43, 52, 3]
print(bubble_sort(numbers))
