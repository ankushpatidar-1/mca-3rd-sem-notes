def sum_and_average(numbers):
    total = 0
    for number in numbers:
        total += number
    if len(numbers) == 0:
        return total, None
    return total, total / len(numbers)

numbers = [10, 20, 30, 40]
total, average = sum_and_average(numbers)
print("Sum =", total)
if average is None:
    print("Average is not defined for an empty list")
else:
    print("Average =", average)
