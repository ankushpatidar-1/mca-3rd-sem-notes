def selection_sort(values):
    values = values.copy()
    comparisons = 0
    for i in range(len(values) - 1):
        minimum = i
        for j in range(i + 1, len(values)):
            comparisons += 1
            if values[j] < values[minimum]:
                minimum = j
        values[i], values[minimum] = values[minimum], values[i]
    return values, comparisons

numbers = [23, 5, 8, 2, 87, 3, 23, 8, 7, 5]
result, comparisons = selection_sort(numbers)
print("Sorted:", result)
print("Comparisons:", comparisons)
