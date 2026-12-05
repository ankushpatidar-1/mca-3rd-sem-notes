def linear_search(numbers, key):
    for index in range(len(numbers)):
        if numbers[index] == key:
            return index
    return -1

numbers = [12, 5, 30, 7, 18]
key = 7
position = linear_search(numbers, key)
if position == -1:
    print("Failure: not found")
else:
    print("Success: found at index", position)
