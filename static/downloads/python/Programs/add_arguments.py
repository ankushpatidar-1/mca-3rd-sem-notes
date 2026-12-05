import sys

if len(sys.argv) != 3:
    print("Usage: python3 add_arguments.py number1 number2")
else:
    try:
        first = float(sys.argv[1])
        second = float(sys.argv[2])
        print("Sum =", first + second)
    except ValueError:
        print("Both arguments must be numbers")
