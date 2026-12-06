---
title: "Unit 3 Lists Tuples and Dictionaries"
sidebar_label: "Unit 3: Lists Tuples and Dictionaries"
---

This unit is about keeping many values together. It also explains sorting, which means putting values in order. Learn each meaning, read the examples, and practise the programs.

The counts are in [01 Important Topics and Repeated Questions](./important-topics.md). Linear and binary search are in [Unit 2 Control Flow and Functions](./unit-2.md).

## Answer 1 Lists operations methods aliasing and cloning {#answer-1-lists-operations-methods-aliasing-and-cloning}

**Study first:** List methods were asked in 3 papers. List copying was also asked in 3 papers.

**Question:** Explain lists, their methods, aliasing, and cloning.

### Meaning {#meaning}

A **list** keeps items in order. Write it with square brackets, such as `marks = [61, 74, 83]`.

The first item is at position zero. A list may hold numbers, text, or other objects. We can add items, remove them, or replace an item. Changing the same list is called **mutability**.

Use a list when the collection may change, such as when adding another student's marks.

Source: [eStudyHindi: Python basic syntax](https://estudyhindi.com/2025/01/17/python-syntax-hindi/).

### Main list operations {#main-list-operations}

An operation is a task we do with the list.

| Task | Example | Result |
| --- | --- | --- |
| Read an item | `[10, 20, 30][1]` | `20` |
| Take a part, called a slice | `[10, 20, 30][0:2]` | `[10, 20]` |
| Join lists | `[1, 2] + [3]` | `[1, 2, 3]` |
| Repeat items | `[1, 2] * 2` | `[1, 2, 1, 2]` |
| Check an item | `20 in [10, 20]` | `True` |
| Count items | `len([10, 20])` | `2` |

The first index is zero. A slice includes the start but not the stop. Use `for item in items:` to read every item.

### Main methods {#main-methods}

A method is a function used through an object, such as `numbers.append(5)`.

| Method | Easy meaning |
| --- | --- |
| `append(x)` | Add one item at the end |
| `extend(items)` | Add all the given items |
| `insert(i, x)` | Add an item at position i |
| `remove(x)` | Remove the first matching value |
| `pop(i)` | Remove an item and give it back; no index means the last item |
| `count(x)` | Count how many times x appears |
| `index(x)` | Find the first matching position |
| `sort()` | Put this list in order |
| `reverse()` | Put this list in reverse order |
| `copy()` | Make another outer list |

```python
numbers = [30, 10, 20, 10]
print("Count:", numbers.count(10))
removed = numbers.pop()
print("Removed:", removed)
numbers.append(5)
numbers.sort()
print("Sorted:", numbers)
```

Output:

```text
Count: 2
Removed: 10
Sorted: [5, 10, 20, 30]
```

`count` finds two tens. `pop()` removes the last ten. After adding five and sorting, the result is `[5, 10, 20, 30]`.

`sort()` changes the list and returns `None`. `sorted(numbers)` gives a new sorted list. Do not write `numbers = numbers.sort()`.

### Aliasing means two names for the same list {#aliasing-means-two-names-for-the-same-list}

Cloning means making another list as a copy.

```python
original = [10, 20]
alias = original
clone = original.copy()
alias.append(30)
clone[0] = 99
print("Original:", original)
print("Alias:", alias)
print("Clone:", clone)
```

Output:

```text
Original: [10, 20, 30]
Alias: [10, 20, 30]
Clone: [99, 20]
```

`alias = original` does not copy the list. Both names point to the same list. So adding 30 through `alias` also changes what we see through `original`.

`clone = original.copy()` makes a new outer list. Changing its first item does not change the original list's first item.

### A list inside a list {#a-list-inside-a-list}

A **shallow copy** copies only the outer list. Inner lists are still shared. A **deep copy** also copies inner lists for ordinary nested data. Use `copy.deepcopy` when those inner lists must be separate.

`original[:]` and `list(original)` also make shallow copies.

### Passing a list to a function {#passing-a-list-to-a-function}

A function can change a passed list using `append` or item assignment. The main code then sees that change. But assigning a new list to the function's local name does not change the caller's name.

**For 10 to 15 marks:** Define lists, explain operations and at least five methods, show outputs, and explain aliases, copies, and list inputs to a function.

## Answer 2 Tuples mutability and list comparison {#answer-2-tuples-mutability-and-list-comparison}

**Study first:** Tuples were asked in 3 papers. Mutable and immutable data were asked in 4 papers.

**Question:** Explain tuples. Compare lists and tuples. Explain tuple assignment and returned values.

### Meaning {#meaning-1}

A **tuple** keeps items in order, but its own item slots cannot be changed. The word for this is **immutable**.

It can still be read and searched. `values.count(x)` counts occurrences of x. `values.index(x)` gives its first position and raises `ValueError` if x is missing.

`len(values)` counts all items. Unlike `count()` and `index()`, `len()` is a built-in function, not a tuple method.

Parentheses are common in tuple notation. For a one-item tuple, the comma is needed: `(5,)`. Read the example before comparing tuples with lists.

Source: [eStudyHindi: Python tuple methods](https://estudyhindi.com/2025/01/19/tuple-methods-python-hindi/).

```python
point = (3, 4)
one_item = (5,)
print(point[0])
print(point + (5,))
print(type(one_item).__name__)
```

Output:

```text
3
(3, 4, 5)
tuple
```

`point[0]` gives three. Adding `(5,)` makes a new tuple. It does not change `point`.

For one item, the comma matters. `(5,)` is a tuple. `(5)` is just the number five.

### What immutability means {#what-immutability-means}

If `point = (3, 4)`, then `point[0] = 9` causes `TypeError`. We cannot replace that item.

But we can give the variable a new tuple. For example, `point = (9, 4)` is allowed. The name now points to a different tuple.

A tuple can hold a list. We cannot replace that list in the tuple, but we can change the list itself.

```python
record = ([10, 20], "marks")
record[0].append(30)
print(record)
```

Output: `([10, 20, 30], 'marks')`.

The tuple still holds the same list. The list now has an extra item. So a tuple's fixed items do not make every object inside it unchangeable.

### Compare lists and tuples {#compare-lists-and-tuples}

| Point | List | Tuple |
| --- | --- | --- |
| Example | `[10, 20]` | `(10, 20)` |
| Change an item directly | Yes | No |
| Add or remove items directly | Yes | No |
| Common methods | `append`, `pop`, `sort` | `count`, `index` |
| Usual use | Values that may change | A fixed group, such as a point |
| Use as a dictionary key | No | Sometimes, if all items are suitable |

**Hashable** means Python can use the value as a key. Python gives it a number called a hash. That number must stay the same while it is used as a key. A tuple of numbers can be a key. A tuple containing a list cannot.

Lists, dictionaries, and sets are mutable. Numbers, strings, and tuples are immutable.

### Tuple assignment and function results {#tuple-assignment-and-function-results}

```python
def total_and_count(values):
    return sum(values), len(values)

a, b = 10, 20
a, b = b, a
total, count = total_and_count([10, 20, 30])
print(a, b)
print(total, count)
```

Output:

```text
20 10
60 3
```

`return sum(values), len(values)` gives two results as one tuple. `total, count = ...` takes out those results into two names. This is called **unpacking**.

`a, b = b, a` uses the same idea to swap values. Normally, the number of names on the left must match the number of given values.

**For 10 to 15 marks:** Write the meaning, operations, examples, immutability rule, list comparison, and tuple assignment with function results.

## Answer 3 Dictionaries operations methods and copying {#answer-3-dictionaries-operations-methods-and-copying}

**Study first:** Asked in 3 of 6 papers.

**Question:** Explain dictionaries and their methods. Explain ways to copy a dictionary.

### Meaning {#meaning-2}

A **dictionary** stores pairs: a **key** and its **value**. The key finds the value. In `{"course": "MCA"}`, `"course"` is the key.

Each key has one current value. Assigning to that key again replaces its value. We can add or remove pairs, so a dictionary is mutable.

Keys must be **hashable**: Python must be able to use them reliably for lookup. Strings and numbers are common choices.

Modern Python dictionaries keep insertion order. Look up a value by its key, rather than by an item position as in a list.

Source: [eStudyHindi: Python dictionaries](https://estudyhindi.com/2026/04/24/dictionary-python-hindi/).

```python
student = {"roll": 101, "name": "Asha", "marks": 75}
print(student["name"])
student["marks"] = 80
student["course"] = "MCA"
print(student.get("marks"))
print(student.get("city", "Not given"))
```

Output:

```text
Asha
80
Not given
```

### How this works {#how-this-works}

`student["name"]` reads a value using its key. Giving a new value to `student["marks"]` changes that entry. A new key such as `"course"` adds an entry.

`get` can give a default when a key is absent. Here the city is missing, so it gives `"Not given"`. Reading an absent key with brackets causes `KeyError`.

### Useful operations and methods {#useful-operations-and-methods}

| Code | Work |
| --- | --- |
| `len(d)` | Count entries |
| `key in d` | Check whether a key exists |
| `d.keys()` | Get a view of keys |
| `d.values()` | Get a view of values |
| `d.items()` | Get a view of key and value pairs |
| `d.get(key, default)` | Read a value or use the default |
| `d.update(other)` | Add or change entries |
| `d.pop(key)` | Remove an entry and give back its value |
| `del d[key]` | Delete an entry |
| `d.clear()` | Remove all entries |
| `d.copy()` | Make a shallow copy |

A view lets us look at the dictionary's current contents. A loop such as `for key, value in d.items():` reads each pair.

`in` normally checks keys. Use `in d.values()` to check values. Modern Python keeps dictionary entries in the order in which they were added.

### Assignment does not copy {#assignment-does-not-copy}

```python
original = {"marks": 70}
alias = original
alias["marks"] = 90
print(original["marks"])
```

Output: `90`.

Both names point to the same dictionary. Changing it through one name is visible through the other.

### Shallow and deep copies {#shallow-and-deep-copies}

`d.copy()`, `dict(d)`, `{**d}`, and `{k: v for k, v in d.items()}` make new outer dictionaries. These are shallow copies. Any inner list is still shared.

```python
import copy

original = {"marks": [70, 80]}
shallow = original.copy()
deep = copy.deepcopy(original)
shallow["marks"].append(90)
print("Original:", original)
print("Deep:", deep)
```

Output:

```text
Original: {'marks': [70, 80, 90]}
Deep: {'marks': [70, 80]}
```

Adding 90 through the shallow copy changes the shared inner list. The deep copy has a separate inner list, so it keeps only 70 and 80.

Use a shallow copy when only the outer dictionary needs to be separate. Use a deep copy when inner mutable data must be separate too.

**For 10 to 15 marks:** Define keys and values, explain operations and methods, give examples, and compare assignment, shallow copy, and deep copy with outputs.

## Answer 4 List comprehension {#answer-4-list-comprehension}

**Study next:** Asked in May 2024. It is in the syllabus.

**Question:** What is list comprehension? Why do we use it?

### Meaning {#meaning-3}

List comprehension is a short way to make a new list. We can do some work on every item and keep the results. We can also choose only the items we want.

The technical name is long, but the idea is simple: make a list using a short expression and a loop.

### Form {#form}

```text
[expression for item in iterable]
[expression for item in iterable if condition]
```

`expression` means the value to put in the new list. `item` is the current input value. `iterable` means something we can read one item at a time, such as a list. `condition` is an optional test.

### Normal loop and short form {#normal-loop-and-short-form}

```python
squares_loop = []
for number in range(1, 6):
    squares_loop.append(number * number)

squares_short = [number * number for number in range(1, 6)]
print(squares_loop)
print(squares_short)
```

Output:

```text
[1, 4, 9, 16, 25]
[1, 4, 9, 16, 25]
```

Both forms make the same list. Each number from one to five is multiplied by itself. The new list holds the five squares.

In the normal loop, we create an empty list and call `append` each time. The short form puts this work in one line.

### Choosing items and choosing results {#choosing-items-and-choosing-results}

```python
numbers = [1, 2, 3, 4, 5, 6]
even_squares = [n * n for n in numbers if n % 2 == 0]
labels = ["even" if n % 2 == 0 else "odd" for n in numbers]
print(even_squares)
print(labels)
```

Output:

```text
[4, 16, 36]
['odd', 'even', 'odd', 'even', 'odd', 'even']
```

The first expression keeps only even numbers. An even number has remainder zero when divided by two. It then squares each kept number.

The second expression keeps all six numbers. It chooses either the word `"even"` or `"odd"` for each one.

A filtering `if` comes after the loop part. An `if else` that chooses the result comes before the loop part.

### Other examples {#other-examples}

`[word.upper() for word in ["python", "exam"]]` gives `['PYTHON', 'EXAM']`.

`[x for x in [1, -2, 3] if x > 0]` gives `[1, 3]`.

We can use two loop parts too. `[item for row in [[1, 2], [3, 4]] for item in row]` gives `[1, 2, 3, 4]`. It reads one row, then each item in that row.

### Good points and limits {#good-points-and-limits}

This form saves lines. It makes a simple list task easy to see. But a long expression can be hard to read. Use a normal loop for many steps or difficult error handling.

For N items, a simple comprehension takes O(N) time. If it makes N results, the new list needs O(N) memory. It builds the whole list, rather than giving one result at a time.

**For 10 to 15 marks:** Write the meaning and form, explain the parts, compare with a normal loop, show filtering examples and outputs, and give good points and limits.

## Answer 5 Selection sort and comparison count {#answer-5-selection-sort-and-comparison-count}

**Study next:** Asked in November 2023.

**Question:** Explain selection sort. Count the comparisons for the given list.

### Meaning {#meaning-4}

Sorting means putting values in order. Here we use small to large.

Selection sort finds the smallest value and puts it in the first place. Then it finds the smallest value in the remaining part and puts it in the second place. It repeats this work.

The left part is sorted. The right part still needs sorting. A **pass** is one full round of this work.

### Steps {#steps}

1. Start at the first unsorted place.
2. Treat its value as the smallest so far.
3. Compare it with all later values.
4. Remember where the smallest value is.
5. Swap that value into the starting place.
6. Move one place right and repeat.

### Program {#program}

```python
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
```

Output:

```text
Sorted: [2, 3, 5, 5, 7, 8, 8, 23, 23, 87]
Comparisons: 45
```

`minimum` stores the index of the smallest value found so far. The inner loop looks through the remaining items. After it ends, the swap puts that value in the correct place.

The first line copies the list. This keeps the original input unchanged.

### Count comparisons in the old paper {#count-comparisons-in-the-old-paper}

The exact list has ten items. Count repeated numbers as separate items.

```text
9 + 8 + 7 + 6 + 5 + 4 + 3 + 2 + 1 = 45
General formula = N × (N - 1) / 2
For N = 10: 10 × 9 / 2 = 45
```

We count comparisons between items, not checks of loop conditions. The first pass compares nine later items. The next compares eight. The last compares one. This gives 45.

Repeated numbers do not reduce the count in this form of selection sort.

### Passes for the paper list {#passes-for-the-paper-list}

| Pass | List after the pass |
| --- | --- |
| 1 | `[2, 5, 8, 23, 87, 3, 23, 8, 7, 5]` |
| 2 | `[2, 3, 8, 23, 87, 5, 23, 8, 7, 5]` |
| 3 | `[2, 3, 5, 23, 87, 8, 23, 8, 7, 5]` |
| 4 | `[2, 3, 5, 5, 87, 8, 23, 8, 7, 23]` |
| 5 | `[2, 3, 5, 5, 7, 8, 23, 8, 87, 23]` |
| 6 | `[2, 3, 5, 5, 7, 8, 23, 8, 87, 23]` |
| 7 | `[2, 3, 5, 5, 7, 8, 8, 23, 87, 23]` |
| 8 | `[2, 3, 5, 5, 7, 8, 8, 23, 87, 23]` |
| 9 | `[2, 3, 5, 5, 7, 8, 8, 23, 23, 87]` |


### Time memory and equal values {#time-memory-and-equal-values}

The number of comparisons grows like N squared. We write this as O(N²). It happens even when the input is already sorted.

The sort itself needs only a few extra values, or O(1) extra memory. Our function also makes a copy of N items, so that copy needs O(N) memory.

The method is easy to understand but slow for large lists. It makes at most N minus one swaps that actually exchange different positions.

It is usually **not stable**. Stable means equal items keep their original relative order. A long-distance swap can change that order.

**For 10 to 15 marks:** Write the meaning, steps, program, output, passes, comparison formula, and time and memory. For the old-paper list, clearly show the answer **45**.

## Answer 6 Bubble sort and passes {#answer-6-bubble-sort-and-passes}

**Study next:** Asked in May 2024.

**Question:** Explain bubble sort and show the passes for the given list.

### Meaning {#meaning-5}

Bubble sort checks two items next to each other. If the left item is larger, it swaps them. It keeps moving right.

At the end of a pass, the largest remaining item reaches the right end. The next pass does not need to check that final item again.

### Steps {#steps-1}

1. Start at the first pair of items.
2. Compare the two items.
3. Swap them if they are in the wrong order.
4. Move to the next pair.
5. At the end, reduce the part still needing sorting.
6. Repeat. Stop early if a full pass makes no swaps.

### Program {#program-1}

```python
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
```

Output:

```text
[2, 3, 3, 5, 8, 19, 23, 43, 52, 79, 87, 95]
```

`end` marks the end of the part we still need to check. `j` and `j + 1` are neighbouring positions.

`swapped` starts as false. A swap makes it true. If it stays false through a whole pass, the list is already sorted and we stop.

### Passes for the exact paper list {#passes-for-the-exact-paper-list}

This version moves from left to right.

| Pass | List after the pass | Swaps made |
| --- | --- | --- |
| 1 | `[79, 23, 5, 8, 2, 87, 3, 19, 43, 52, 3, 95]` | 11 |
| 2 | `[23, 5, 8, 2, 79, 3, 19, 43, 52, 3, 87, 95]` | 9 |
| 3 | `[5, 8, 2, 23, 3, 19, 43, 52, 3, 79, 87, 95]` | 8 |
| 4 | `[5, 2, 8, 3, 19, 23, 43, 3, 52, 79, 87, 95]` | 4 |
| 5 | `[2, 5, 3, 8, 19, 23, 3, 43, 52, 79, 87, 95]` | 3 |
| 6 | `[2, 3, 5, 8, 19, 3, 23, 43, 52, 79, 87, 95]` | 2 |
| 7 | `[2, 3, 5, 8, 3, 19, 23, 43, 52, 79, 87, 95]` | 1 |
| 8 | `[2, 3, 5, 3, 8, 19, 23, 43, 52, 79, 87, 95]` | 1 |
| 9 | `[2, 3, 3, 5, 8, 19, 23, 43, 52, 79, 87, 95]` | 1 |
| 10 | `[2, 3, 3, 5, 8, 19, 23, 43, 52, 79, 87, 95]` | 0 |

After the first pass, 95 is at the end. After the second, 87 is in its final place. The final checked pass makes no swaps.

A pass is a full round through the current part of the list. One swap by itself is not a pass.

### Small dry run {#small-dry-run}

Start with `[5, 1, 4]`.

- Compare five and one. Swap: `[1, 5, 4]`.
- Compare five and four. Swap: `[1, 4, 5]`.
- In the next pass, one and four are correct. No swap happens, so stop.

### Time memory and stability {#time-memory-and-stability}

The worst and usual average time are O(N²). For an already sorted list, the no-swap test lets this version stop after one pass. That best time is O(N).

The sorting work needs O(1) extra memory. The copy made in this function adds O(N) memory.

This version is stable. Equal values stay in their earlier relative order because we swap only when the left value is greater, not equal.

Bubble sort is easy to trace. But many comparisons and swaps make it slow for a large unsorted list.

**For 10 to 15 marks:** Explain the idea and steps, give the code and output, show passes, and explain early stopping, time, memory, and stability.

## Answer 7 Insertion sort {#answer-7-insertion-sort}

**Study next:** Asked in December 2024.

**Question:** Read N numbers and sort them using insertion sort.

### Meaning {#meaning-6}

Insertion sort takes one value and puts it in the correct place among the values already sorted.

Think of arranging cards in your hand. Take the next card, move larger cards right, and place the new card in the empty space.

In the program, the next value is called the **key**. Here key means the value being placed, not a search target.

### Steps {#steps-2}

1. Treat the first item as already sorted.
2. Take the second item as the key.
3. Look at the items to its left.
4. Move each larger item one place right.
5. Put the key in the space left.
6. Repeat for every remaining item.

### Program {#program-2}

```python
def insertion_sort(values):
    values = values.copy()
    for i in range(1, len(values)):
        key = values[i]
        j = i - 1
        while j >= 0 and values[j] > key:
            values[j + 1] = values[j]
            j -= 1
        values[j + 1] = key
    return values

numbers = [5, 2, 4, 1, 3]
print(insertion_sort(numbers))
```

Output: `[1, 2, 3, 4, 5]`.

`i` chooses the next key. `j` moves left through the sorted part. `values[j + 1] = values[j]` shifts a larger item right. The last line places the key.

The `j >= 0` test stops us from going before the first item. The comparison is done only while this is true.

### Read N numbers {#read-n-numbers}

Read `n = int(input("How many numbers: "))`. Start `numbers = []`. Use a loop that runs N times and adds each input with `numbers.append(int(input("Number: ")))`.

Then call `insertion_sort(numbers)`. We can also read space-separated numbers using the input line shown in Unit 2.

### Working by hand {#working-by-hand}

| Pass | Key | List after placing the key |
| --- | --- | --- |
| 1 | 2 | `[2, 5, 4, 1, 3]` |
| 2 | 4 | `[2, 4, 5, 1, 3]` |
| 3 | 1 | `[1, 2, 4, 5, 3]` |
| 4 | 3 | `[1, 2, 3, 4, 5]` |

In pass three, five, four, and two move right. One takes the first place.

### Time and memory {#time-and-memory}

For a sorted list, little shifting is needed. The best time is O(N). The average and worst time are O(N²).

The sorting work needs O(1) extra memory. Our copied list adds O(N) memory. This version is stable because equal items do not move past one another.

| Sort | Main idea | Best time | Worst time |
| --- | --- | --- | --- |
| Selection | Find the smallest and swap | O(N²) | O(N²) |
| Bubble with early stop | Swap wrong neighbouring pairs | O(N) | O(N²) |
| Insertion | Shift larger items and place the key | O(N) | O(N²) |

**For 10 to 15 marks:** Write the meaning, steps, input method, program, output, passes, time, memory, and comparison if asked.
