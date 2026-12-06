---
title: "Unit 2 Control Flow and Functions"
sidebar_label: "Unit 2: Control Flow and Functions"
---

This unit shows how Python chooses a task, repeats work, and searches a list. Read one answer at a time. Write each program and check its output.

Read basic functions in [Unit 1 Introduction to Python](./unit-1.md). Read list methods and sorting in [Unit 3 Lists Tuples and Dictionaries](./unit-3.md). The counts are in [01 Important Topics and Repeated Questions](./important-topics.md).

## Answer 1 Conditional statements and decision programs {#answer-1-conditional-statements-and-decision-programs}

**Study first:** These questions were asked in 5 of 6 papers.

**Question:** Explain `if`, `if else`, and `if elif else`. Find the largest number or check whether three sides can make a triangle.

### Meaning {#meaning}

A **condition** is a test, such as `marks >= 40`. Its result decides which instructions run.

Use `if` for the first test, `elif` for another test, and `else` when no earlier test succeeds. Python follows the first true branch and skips the other branches in that chain. Indentation shows which instructions belong to each branch.

Source: [eStudyHindi: Python control statements](https://estudyhindi.com/2026/05/07/python-control-statements-hindi/).

### Forms {#forms}

| Form | What it does | Example use |
| --- | --- | --- |
| `if` | Do something if a test is true | Show a pass message |
| `if else` | Choose between two tasks | Pass or fail |
| `if elif else` | Check several choices in order | Find a grade |
| Nested `if` | Put one test inside another | Check age, then check marks |

```python
marks = 75

if marks >= 40:
    print("Pass")
else:
    print("Fail")

if marks >= 80:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
elif marks >= 40:
    print("Grade C")
else:
    print("Grade F")
```

Output:

```text
Pass
Grade B
```

Python checks 80 first. Since 75 is less than 80, it checks 60 next. This is true, so it shows Grade B. It then skips the rest of this chain.

### Joining conditions {#joining-conditions}

`and` means both tests must be true. `or` means at least one test must be true. `not` reverses the result.

For example, `age >= 18 and age <= 60` checks whether age is from 18 to 60, including both limits.

### Largest of three numbers {#largest-of-three-numbers}

Check whether the first number is at least as large as both others. If not, check the second. If both checks fail, use the third.

```python
def largest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

print("Largest =", largest_of_three(12, 30, 20))
```

Output: `Largest = 30`.

The first check fails because 12 is less than 30. The second check is true, so the function returns 30. Using `>=` also handles equal numbers.

For two numbers, use `if a >= b` to choose `a`. Otherwise choose `b`.

### Can three sides make a triangle {#can-three-sides-make-a-triangle}

All three sides must be positive. Also, the sum of any two sides must be greater than the third side.

```python
def valid_triangle(a, b, c):
    return (a > 0 and b > 0 and c > 0
            and a + b > c
            and a + c > b
            and b + c > a)

if valid_triangle(3, 4, 5):
    print("Triangle is possible")
else:
    print("Triangle is not possible")
```

Output: `Triangle is possible`.

For 3, 4, and 5, all three sum checks are true. For 1, 2, and 3, the answer is no. Here `1 + 2` equals three, but it must be greater than three.

**Remember:** Use a colon after the condition. Keep the spaces correct. Use `==` to compare values, not `=`.

**For 10 to 15 marks:** Write the meaning, forms, examples, requested program, output, and working steps. For a triangle question, explain all four rules: positive sides and the three sum checks.

## Answer 2 Iteration loops break continue and pass {#answer-2-iteration-loops-break-continue-and-pass}

**Study first:** Asked in 4 of 6 papers.

**Question:** Explain loops and the work of `break`, `continue`, and `pass`.

### Meaning {#meaning-1}

A **loop** repeats instructions. One run of its body is an **iteration**.

A `while` loop repeats while its condition is true. A `for` loop takes items from something we can go through, such as a list or string.

`break` leaves the nearest loop. `continue` moves to its next repetition. `pass` does nothing; it fills a place where Python needs a statement.

The **state** is the current set of values, such as a counter and running total.

Source: [eStudyHindi: Python control statements](https://estudyhindi.com/2026/05/07/python-control-statements-hindi/).

### While loop {#while-loop}

A `while` loop repeats while its condition is true.

```python
number = 1
while number <= 3:
    print(number)
    number += 1
```

Output:

```text
1
2
3
```

The number starts at one. Python checks `number <= 3`. It prints the number and adds one. At four, the test is false and the loop ends.

The test happens before the body. If it is false at the start, the body does not run. If we forget `number += 1`, this example keeps running.

### For loop {#for-loop}

A `for` loop takes one item at a time from a group of items.

```python
for number in range(1, 4):
    print(number)
```

This also prints 1, 2, and 3 on separate lines. `range(1, 4)` starts at one and stops before four.

`range(2, 8, 2)` gives 2, 4, and 6. Here the last 2 is the size of each step.

| Point | While loop | For loop |
| --- | --- | --- |
| Main idea | Repeat while a test is true | Visit items one by one |
| Good use | Keep asking until input is correct | Read every mark in a list |
| Next value | We often change it ourselves | Python gets the next item |

### Break and continue {#break-and-continue}

```python
for number in range(1, 7):
    if number == 2:
        continue
    if number == 5:
        break
    print(number)
```

Output:

```text
1
3
4
```

`continue` skips the rest of the current repetition. So two is not printed. The loop then tries three.

`break` ends the nearest loop. So when the number is five, the loop stops. Neither five nor six is printed.

### Pass {#pass}

`pass` means do nothing here. It lets us leave an empty part of code where Python needs an instruction.

```python
for number in [1, 2]:
    if number == 1:
        pass
    print(number)
```

This prints 1 and 2. `pass` does not skip the `print` line. It is different from both `continue` and `break`.

A loop can have an `else` part too. It runs when the loop finishes without `break`.

**For 10 to 15 marks:** Write the meaning and uses, explain both loops with outputs, compare them, and explain all three control words using examples.

## Answer 3 Local and global scope and variable lifetime {#answer-3-local-and-global-scope-and-variable-lifetime}

**Study first:** Asked in 3 of 6 papers.

**Question:** Explain scope and lifetime with function examples.

### Meanings {#meanings}

**Scope** means the part of a program where a name can be used.

A **local variable** is normally created inside a function and used there. Parameters are local names too.

A **global variable** belongs to the module, outside its functions. A function can read it. To assign to that global name inside the function, use `global`.

An ordinary `if` or `for` block does not create a separate local scope in Python. A function does. Follow the example to see how the names are used.

Source: [eStudyHindi: Python variables](https://estudyhindi.com/2026/04/26/python-variable-hindi/).

```python
rate = 10

def calculate(amount):
    extra = 5
    result = amount + rate + extra
    return result

print(calculate(100))
print(rate)
```

Output:

```text
115
10
```

Here `rate` is global. `amount`, `extra`, and `result` are local. The answer is `100 + 10 + 5 = 115`.

We cannot use `extra` directly outside this function. Doing that causes `NameError`, which means Python cannot find the name there.

### Same name inside and outside {#same-name-inside-and-outside}

```python
number = 10

def show():
    number = 20
    print("Inside:", number)

show()
print("Outside:", number)
```

Output:

```text
Inside: 20
Outside: 10
```

The two names called `number` belong to different places. The function's local number is 20. The global number stays 10.

### Changing a global value {#changing-a-global-value}

Use `global` if a function needs to give a new value to a global name.

```python
count = 0

def increase():
    global count
    count += 1

increase()
print(count)
```

Output: `1`.

Without `global`, an assignment inside a function normally makes a local name. In larger programs, it is often easier to pass an input and return the result. Then we can see where values change.

### Where Python looks for a name {#where-python-looks-for-a-name}

Remember the letters **LEGB**:

1. **Local:** inside the current function.
2. **Enclosing:** inside an outer function, if one function is inside another.
3. **Global:** outside functions in the current file.
4. **Built in:** names already given by Python, such as `len`.

`nonlocal` is used to change an existing name in an outer function. `global` refers to a name in the file itself.

### Lifetime {#lifetime}

Lifetime means how long a value or name stays available while the program runs.

Local names normally last for that function call. Global names normally stay while the file's code is in use.

A value can stay alive after a function ends. For example, a function may return a list. The main code can keep that list in a variable. The list still exists because a name still points to it.

So scope and lifetime are different. Scope asks, “Where can I use this name?” Lifetime asks, “How long does it stay available?”

**For 10 to 15 marks:** Write both meanings, compare local and global names, explain the three programs and LEGB, and give the returned-list example for lifetime.

## Answer 4 Strings slicing immutability and methods {#answer-4-strings-slicing-immutability-and-methods}

**Study first:** String theory was asked in 4 papers. Palindrome was asked in 1 paper.

**Question:** Explain strings, slicing, string methods, and palindrome checking.

### Meaning {#meaning-2}

A **string** stores text. Put it inside single or double quotes. Triple quotes can hold text across several lines. Digits inside quotes are text too: `"42"` is a string.

Each character has a position called an **index**. Counting starts at zero. With `text = "Python"`, `text[0]` gives `"P"` and `text[-1]` gives `"n"`.

`len(text)` counts its characters. `+` joins strings, while `*` repeats them. A **slice** takes a part of a string; the next section shows its rules.

Source: [eStudyHindi: Python strings](https://estudyhindi.com/2026/04/23/string-python-hindi/).

### Slicing means taking a part {#slicing-means-taking-a-part}

Use `text[start:stop:step]`. The start is included. The stop is not included.

| Code for `text = "Python"` | Result |
| --- | --- |
| `text[0:3]` | `"Pyt"` |
| `text[2:]` | `"thon"` |
| `text[:4]` | `"Pyth"` |
| `text[::2]` | `"Pto"` |
| `text[::-1]` | `"nohtyP"` |

A step of two takes every second character. A step of minus one reads backwards.

### Strings are immutable {#strings-are-immutable}

Immutable means we cannot change the same string directly. `text[0] = "J"` causes `TypeError`.

We can make a new string: `text = "J" + text[1:]`. Now the name points to the new text. The old string was not changed.

### Useful string tools {#useful-string-tools}

| Tool | Work | Result |
| --- | --- | --- |
| `len("Python")` | Count characters | `6` |
| `"Python".lower()` | Use small letters | `"python"` |
| `"python".upper()` | Use capital letters | `"PYTHON"` |
| `" hi ".strip()` | Remove spaces at both ends | `"hi"` |
| `"a b".split()` | Make a word list | `['a', 'b']` |
| `"-".join(["a", "b"])` | Join text parts | `"a-b"` |
| `"banana".find("na")` | Find the first matching position | `2` |
| `"banana".count("a")` | Count matches | `3` |
| `"cat".replace("c", "b")` | Make changed text | `"bat"` |

`len(text)` is a function call. `text.upper()` is a method call: the work belongs to the text object. The `string` module is a group of text tools that we import.

```python
import string

text = "  Python is easy  "
clean = text.strip()
print(clean.upper())
print(clean.split())
print(string.digits)
```

Output:

```text
PYTHON IS EASY
['Python', 'is', 'easy']
0123456789
```

`strip` removes the outer spaces. `upper` returns capital letters. `split` makes a list of words. `string.digits` gives the digit characters.

### Palindrome {#palindrome}

A palindrome reads the same forwards and backwards. `madam` is an example.

```python
def is_palindrome(text):
    clean = text.lower().replace(" ", "")
    return clean == clean[::-1]

word = "Madam"
if is_palindrome(word):
    print("Palindrome")
else:
    print("Not a palindrome")
```

Output: `Palindrome`.

The program makes letters small and removes spaces. It then compares the text with its reverse. `Madam` becomes `madam`, which equals its reverse.

This program does not remove punctuation. For an exact check, without changing letters or spaces, compare `text == text[::-1]`.

**For 10 to 15 marks:** Explain strings and positions, give the slice table, explain immutability and methods, and show the requested program with its output and working.

## Answer 5 Linear search {#answer-5-linear-search}

**Study first:** Asked in 3 of 6 papers.

**Question:** Write and explain a program for linear search.

### Meaning {#meaning-3}

**Searching** means looking for a wanted value, often called the key.

Linear search checks items one by one. It stops at a match or at the end. The list need not be sorted.

Python also gives us search tools. `key in items` answers true or false. `items.index(key)` gives the first matching position, but raises `ValueError` if the key is missing.

When the question asks for the algorithm, write the steps and loop below. A call to `in` alone does not explain those steps.

Source: [eStudyHindi: Searching in a Python list](https://estudyhindi.com/2025/01/19/list-searching-python-hindi/).

### Steps {#steps}

1. Start at the first item.
2. Compare the item with the key.
3. If they match, return its index.
4. If they do not match, check the next item.
5. If all checks fail, return `-1`.

An index is a position number. The first index is zero. We use `-1` as the “not found” result in this function.

### Program {#program}

```python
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
```

Output:

```text
Success: found at index 3
```

### Working by hand {#working-by-hand}

The list is `[12, 5, 30, 7, 18]`. The key is seven.

| Index | Item | Does it equal 7 | What happens |
| --- | --- | --- | --- |
| 0 | 12 | No | Check next |
| 1 | 5 | No | Check next |
| 2 | 30 | No | Check next |
| 3 | 7 | Yes | Return 3 |

The program makes four comparisons. Index three is the fourth place in the list.

`range(len(numbers))` gives the index numbers. `numbers[index]` reads the item there. `return index` ends the function as soon as it finds a match.

### Reading input {#reading-input}

To read numbers with spaces between them, use `numbers = list(map(int, input("Numbers: ").split()))`. Here `split` separates the text, `int` changes each part to a number, and `list` keeps the results.

Read the key with `key = int(input("Key: "))`.

### Time and memory {#time-and-memory}

The **best case** is finding the key in the first place. This needs one check, written as O(1).

The **worst case** is finding it last or not finding it at all. This can need N checks for N items, written as O(N). More items can mean more work.

The search needs only a few extra values, so extra memory is O(1).

### Good points and limits {#good-points-and-limits}

The method is easy to write. It works on an unsorted list. But it can be slow for a very long list. If a value appears twice, this version returns its first index. An empty list gives `-1`.

**Remember:** Put `return -1` after the loop. One failed comparison does not mean that the key is absent from the whole list.

**For 10 to 15 marks:** Write the meaning, steps, program, output, dry run, time, memory, and good points and limits.

## Answer 6 Binary search {#answer-6-binary-search}

**Study first:** Asked in 3 of 6 papers.

**Question:** Write and explain binary search on a list.

### Meaning {#meaning-4}

Binary search finds a key by checking the middle of a sorted list. After a failed check, it leaves out half of the remaining items.

**The list must be sorted.** Our program uses numbers from small to large.

If the middle value is smaller than the key, the key can only be on the right. If it is larger, the key can only be on the left.

### Steps {#steps-1}

1. Set `low` to the first index.
2. Set `high` to the last index.
3. Find the middle index, `mid`.
4. Compare the middle item with the key.
5. Return the index if they match.
6. Otherwise, keep only the correct half and repeat.
7. Return `-1` when no items remain to check.

### Program {#program-1}

```python
def binary_search(numbers, key):
    low = 0
    high = len(numbers) - 1
    while low <= high:
        mid = (low + high) // 2
        if numbers[mid] == key:
            return mid
        elif numbers[mid] < key:
            low = mid + 1
        else:
            high = mid - 1
    return -1

numbers = [3, 7, 12, 18, 25, 31, 40]
position = binary_search(numbers, 31)
print("Found at index", position)
```

Output: `Found at index 5`.

`low` and `high` mark the part still being searched. `// 2` gives a whole-number middle index. `mid + 1` leaves out the middle item and everything before it. `mid - 1` leaves out the middle item and everything after it.

### Working by hand {#working-by-hand-1}

The key is 31.

| Step | Low | High | Mid | Value at mid | What happens |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 6 | 3 | 18 | Keep the right half |
| 2 | 4 | 6 | 5 | 31 | Found |

The first middle value is 18. All values to its left are also smaller than 31. This is why we can skip that whole part.

### Time and memory {#time-and-memory-1}

In the best case, the first middle item is the key. This needs one check, or O(1).

In the worst case, we keep halving the list. The time is O(log N). This means the work grows slowly as the list gets longer. For example, halving 16 items repeatedly gives 8, 4, 2, and 1.

The loop uses only a few extra values, so extra memory is O(1).

### Compare the searches {#compare-the-searches}

| Point | Linear search | Binary search |
| --- | --- | --- |
| Sorted list needed | No | Yes |
| Main action | Check each item | Check middle and halve |
| Worst time | O(N) | O(log N) |

If we sort a list first, sorting takes extra work. The returned index then belongs to the sorted list. It may not be the item's old position.

An empty list gives `-1`. With repeated keys, this version finds one matching place. It may not find the first one. In a general program, check for `-1` before printing a success message.

**For 10 to 15 marks:** State the sorted-list rule, give steps, program, output, dry run, time and memory, and compare both searches.

## Answer 7 Lists as arrays sum and average {#answer-7-lists-as-arrays-sum-and-average}

**Study first:** Sum or sum and average was asked in 3 papers. Lists and arrays were compared in 1 paper.

**Question:** Explain lists as arrays. Read numbers and find their sum and average.

### Lists and arrays {#lists-and-arrays}

A list keeps items in an order. We can get an item by its index. We can use a list for many simple array tasks in this syllabus.

Python also has an `array` module. It keeps basic values of one chosen type. This is different from the extra NumPy library.

| Point | List | Standard Python array |
| --- | --- | --- |
| Example | `[10, 20, 30]` | `array('i', [10, 20, 30])` |
| Import needed | No | Yes |
| Types of items | Can be mixed | Must fit the chosen type |
| Can add items | Yes | Yes |
| Good use | General data | Many basic numbers of one type |

```python
from array import array

values = array('i', [10, 20, 30])
values.append(40)
print(list(values))
print(values[1])
```

Output:

```text
[10, 20, 30, 40]
20
```

`'i'` means an array of signed integers. Signed means positive and negative whole numbers are allowed. `append` adds an item. `values[1]` reads the second item.

### Sum and average {#sum-and-average}

The sum is the total after adding all numbers. The average is the sum divided by the number of items.

For 10, 20, 30, and 40, the sum is 100. There are four items, so the average is 25.

### Steps {#steps-2}

1. Start the total at zero.
2. Read each number.
3. Add it to the total.
4. Count how many numbers there are.
5. Divide the total by the count.
6. Show both answers.

Do not divide by zero when the list is empty.

```python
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
```

Output:

```text
Sum = 100
Average = 25.0
```

### Working by hand {#working-by-hand-2}

| Number added | New total |
| --- | --- |
| 10 | 10 |
| 20 | 30 |
| 30 | 60 |
| 40 | 100 |

The average is `100 / 4 = 25.0`.

The function gives back both results. For an empty list, it gives back zero and `None`. Here `None` means there is no average.

To read numbers, use `numbers = list(map(float, input("Numbers: ").split()))`. `float` allows decimal values. For a sum-only question, leave out the average part.

The loop visits N items, so its time is O(N). It keeps only a few extra values, so extra memory is O(1). `sum(numbers)` is a shorter way to find a total, but use a loop when asked to show the steps.

**For 10 to 15 marks:** Explain the list or array, give the comparison if asked, then write the formula, steps, program, output, dry run, and empty-list case.

## Answer 8 Greatest common divisor using a loop {#answer-8-greatest-common-divisor-using-a-loop}

**Study next:** Asked in December 2025. It is also in the syllabus.

**Question:** Find the GCD of two numbers using a loop.

### Meaning {#meaning-5}

GCD means **greatest common divisor**. It is the largest positive whole number that divides both numbers with no remainder.

For 48 and 18, the GCD is six. Six divides both 48 and 18 exactly. No larger positive whole number does this.

We use **Euclid's method**. It keeps replacing a pair of numbers with the second number and the remainder. The GCD stays the same.

### Rule and steps {#rule-and-steps}

The rule is `gcd(a, b) = gcd(b, a % b)` when `b` is not zero.

1. Take two whole numbers.
2. Use `abs` to remove a negative sign, if present.
3. While the second number is not zero, find the remainder.
4. Make the old second number the new first number.
5. Make the remainder the new second number.
6. When the second becomes zero, the first is the answer.

### Program {#program-2}

```python
def gcd(a, b):
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a

print("GCD =", gcd(48, 18))
```

Output: `GCD = 6`.

### Working by hand {#working-by-hand-3}

| First number | Second number | Remainder | New pair |
| --- | --- | --- | --- |
| 48 | 18 | 12 | 18, 12 |
| 18 | 12 | 6 | 12, 6 |
| 12 | 6 | 0 | 6, 0 |

Now the second number is zero. The loop ends and returns six.

`%` finds a remainder. The two-name assignment uses both old values before changing them. The condition prevents a remainder calculation with a zero divisor.

### Special inputs {#special-inputs}

For `(0, 5)` or `(5, 0)`, the answer is five. Negative inputs work too because we first use `abs`.

For `(0, 0)`, this program returns zero. This is a common program rule. In maths, that pair does not have one greatest positive divisor.

For keyboard input, use `a = int(input("First number: "))` and a similar line for `b`. Then call `gcd(a, b)`.

### Work and memory {#work-and-memory}

The numbers become smaller quickly. We do not have to try every possible divisor. For positive inputs, the number of steps grows slowly with the smaller input. We keep only a few values, so extra memory is O(1).

**Remember:** Use `%`, not `/`. Stop when the second number is zero. Return the first number.

**For 10 to 15 marks:** Write the meaning, rule, steps, program, output, full dry run, special inputs, and why the method is fast.

## Optional syllabus answer Recursion and function composition {#optional-syllabus-answer-recursion-and-function-composition}

**Read last:** These topics are in the syllabus. No direct question was found in the six papers.

**Question:** Explain recursion and function composition with examples.

### Recursion means calling the same function again {#recursion-means-calling-the-same-function-again}

**Recursion** means a function calls itself to solve a smaller version of its task.

It needs two clear parts:

1. **Base case:** a simple input for which the answer is returned directly. This stops the calls.
2. **Recursive case:** a call using a smaller or simpler input. It must move towards the base case.

Each waiting call resumes when the smaller call returns. For factorial, we multiply by the returned answer.

A missing stopping rule, or too many nested calls, can cause `RecursionError`. Direct recursion calls the same function. Indirect recursion goes through another function before returning to it.

Source: [eStudyHindi: Python recursion](https://estudyhindi.com/2025/01/18/recursion-python-hindi/).

### Factorial example {#factorial-example}

Factorial means multiplying the whole numbers from one up to N. For example, `4! = 4 * 3 * 2 * 1 = 24`. We define `0!` as one.

```python
def factorial(n):
    if n < 0:
        raise ValueError("Use a nonnegative integer")
    if n == 0:
        return 1
    return n * factorial(n - 1)

print(factorial(4))
```

Output: `24`.

For four, the function calls itself with three, then two, then one, then zero. At zero, it returns one. The waiting calls then multiply their results:

`1 * 1 = 1`, then `2 * 1 = 2`, then `3 * 2 = 6`, then `4 * 6 = 24`.

The negative-input check reports an error because this example accepts only nonnegative integers. Nonnegative means zero or greater.

### Recursion and loops {#recursion-and-loops}

Both can repeat work. A loop stays in the same function call. Recursion makes new calls and needs memory to remember where to return.

For this factorial program, N controls the number of calls. Time is O(N), and the saved calls need O(N) extra memory. A loop version can use O(1) extra memory.

### Function composition {#function-composition}

Composition means using one function's result as another function's input.

```python
import math

def square(x):
    return x * x

print(math.sqrt(square(3) + square(4)))
print(2 ** 5)
```

Output:

```text
5.0
32
```

First, `square(3)` gives nine. `square(4)` gives 16. Their sum is 25. `math.sqrt` then gives five.

`math.sqrt` finds a square root. For real-number answers, its input must be zero or greater. `2 ** 5` means multiply five twos, giving 32.

In `2 ** 5`, two is the **base** and five is the **exponent**. To use a loop, start at one. Multiply by two five times. For exponent zero, do no multiplication and keep one.

**For 10 to 15 marks:** Explain the meanings, base case, program, call steps, loop comparison, and composition example.
