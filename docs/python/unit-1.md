---
title: "Unit 1 Introduction to Python"
sidebar_label: "Unit 1: Introduction to Python"
---

Learn the meaning first. Then read the points and the program. Each answer has a guide for a 10 to 15 mark question. For a smaller question, write only the parts asked.

The counts are in [01 Important Topics and Repeated Questions](./important-topics.md). After this unit, read [Unit 2 Control Flow and Functions](./unit-2.md).

## Answer 1 Python features applications and interpreter {#answer-1-python-features-applications-and-interpreter}

**Study first:** This topic was asked in 3 of 6 papers.

**Question:** What is Python? Explain its features, uses, and ways to run a program.

### Meaning {#meaning}

Python is a language for writing computer programs. Its readable words and short instructions help us learn programming. **High level** means its instructions are easier for people to understand than machine code.

Python is **general purpose**: we can use it for websites, data work, AI, maths, and repeated file tasks. It supports functions as well as classes and objects.

An **interpreter** runs a Python program. In CPython, the usual Python system, code is first turned into bytecode, an internal form, and then run. Learn this point with the two running modes below.

Source: [eStudyHindi: Python: meaning and features](https://estudyhindi.com/2026/04/21/python-kya-hai-hindi/).

### Main features {#main-features}

1. **Readable:** Names and clear spacing help us follow code.
2. **Short code:** Ready-made tools reduce repeated work.
3. **Indentation:** Starting spaces group instructions.
4. **Dynamic typing:** No type declaration is needed before assigning a value.
5. **Many systems:** Works on Windows, Linux, and macOS; extra tools may be needed.
6. **Libraries:** Modules provide tools for files, maths, and data.
7. **Several styles:** Supports functions and classes.
8. **Free and open source:** Usable under its licence; source code is available.

Source: [eStudyHindi: Python: meaning and features](https://estudyhindi.com/2026/04/21/python-kya-hai-hindi/).

### Two ways to run Python {#two-ways-to-run-python}

| Point | Interactive mode | Script mode |
| --- | --- | --- |
| Where we write | At the Python prompt | In a saved `.py` file |
| What happens | Python runs the command we enter | Python runs the saved program |
| Useful for | Trying small examples | Writing a full program |

A prompt is the place where Python waits for a command. It shows `>>>`.

```text
>>> 10 + 20
30
>>> print("Hello")
Hello
```

Do not write `>>>` in a saved program. Save the following code as `hello.py`:

```python
print("Hello")
print(10 + 20)
```

Run `python3 hello.py`. Output:

```text
Hello
30
```

### Uses {#uses}

We can use Python to make websites, work with files, check data, and do maths. We can also use it for artificial intelligence and testing programs.

For example, a teacher can use Python to read marks and make a result sheet. A person can use it to rename many files at once.

### Good points and limits {#good-points-and-limits}

Python is easy to learn. Its short code can save time. Many ready-made tools are available.

Some Python calculations run more slowly than the same work in C. Python values can also need more memory. Python is less common for making mobile apps or controlling small parts of computer hardware.

**For 10 to 15 marks:** Write the meaning, six to eight features, the two modes, an example, uses, and limits.

## Answer 2 Values variables and data types {#answer-2-values-variables-and-data-types}

**Study first:** Asked in 4 of 6 papers.

**Question:** Explain values, variables, and data types with examples.

### Meaning {#meaning-1}

A **value** is a piece of data. Examples are `20`, `3.5`, and `"Python"`.

A **variable** is a name we use for a value in a program. More exactly, the name points to an object in memory. An object is a piece of data that Python keeps while the program runs.

We use `=` to give a value to a name.

```python
age = 20
price = 99.5
passed = True
name = "Ankush"
marks = [65, 72, 80]
print(age, price, passed, name)
print(type(marks).__name__)
```

Output:

```text
20 99.5 True Ankush
list
```

Here `age` has the value 20. `name` has text. `marks` has a list of numbers. `type(marks).__name__` gives the type name, `list`.

Python works out the right side of `=` first. In `age = age + 1`, it adds one to the old age. It then gives the result to `age`.

### Main data types {#main-data-types}

A data type tells us what kind of value we have.

| Type       | Easy meaning                                       | Example            |
| ---------- | -------------------------------------------------- | ------------------ |
| `int`      | Whole number                                       | `25`, `-4`         |
| `float`    | Number with a decimal point                        | `7.5`              |
| `bool`     | True or false value                                | `True`, `False`    |
| `str`      | Text, also called a string                         | `"Python"`         |
| `list`     | Items kept in an order                             | `[10, 20, 30]`     |
| `tuple`    | Items whose places cannot be changed in that tuple | `(10, 20)`         |
| `dict`     | Keys with their values                             | `{"name": "Asha"}` |
| `set`      | Items without repeated values                      | `{1, 2, 3}`        |
| `NoneType` | The type of `None`                                 | `None`             |

A **mutable** object can be changed directly. Lists and dictionaries are mutable.

An **immutable** object cannot be changed directly. Numbers, strings, and tuples are immutable. We can still give the variable a new value. This does not change the old object.

### Dynamic typing {#dynamic-typing}

We can give the same variable a different type of value later.

```python
value = 10
print(type(value).__name__)
value = "ten"
print(type(value).__name__)
```

Output:

```text
int
str
```

First, `value` points to an integer. Later, it points to text. The old integer did not turn into text. The name now points to another object.

### Reading and changing the type {#reading-and-changing-the-type}

`input()` reads what we type. It gives text, even when we type digits.

- `int("25")` gives the number 25.
- `float("2.5")` gives the number 2.5.
- `str(25)` gives the text `"25"`.

We cannot change every string into a number. For example, `int("hello")` causes `ValueError`. This error means that the value is not suitable for the work.

### Rules for names {#rules-for-names}

Choose a name that explains the value, such as `total_marks`.

- Use letters, digits, and the underscore `_`.
- Start with a letter or `_`, never a digit.
- Do not put spaces inside a name.
- `score` and `Score` are different names.
- Do not use a keyword such as `if`, `class`, or `return`.

For example, `unit_2` is valid, but `2unit` is not. Assigning a new value changes what the name refers to.

Source: [eStudyHindi: Python variables](https://estudyhindi.com/2026/04/26/python-variable-hindi/).

**For 10 to 15 marks:** Write the meanings, the type table, examples, dynamic typing, input, type changes, and name rules.

## Answer 3 Operators expressions statements and evaluation {#answer-3-operators-expressions-statements-and-evaluation}

**Study first:** Asked in 5 of 6 papers.

**Question:** Explain operators and the order in which Python works out an expression.

### Meanings {#meanings}

An **operator** does some work on a value. In `10 + 5`, the `+` operator adds two numbers. The numbers 10 and 5 are called **operands**.

An **expression** gives a result. `10 + 5` is an expression. Its result is 15.

A **statement** is an instruction. `total = 10 + 5` is a statement. It gives the result to `total`.

**Evaluation** means working out the result of an expression.

### Maths operators {#maths-operators}

| Operator | Work | Example | Result |
| --- | --- | --- | --- |
| `+` | Add | `10 + 3` | `13` |
| `-` | Subtract | `10 - 3` | `7` |
| `*` | Multiply | `10 * 3` | `30` |
| `/` | Divide | `10 / 2` | `5.0` |
| `//` | Divide and round down | `10 // 3` | `3` |
| `%` | Find the remainder | `10 % 3` | `1` |
| `**` | Find a power | `2 ** 3` | `8` |

For negative numbers, remember that `//` rounds down. So `-7 // 2` gives `-4`. Dividing by zero causes `ZeroDivisionError`.

### Other operators {#other-operators}

- **Assignment:** `=` gives a value to a name. `total += 2` adds two and assigns the result.
- **Comparison:** `==`, `!=`, `<`, `>`, `<=`, and `>=` compare values.
- **Logical:** `and`, `or`, and `not` join or reverse conditions.
- **Membership:** `in` and `not in` test whether an item is present.
- **Identity:** `is` and `is not` test whether names refer to the same object.
- **Bitwise:** `&`, `|`, `^`, `~`, `<<`, and `>>` work on integer bits.

Use `==` for ordinary value checks. `^` is bitwise XOR; `**` is power.

Source: [eStudyHindi: Python operators](https://estudyhindi.com/2018/07/17/python-operators-hindi/).

### Order of work {#order-of-work}

The exam word for this order is **precedence**.

| Order | What Python works on |
| --- | --- |
| First | Parts grouped in parentheses `()` |
| Next | Powers `**` |
| Next | A sign before one number, such as `-5` |
| Next | `*`, `/`, `//`, `%` |
| Next | `+`, `-` |
| Next | Comparisons and `in`, `is` |
| Next | `not` |
| Next | `and` |
| Last | `or` |

Most maths operators at the same level work from left to right. Powers group from right to left. A sign has a special rule with powers: `-2 ** 2` means `-(2 ** 2)`, but `2 ** -2` means `2 ** (-2)`.

```python
print(2 + 3 * 4)
print((2 + 3) * 4)
print(20 / 5 * 2)
print(2 ** 3 ** 2)
print(-2 ** 2)
```

Output:

```text
14
20
8.0
512
-4
```

For `2 + 3 * 4`, multiply first: `3 * 4 = 12`. Then add: `2 + 12 = 14`.

For `2 ** 3 ** 2`, work out `3 ** 2` first. The result is `2 ** 9 = 512`.

### Giving several values at once {#giving-several-values-at-once}

`a, b = 10, 20` gives 10 to `a` and 20 to `b`. This is called **tuple assignment**. `a, b = b, a` swaps the values. Python reads both values on the right before changing the names on the left.

A comment starts with `#`. It is a note for the person reading the code. Python does not run it.

**Remember:** `=` gives a value. `==` checks equality. `**` means power. `^` does not mean power in Python.

**For 10 to 15 marks:** Give the meanings, explain operator groups, write the order table, solve examples, and explain tuple assignment and comments.

## Answer 4 Functions parameters arguments and return values {#answer-4-functions-parameters-arguments-and-return-values}

**Study first:** Asked in 3 of 6 papers. Read scope in Unit 2 as well.

**Question:** What is a function? Explain parameters, arguments, and fruitful functions.

### Meaning {#meaning-2}

A **function** is a group of instructions for a task. Write the task once, then call the function when needed. This saves repeated code and makes a large program easier to follow.

Use `def`, a name, parentheses, and a colon to define it. Indent its body. Defining a function does not run its body; calling it does.

Input names in the definition are **parameters**. Values supplied in a call are **arguments**. `return` sends a result back to the caller.

Source: [eStudyHindi: Python functions](https://estudyhindi.com/2026/04/22/function-hindi-python/).

```python
def add(a, b):
    total = a + b
    return total

answer = add(10, 20)
print(answer)
```

Output:

```text
30
```

### How this program works {#how-this-program-works}

1. `def add(a, b)` creates the function.
2. The function does not run yet.
3. `add(10, 20)` calls it.
4. The function uses 10 as `a` and 20 as `b`.
5. It adds them and gets 30.
6. `return` sends 30 back.
7. `answer` gets 30, and `print` shows it.

### Parameters and arguments {#parameters-and-arguments}

| Word | Meaning | In this program |
| --- | --- | --- |
| Parameter | An input name in the function definition | `a`, `b` |
| Argument | A value given when calling the function | `10`, `20` |

We can give arguments by position: `add(10, 20)`. We can also give them by name: `add(b=20, a=10)`.

### Return and print {#return-and-print}

A **fruitful function** sends a useful result back. We use `return` for this.

`print()` shows a value on the screen. `return` sends a value back to the code that called the function. These do different jobs.

```python
def square(number):
    return number * number

def show_square(number):
    print(number * number)

result = square(5)
print(result + 1)
returned_value = show_square(5)
print(returned_value)
```

Output:

```text
26
25
None
```

`square(5)` returns 25. So the next line can add one and show 26.

`show_square(5)` prints 25. It has no written `return`, so Python returns `None`. `None` is a special value used when there is no other result.

### Default value {#default-value}

A default is a value used when we do not give that argument.

```python
def greet(name, message="Hello"):
    return message + " " + name

print(greet("Ankush"))
print(greet("Ankush", "Welcome"))
```

Output:

```text
Hello Ankush
Welcome Ankush
```

The first call uses `"Hello"`. The second call gives `"Welcome"`, so Python uses that instead. Put parameters with defaults after the required parameters.

### Why use functions {#why-use-functions}

Functions save repeated code. They divide a long program into smaller tasks. A small function is easier to check and fix. A function can also give back two results, such as `return total, average`.

**For 10 to 15 marks:** Write the meaning, basic form, program, working steps, parameter table, return and print difference, default example, and uses.

## Answer 5 Swapping and circulating values {#answer-5-swapping-and-circulating-values}

**Study first:** Swapping was asked in 4 papers. Circulation was asked in 1 paper.

**Question:** Swap two numbers. Also explain how to circulate N values.

### Swapping means exchanging {#swapping-means-exchanging}

Suppose `a = 10` and `b = 20`. After swapping, `a` should be 20 and `b` should be 10.

One way uses an extra variable:

1. Keep the old value of `a` in `temp`.
2. Give the value of `b` to `a`.
3. Give the value of `temp` to `b`.

The statements are `temp = a`, `a = b`, and `b = temp`.

If we use only `a = b` and then `b = a`, both names get the old value of `b`. We lose the old value of `a`.

### Swap using a function {#swap-using-a-function}

```python
def swap(a, b):
    return b, a

x = 10
y = 20
print("Before:", x, y)
x, y = swap(x, y)
print("After:", x, y)
```

Output:

```text
Before: 10 20
After: 20 10
```

`swap` gets two values. It gives them back in the opposite order. `x, y = swap(x, y)` puts these results into the two names.

For a question that says **without an extra variable**, use `x, y = y, x`. Python reads the right side first, so neither old value is lost.

Changing a local name inside a function does not change the caller's name. This is why our function gives the results back, and the main code assigns them to `x` and `y`.

### Circulation means moving values around {#circulation-means-moving-values-around}

In right circulation, the last value moves to the first place. All other values move one place right.

For example, `10, 20, 30` becomes `30, 10, 20`.

For three variables, write `a, b, c = c, a, b`. For left circulation, write `a, b, c = b, c, a`.

### Program for N values {#program-for-n-values}

N means the number of items. We use a list to hold them.

```python
def circulate_right(values):
    if not values:
        return []
    return values[-1:] + values[:-1]

numbers = [10, 20, 30, 40]
print("Before:", numbers)
print("After:", circulate_right(numbers))
```

Output:

```text
Before: [10, 20, 30, 40]
After: [40, 10, 20, 30]
```

### How this code works {#how-this-code-works}

1. `if not values` checks whether the list is empty.
2. An empty list gives an empty result.
3. `values[-1:]` takes the last item as a small list.
4. `values[:-1]` takes all items before the last one.
5. `+` joins these two lists.

For the example, `[40] + [10, 20, 30]` gives `[40, 10, 20, 30]`.

A list with one item stays the same. Swapping two values takes a fixed amount of work. Moving N list items into new slices needs more work and memory as N grows.

**For 10 to 15 marks:** Explain the task, give steps, write the program and output, and explain each important line. For a swap-only question, explain both swap methods.

## Answer 6 Distance between two points {#answer-6-distance-between-two-points}

**Study first:** Asked in 3 of 6 papers.

**Question:** Write a program to find the distance between two points.

### Meaning and formula {#meaning-and-formula}

A point has an x value and a y value. These two values tell us its position. Let the first point be `(x1, y1)`. Let the second be `(x2, y2)`.

We want the length of the straight line between them.

```text
distance = square root of ((x2 - x1)^2 + (y2 - y1)^2)
```

The formula uses the Pythagoras theorem. First find the difference between the x values. Then find the difference between the y values. Square each difference, add them, and take the square root.

A square means multiplying a number by itself. The square of three is nine. A square root reverses this: the positive square root of nine is three.

### Steps {#steps}

1. Read `x1`, `y1`, `x2`, and `y2`.
2. Find `dx = x2 - x1`.
3. Find `dy = y2 - y1`.
4. Find `dx ** 2 + dy ** 2`.
5. Find its square root.
6. Show the answer.

### Program {#program}

```python
import math

def distance(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    return math.sqrt(dx ** 2 + dy ** 2)

x1, y1 = 0, 0
x2, y2 = 3, 4
result = distance(x1, y1, x2, y2)
print("Distance =", result)
```

Output:

```text
Distance = 5.0
```

### Follow the example by hand {#follow-the-example-by-hand}

This is also called a **dry run**.

| Step | Work | Result |
| --- | --- | --- |
| Difference in x | `3 - 0` | `3` |
| Difference in y | `4 - 0` | `4` |
| Square both | `3 * 3` and `4 * 4` | `9` and `16` |
| Add | `9 + 16` | `25` |
| Square root | `sqrt(25)` | `5.0` |

### Important lines {#important-lines}

`import math` brings in Python's maths tools. `math.sqrt` finds the square root. `** 2` means square. The function gets four inputs and gives back the distance. `print` shows it.

To read a value from the keyboard, use a line such as `x1 = float(input("Enter x1: "))`. `float` allows a decimal value. Use the same kind of line for the other three values.

### Things to remember {#things-to-remember}

The distance from a point to itself is zero. Negative x and y values are allowed. Changing the order of the two points does not change their distance.

The distance from `(-1, -1)` to `(2, 3)` is also five. Here the differences are again three and four.

Do not use `^ 2` for a square. Do not take the square root before adding the two squares.

**For 10 to 15 marks:** Write the meaning, formula, steps, program, output, dry run, and line explanations.
