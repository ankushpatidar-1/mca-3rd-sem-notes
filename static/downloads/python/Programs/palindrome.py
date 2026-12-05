def is_palindrome(text):
    clean = text.lower().replace(" ", "")
    return clean == clean[::-1]

word = "Madam"
if is_palindrome(word):
    print("Palindrome")
else:
    print("Not a palindrome")
