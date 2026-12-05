def count_words(filename):
    total = 0
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            total += len(line.split())
    return total

try:
    print("Words =", count_words("words.txt"))
except FileNotFoundError:
    print("File not found")
except UnicodeDecodeError:
    print("The file is not valid UTF-8 text")
except OSError as error:
    print("Cannot read file:", error)
