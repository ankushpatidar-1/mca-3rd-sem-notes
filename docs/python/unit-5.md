---
title: "Unit 5 Files Modules and Packages"
sidebar_label: "Unit 5: Files Modules and Packages"
---

This unit shows how to keep data in files, handle errors, and reuse code. Study files and errors first. Then learn modules, packages, and command line inputs.

The counts are in [01 Important Topics and Repeated Questions](./important-topics.md). The extra NumPy and pandas answer is last because these tools are not named in this syllabus.

## Answer 1 Text files and file object operations {#answer-1-text-files-and-file-object-operations}

**Study first:** Direct file questions were asked in 4 of 6 papers. File copying is counted separately.

**Question:** Explain text files and their operations. Write a program to read a file line by line.

### Meaning {#meaning}

A file keeps data so we can use it later. A text file keeps text, such as student names or notes.

To use a file, we open it, read or write, and close it. `open()` gives us a **file object**. We use this object to do work with the file.

The `with` statement closes the file when its block ends. It also closes the file if an error makes us leave the block.

### File modes {#file-modes}

A **mode** chooses the work.

| Mode | Work | Remember |
| --- | --- | --- |
| `r` | Read | File must exist |
| `w` | Write | Clears old contents; creates a missing file |
| `a` | Add at the end | Keeps old contents; creates a missing file |
| `x` | Create only | Fails if file exists |
| `b` | Use bytes | Combine with a mode, such as `rb` |
| `+` | Read and write | Combine with a mode, such as `r+` |

Text is the default. Use `encoding="utf-8"` for text, not binary data.

Source: [eStudyHindi: Python file handling](https://estudyhindi.com/2026/04/24/file-handling-python-hindi-2/).

### Write add and read {#write-add-and-read}

```python
with open("practice.txt", "w", encoding="utf-8") as file:
    file.write("Python is easy\n")
    file.write("Practise daily\n")

with open("practice.txt", "a", encoding="utf-8") as file:
    file.write("Revise programs\n")

with open("practice.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line, end="")
```

Output:

```text
Python is easy
Practise daily
Revise programs
```

The first block writes two lines. The second adds a third line. The last reads the file and shows it.

`
` means a new line. `write()` does not add it automatically. `end=""` stops `print()` from adding another new line.

### Useful methods {#useful-methods}

| Tool | Work |
| --- | --- |
| `read()` | Read remaining text |
| `readline()` | Read one line |
| `readlines()` | List remaining lines |
| `write(text)` | Write text |
| `writelines(items)` | Write strings without adding line breaks |
| `tell()` | Get a position marker |
| `seek(0)` | Return to the start |
| `close()` | Close the file |

Use `for line in file` for line-by-line reading. In text mode, the position marker is not always a character count.

Source: [eStudyHindi: Python file handling](https://estudyhindi.com/2026/04/24/file-handling-python-hindi-2/).

### Read the old paper's file line by line {#read-the-old-paper-s-file-line-by-line}

```python
def display_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                print(line, end="")
    except FileNotFoundError:
        print("File not found")

# Create rgvp.txt before running this call.
display_file("rgvp.txt")
```

Create `rgvp.txt` first. If it contains `Hello Python`, the program shows `Hello Python`. If the file is missing, it shows `File not found`.

The function takes a filename. The loop gets one line at a time. This avoids keeping the whole file in memory at once.

**For 10 to 15 marks:** Write the meaning, file steps, mode table, methods, program, output, and line explanations. Mention that `w` clears old contents and `with` closes the file.

## Answer 2 Errors and exception handling {#answer-2-errors-and-exception-handling}

**Study first:** Asked in 5 of 6 papers.

**Question:** What is an exception? Explain how Python handles exceptions.

### Types of problems {#types-of-problems}

A **syntax error** means the code breaks Python's grammar, such as a missing colon. Fix it before that code can run.

An **exception** interrupts work while a program is running. Examples include dividing by zero, opening a missing file, or using a missing dictionary key.

A **logic error** gives a wrong answer even though the program runs. Exception handling cannot fix a wrong formula.

Use `try` for work that may fail and `except` for a matching error. `else` runs after a successful `try`; `finally` handles work needed when leaving the structure during normal execution.

Source: [eStudyHindi: Python exception handling](https://estudyhindi.com/2026/04/22/exception-handling-python-hindi-2/).

### Common exceptions {#common-exceptions}

| Name | Easy meaning or cause |
| --- | --- |
| `ZeroDivisionError` | Tried to divide by zero |
| `ValueError` | The value is unsuitable, such as `int("hello")` |
| `TypeError` | The types do not fit the task, such as `"2" + 2` |
| `IndexError` | A list position does not exist |
| `KeyError` | A dictionary key is absent |
| `NameError` | Python cannot find the name |
| `FileNotFoundError` | The file is missing |
| `PermissionError` | The program is not allowed to access the file |

### Four parts {#four-parts}

```text
try:
    statements that may raise an exception
except SomeError:
    response to that error
else:
    work to do if the try block succeeded
finally:
    work to do when leaving this structure
```

`try` contains the work that might fail. `except` says what to do for a matching error. `else` runs if the `try` part succeeds. `finally` runs when leaving this structure during normal Python execution.

### Program {#program}

```python
def divide_text(first, second):
    try:
        a = float(first)
        b = float(second)
        result = a / b
    except ValueError:
        print("Please use numbers")
    except ZeroDivisionError:
        print("Cannot divide by zero")
    else:
        print("Answer:", result)
    finally:
        print("Attempt finished")

divide_text("10", "2")
divide_text("10", "0")
divide_text("hello", "2")
```

Output:

```text
Answer: 5.0
Attempt finished
Cannot divide by zero
Attempt finished
Please use numbers
Attempt finished
```

### Working steps {#working-steps}

For `"10"` and `"2"`, both become numbers. The division gives five. No handler is needed. The `else` part shows the answer.

For `"10"` and `"0"`, division fails. The `ZeroDivisionError` handler shows a message.

For `"hello"`, the change to a number fails. The `ValueError` handler shows a different message.

The `finally` part prints `Attempt finished` for each call.

### Raise an error {#raise-an-error}

Use `raise` to report a problem we find ourselves. For example, a function can check `if age < 0: raise ValueError("Age cannot be negative")`.

We can make our own exception type too, such as `class InvalidMarkError(Exception): pass`. This is a child of Python's Exception class.

### Important rules {#important-rules}

An error skips the remaining lines of that `try` part. Python runs the first matching handler. If no handler matches, Python looks for one in the calling code. If none is found, it reports the unhandled error.

Catch errors that the program can deal with. Do not hide every problem with an empty handler. Handling an exception also does not fix a wrong formula.

`finally` cannot be relied on after power loss or sudden process termination. For normal file closing, prefer `with`.

**For 10 to 15 marks:** Define the problems, give common exception names, explain the four parts, write the program and output, trace the calls, and explain `raise`.

Reference: [Python errors and exceptions](https://docs.python.org/3/tutorial/errors.html).

## Answer 3 Modules namespaces and packages {#answer-3-modules-namespaces-and-packages}

**Study next:** Modules and namespaces were asked in 2 papers. Making a package was asked in 1 paper.

**Question:** Explain modules, namespaces, imports, and package creation.

### Module meaning {#module-meaning}

A module is a group of Python code that we can use in another program. A simple module is a `.py` file with functions or classes.

For example, we can keep useful maths functions in one file. Other programs can import that file and use them. **Import** means bringing the module or its names into use.

### Make a module {#make-a-module}

Save this as `calculator.py`:

```python
def add(a, b):
    return a + b

def square(value):
    return value * value
```

Save the next code as `use_calculator.py` in the same folder:

```python
import calculator

print(calculator.add(10, 20))
print(calculator.square(5))
```

Run `python3 use_calculator.py`. Output:

```text
30
25
```

`import calculator` lets us use that module. `calculator.add` tells Python which module has the function.

### Ways to import {#ways-to-import}

| Code | Example call |
| --- | --- |
| `import math` | `math.sqrt(25)` |
| `from math import sqrt` | `sqrt(25)` |
| `import math as m` | `m.sqrt(25)` |

In the third form, `m` is a short name for math. Avoid `import *` in these examples. It can make it hard to know where a name came from.

### Namespace meaning {#namespace-meaning}

A namespace links names to objects. Think of it as a name list used by Python. Each module has its own names.

Two modules can both have a function named `show`. `first.show()` uses one module. `second.show()` uses the other. The module name helps Python and the reader choose the right function.

This avoids name clashes, which happen when we try to use the same name for different things in one place.

### Package meaning {#package-meaning}

A package keeps related modules under one name. For a simple regular package, make a folder with an `__init__.py` file.

Use this structure:

```text
project/
    main.py
    mypackage/
        __init__.py
        arithmetic.py
```

Keep `__init__.py` empty for this example. Put this in `mypackage/arithmetic.py`:

```python
def multiply(a, b):
    return a * b
```

Put this in `main.py`:

```python
from mypackage.arithmetic import multiply

print(multiply(6, 7))
```

Run `python3 main.py` from the project folder. Output: `42`.

### Steps and benefits {#steps-and-benefits}

Make the folder, add `__init__.py`, add a module, write the function, and import it from the main program. The dotted name shows the package and module.

Python also supports a type called a namespace package without `__init__.py`. For this beginner exam example, use the regular package form shown above.

Modules and packages save repeated code. They split a large program into smaller parts. A module is one code unit. A package can hold several modules and other packages.

**For 10 to 15 marks:** Give the meanings, benefits, import forms, namespace example, folder diagram, and full steps to make and use a package.

## Answer 4 Command line arguments and copying a file {#answer-4-command-line-arguments-and-copying-a-file}

**Study first:** Command line arguments were asked in 3 papers. File copying was asked in May 2024.

**Question:** Explain command line arguments and use them to copy a file.

### Meaning {#meaning-1}

The command line is where we type a command to run a program. We can give inputs after the script name. These inputs are called **command line arguments**.

Python keeps them in `sys.argv`, which is a list of strings. `sys.argv[0]` is the script name. The next items are the inputs we gave.

### Example {#example}

Save as `add_arguments.py`:

```python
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
```

Run `python3 add_arguments.py 10 20`. Output: `Sum = 30.0`.

There are three entries: the script name, `"10"`, and `"20"`. `float` changes the two text inputs into numbers. The length check stops the program from reading missing inputs.

If a filename has spaces, put quotes around it in the command.

### File copy steps {#file-copy-steps}

1. Get source and destination names from the arguments.
2. Check that the names do not mean the same file.
3. Open the source to read and the destination to write.
4. Read a small block and write it to the destination.
5. Repeat until nothing is left.
6. Close both files and show the result.

Source means the file we copy from. Destination means the file we copy to.

### Program {#program-1}

Save as `copy_file.py`:

```python
import sys
from pathlib import Path


def copy_file(source, destination):
    source = Path(source)
    destination = Path(destination)
    if source.resolve() == destination.resolve():
        raise ValueError("Choose a different destination")
    if destination.exists() and source.samefile(destination):
        raise ValueError("Choose a different destination")
    with open(source, "rb") as reader:
        with open(destination, "wb") as writer:
            while True:
                block = reader.read(4096)
                if not block:
                    break
                writer.write(block)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 copy_file.py source destination")
    else:
        try:
            copy_file(sys.argv[1], sys.argv[2])
            print("File copied")
        except (OSError, ValueError) as error:
            print("Copy failed:", error)
```

Run `python3 copy_file.py source.txt destination.txt`. For a successful copy, output is `File copied`.

### How it works {#how-it-works}

`Path` helps us work with filenames. `resolve()` checks the full path. `samefile()` checks whether two names refer to the same existing file. These checks help avoid copying a file over itself.

`rb` reads bytes. `wb` writes bytes. Using bytes copies text or other file data without changing it. The destination is created, or its old contents are replaced.

`read(4096)` reads at most 4096 bytes each time. An empty block means the end. `break` then stops the loop.

The two `with` blocks close the files. The error handler catches file problems and the same-file check's `ValueError`.

`if __name__ == "__main__"` runs the command line part when we run this file directly. Importing it lets another program use the function without starting that part.

For N bytes, time is O(N). The block size stays fixed, so the extra buffer memory is O(1).

**For 10 to 15 marks:** Explain arguments and `sys.argv`, give an input example, then the copy steps, program, run command, output, and important lines.

## Answer 5 Word count in a text file {#answer-5-word-count-in-a-text-file}

**Study next:** Asked in December 2025. It is also in the syllabus.

**Question:** Count words in a text file and handle file errors.

### Meaning {#meaning-2}

We want to read a text file and count its words. We need a clear rule for what counts as a word.

Here a word is a group of characters separated by a space, tab, or newline. These separators are called **whitespace**.

`split()` without an argument separates text at whitespace. Extra spaces do not make extra words. A blank line gives no words.

### Steps {#steps}

1. Set the total to zero.
2. Open the file for reading.
3. Read a line.
4. Split it into words.
5. Add the number of words to the total.
6. Repeat for all lines.
7. Show the total or an error message.

### Program {#program-2}

```python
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
```

Create `words.txt` with this text:

```text
Python is easy
Read every day
```

Output:

```text
Words = 6
```

### Working by hand {#working-by-hand}

| Line | Words | Running total |
| --- | --- | --- |
| Python is easy | Python, is, easy | 3 |
| Read every day | Read, every, day | 6 |

The first line has three words. The next line has three more. The answer is six.

`line.split()` gives a list of words. `len` counts them. `total += ...` adds that count. The function returns the final total.

### Handling errors {#handling-errors}

`FileNotFoundError` means the file is missing. `UnicodeDecodeError` means the file's bytes cannot be read using the chosen text encoding. `OSError` can handle other file problems, such as no permission.

The `with` block closes the file even when reading raises an error. The function does the counting. The code outside it shows the result or a message.

### Other cases {#other-cases}

An empty file gives zero. Several spaces between two words still act as one separation. Under this rule, `"Hello, world!"` has two words. The punctuation stays with the text. A number written in the text is also counted as a word.

For several files, call `count_words` once for each filename. Handle errors for each file if the others should still be counted.

### Work and memory {#work-and-memory}

Time grows with the amount of text. The program reads one line at a time. Its temporary memory depends on the longest line and the words in that line. It does not keep the full file at once.

**For 10 to 15 marks:** Explain the word rule, steps, code, sample file, output, dry run, errors, and memory use.

## Answer 6 Standard library tools for file operations {#answer-6-standard-library-tools-for-file-operations}

**Study next:** Asked in June 2025.

**Question:** Explain Python tools for working with files and folders.

### Meaning {#meaning-3}

File operations are tasks such as reading, writing, copying, moving, and finding files. A folder holds files and other folders. The technical word **directory** also means folder.

Python comes with a **standard library**. This is a set of ready-made tools. We do not have to install these tools separately.

### Main tools {#main-tools}

| Tool | Main work | Example |
| --- | --- | --- |
| `open` | Read or write contents | `open("notes.txt")` |
| `pathlib` | Work with file and folder paths | `Path("notes.txt").exists()` |
| `os` | Do system-related work | `os.listdir(".")` |
| `shutil` | Copy and move files | `shutil.copyfile(source, target)` |
| `glob` | Find filenames using a pattern | `glob.glob("*.txt")` |

A **path** is an address for a file or folder. A pattern such as `*.txt` means filenames ending in `.txt`.

### Program {#program-3}

```python
from pathlib import Path
import shutil

folder = Path("file_practice")
folder.mkdir(exist_ok=True)
source = folder / "original.txt"
target = folder / "copied.txt"

source.write_text("Python notes\n", encoding="utf-8")
shutil.copyfile(source, target)
print(target.read_text(encoding="utf-8"), end="")
print(sorted(path.name for path in folder.glob("*.txt")))
```

Output in a new practice folder:

```text
Python notes
['copied.txt', 'original.txt']
```

### Working steps {#working-steps-1}

1. `Path("file_practice")` gives us a path object.
2. `mkdir` creates that folder. `exist_ok=True` allows it to exist already.
3. `/` joins the folder path and filename.
4. `write_text` writes our text to the source file.
5. `copyfile` copies the contents to the target.
6. `read_text` reads the copy so we can show it.
7. `glob("*.txt")` finds the text files there.

### Choosing a tool {#choosing-a-tool}

Use `open` to process lines or blocks. Use `pathlib` to build and check paths. Use `shutil` for copying or moving. Use `glob` or `Path.glob` to find matching files.

`shutil.copy2` also tries to copy supported file details, such as saved time information. These extra details are called **metadata**. `shutil.move` moves a file or folder.

The paper uses the word packages broadly. In an answer, name these real library modules and explain their tasks. They are not all extra packages that need installation.

### Errors and large files {#errors-and-large-files}

File work can fail if a name is wrong or access is not allowed. Handle a suitable `OSError`, such as `FileNotFoundError` or `PermissionError`.

`read_text` reads the whole file into memory. For a large file, read one line or block at a time instead.

**For 10 to 15 marks:** Define file operations, compare the tools, explain the program and output, and give errors and large-file points.

## Answer 7 Format operator and formatted output {#answer-7-format-operator-and-formatted-output}

**Study next:** Asked in May 2024. It is in the syllabus.

**Question:** Explain the format operator with examples.

### Meaning {#meaning-4}

Formatting means choosing how a value looks in the output. We can put a name into a sentence or show a number with two decimal places.

The `%` sign has two uses. With numbers it finds a remainder. With a string on the left it can put values into text.

For example, `10 % 3` gives one. But `"Mark: %d" % 75` gives the text `"Mark: 75"`.

### Format codes {#format-codes}

| Code | Work | Example |
| --- | --- | --- |
| `%s` | Show as text | `"Name: %s" % "Asha"` |
| `%d` | Show an integer | `"Roll: %d" % 101` |
| `%f` | Show a decimal number | `"%f" % 2.5` |
| `%.2f` | Show two digits after the decimal point | `"%.2f" % 2.5` |
| `%5d` | Use at least five character spaces | `"%5d" % 12` |
| `%%` | Show a percent sign | `"%d%%" % 75` |

### Program {#program-4}

```python
name = "Asha"
roll = 101
average = 78.456
print("Name: %s" % name)
print("Roll: %d, Average: %.2f" % (roll, average))
print("Progress: %d%%" % 75)
print("[%5d]" % 12)
```

Output:

```text
Name: Asha
Roll: 101, Average: 78.46
Progress: 75%
[   12]
```

### How it works {#how-it-works-1}

`%s` puts the name into the first line. `%d` puts in the roll number. `%.2f` shows the average with two decimal places, giving 78.46.

When we give several values, we put them in a tuple. Their order must match the format codes.

`%5d` gives a minimum width of five. The number 12 uses two spaces, so three spaces are added before it. The brackets in the output help us see those spaces. A longer number is not cut down just because the width is five.

`%%` prints one percent sign in the formatted text.

### Other ways {#other-ways}

`"Average: {:.2f}".format(average)` uses the string's `format` method.

`f"Average: {average:.2f}"` is called an **f-string**. It puts the value inside the text. Both forms can give `Average: 78.46` here.

Formatting changes the displayed text. It does not change the saved number. Later calculations can still use 78.456.

### Uses and errors {#uses-and-errors}

Formatting helps make result sheets, bills, and reports easy to read. It can keep decimal places and column widths consistent.

The values must fit the codes. Text that is not a number does not fit an integer code. Giving too many or too few values can cause an error too.

**For 10 to 15 marks:** Give the meaning, both uses of `%`, code table, full example and output, width and decimal explanation, and newer forms if asked.

## Optional historical answer NumPy and pandas {#optional-historical-answer-numpy-and-pandas}

**Read last:** Asked only in November 2022 Q7b. These tools are not named in the given syllabus.

**Question:** Explain NumPy and pandas with examples.

### NumPy {#numpy}

NumPy is an extra Python library for working with numbers. It is not part of the standard library.

Its main data type is an array, called `ndarray`. A numeric array keeps many numbers of a common type. It can also have rows and columns.

### NumPy program {#numpy-program}

```python
import numpy as np

marks = np.array([60, 70, 80])
print(marks + 5)
print(marks.mean())
```

Output:

```text
[65 75 85]
70.0
```

`np` is the short name we choose for NumPy. `np.array` makes the array. `marks + 5` adds five to every number. `mean()` finds the average.

A normal Python list cannot use `list + 5` for this task. We need a loop or another suitable tool.

### pandas {#pandas}

pandas is an extra library for working with labelled data. A label is a name used to identify data, such as a column name.

A **Series** is one set of labelled values. A **DataFrame** is a table with rows and columns. For example, each row can be a student. Columns can hold names and marks.

### pandas program {#pandas-program}

```python
import pandas as pd

students = pd.DataFrame({"name": ["Asha", "Ravi"], "marks": [70, 80]})
print(students["marks"].tolist())
print(students["marks"].mean())
print(students.loc[students["marks"] >= 75, "name"].tolist())
```

Output:

```text
[70, 80]
75.0
['Ravi']
```

`pd` is the short name for pandas. The dictionary gives two column names and their values. The first output shows the marks as a list. The next output is their average.

The condition `marks >= 75` selects students with at least 75 marks. Only Ravi meets it. `tolist()` turns the selected values into a normal list for simple output.

### Compare them {#compare-them}

| Point | NumPy | pandas |
| --- | --- | --- |
| Main data | Array | Series and table |
| Main use | Number calculations | Named rows and columns |
| Example task | Add five to all marks | Find students above a mark |
| Common short name | `np` | `pd` |

Both are useful for data work. NumPy is useful for numeric calculations. pandas is useful for reading, checking, and choosing table data.

These libraries must be installed before running the examples. They are different from Python's standard `array` module in Unit 2.

**For 10 to 15 marks:** Introduce both tools, explain the data types, show both programs and outputs, explain their lines, compare them, and give uses.
