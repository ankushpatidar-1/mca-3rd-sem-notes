---
title: "Unit 4 Classes and Inheritance"
sidebar_label: "Unit 4: Classes and Inheritance"
---

This unit has many technical names. Each name is explained in easy words below. Learn the meaning first, then the example. You need the technical names for the exam, but you can explain them in short sentences.

The counts are in [01 Important Topics and Repeated Questions](./important-topics.md).

## Answer 1 Object oriented programming classes and objects {#answer-1-object-oriented-programming-classes-and-objects}

**Study first:** OOP, classes, objects, or instances were asked in 5 of 6 papers. The other paper asks methods and inheritance.

**Question:** Explain OOP, classes, and objects. Write a Student or Circle class.

### Meaning {#meaning}

**Object oriented programming**, or **OOP**, is a way to write programs using objects. An object keeps related data and actions together.

For example, a student has a roll number and name. A student object can keep these values. It can also have an action that shows them on the screen.

A **class** is a plan for making objects. An **object** is one thing made from that class. An object is also called an **instance**.

One Student class can make many student objects. Each can have a different name and roll number.

### Main words {#main-words}

| Word | Easy meaning |
| --- | --- |
| Class | A plan for making a kind of object |
| Object or instance | One object made from the class |
| Attribute | A named value in an object or class |
| Method | A function used through an object or class |
| Encapsulation | Keep related data and methods together |
| Inheritance | Make a new class that uses work from an older class |
| Polymorphism | Use the same action name for different kinds of objects |
| Abstraction | Show the needed actions and keep inner details out of the way |

For polymorphism, different shape classes can each have an `area()` method. The call has the same name, but each shape uses its own formula.

For abstraction, we call `area()` without writing the whole formula every time.

### Student program {#student-program}

```python
class Student:
    def __init__(self, roll, name):
        self.roll = roll
        self.name = name

    def display(self):
        print("Roll:", self.roll)
        print("Name:", self.name)

first = Student(101, "Asha")
second = Student(102, "Ravi")
first.display()
second.display()
```

Output:

```text
Roll: 101
Name: Asha
Roll: 102
Name: Ravi
```

### How it works {#how-it-works}

1. `class Student` defines the plan.
2. `__init__` sets the starting values of a new object.
3. `self` means the current object.
4. `self.roll` and `self.name` keep that object's data.
5. `Student(101, "Asha")` makes the first object.
6. `first.display()` runs its display method.

`first` and `second` are different objects. Changing the first student's name does not change the second student's name.

### Circle area program {#circle-area-program}

```python
import math

class Circle:
    def __init__(self, radius):
        if radius < 0:
            raise ValueError("Radius must be nonnegative")
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

circle = Circle(2)
print(f"Area = {circle.area():.2f}")
```

Output: `Area = 12.57`.

The formula is π × radius × radius. `math.pi` supplies π. `** 2` means square. The radius is kept in the object. The `area()` method uses it to find the answer.

`:.2f` shows two digits after the decimal point. A negative radius causes an error because it is not accepted here.

### Why OOP is useful {#why-oop-is-useful}

It keeps related code together. We can use the same class to make many objects. We can reuse code through inheritance. A large program becomes easier to divide into parts and change.

Python uses names such as `_name` to mark internal data. A name starting with `__` has a special naming rule. These are not a complete lock against access by other code.

For a very small task, a simple function may be enough. A class is useful when the task has related data and actions to keep together.

**For 10 to 15 marks:** Write the meaning, main words, Student or Circle program, output, working steps, and benefits. Use the program asked in the question.

## Answer 2 Inheritance class hierarchies and inherited methods {#answer-2-inheritance-class-hierarchies-and-inherited-methods}

**Study first:** Asked in 3 of 6 papers. June 2025 asks it as a full 14 mark question.

**Question:** Explain inheritance and class hierarchies. Show how to build classes and use inherited methods.

### Meaning {#meaning-1}

Inheritance lets a new class use methods from an existing class.

The existing class is the **parent class**, also called the base class. The new class is the **child class**, also called the derived class.

A child can use a parent's methods, add its own methods, or give a new version of a method.

A **class hierarchy** is a diagram of these parent and child links.

### Types {#types}

| Type | Easy meaning |
| --- | --- |
| Single | A child has one direct parent |
| Multilevel | A child has another child below it |
| Hierarchical | One parent has several children |
| Multiple | A child has more than one direct parent |
| Hybrid | A mix of these types |

For example, a Student is a Person. A ResearchStudent is a Student. This is a useful parent-child relation.

### Class diagram {#class-diagram}

```text
Person
├── Student
│   └── ResearchStudent
└── Teacher
```

Person is the top parent here. Student and Teacher are its children. ResearchStudent is a child of Student.

### Program {#program}

```python
class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        return "Name: " + self.name

class Student(Person):
    def __init__(self, name, roll):
        super().__init__(name)
        self.roll = roll

    def details(self):
        return f"{self.introduce()}, Roll: {self.roll}"

class Teacher(Person):
    def subject(self):
        return "Python"

class ResearchStudent(Student):
    def research_topic(self):
        return "Machine learning"

student = ResearchStudent("Asha", 101)
print(student.details())
print(student.research_topic())
print(isinstance(student, Person))
print(issubclass(ResearchStudent, Student))
print([cls.__name__ for cls in ResearchStudent.__mro__])
```

Output:

```text
Name: Asha, Roll: 101
Machine learning
True
True
['ResearchStudent', 'Student', 'Person', 'object']
```

### How this works {#how-this-works}

`Student(Person)` means Student inherits from Person. `ResearchStudent(Student)` means ResearchStudent inherits from Student.

The ResearchStudent object can use `details()` from Student. That method uses `introduce()` from Person. We do not need to copy either method into ResearchStudent.

`super().__init__(name)` lets the next class in the method search order set its starting data. In this simple example, the next class is Person. Person saves the name. Student then saves the roll number.

Adding Teacher shows that one parent can have several children. Adding ResearchStudent shows a chain with more than two levels.

### Checking the links {#checking-the-links}

- `isinstance(student, Person)` checks whether the object is a Person or belongs to a child class. It gives `True` here.
- `issubclass(ResearchStudent, Student)` checks the link between two classes.
- `Class.__bases__` shows the direct parents.
- `Class.__mro__` shows the order Python follows when looking for a method.

**MRO** means **method resolution order**. In simple words, it is the method search order. For this example it is ResearchStudent, Student, Person, then object.

### Overriding {#overriding}

Overriding means a child gives its own version of a parent method. For example, Student can define its own `introduce()` method. It can also use `super()` to keep part of the older work.

### Benefits {#benefits}

Inheritance saves repeated code. Common methods stay in one parent. New child classes can add new work. A useful hierarchy makes the class links easier to understand.

Choose links that make sense. A Student is a Person. But a Car has an Engine. In the second example, keeping an engine object inside a car is often clearer than making Car inherit from Engine.

**For 10 to 15 marks:** Write the meaning, types, diagram, full program, output, inherited-method explanation, MRO meaning, and benefits.

## Answer 3 Multiple inheritance and method resolution {#answer-3-multiple-inheritance-and-method-resolution}

**Study next:** Multiple inheritance is directly asked in November 2023. It is part of the repeated inheritance topic.

**Question:** How can one class inherit from two parents in Python?

### Meaning {#meaning-2}

Multiple inheritance means one child class has more than one direct parent. The child can use methods from both parents.

The form is `class Child(ParentOne, ParentTwo):`.

Think of a result that needs marks from studies and sports. One parent can supply study marks. Another can supply sports marks. The child can add both.

### Program {#program-1}

```python
class Academic:
    def academic_marks(self):
        return 80

    def source(self):
        return "Academic"

class Sports:
    def sports_marks(self):
        return 10

    def source(self):
        return "Sports"

class Result(Academic, Sports):
    def total(self):
        return self.academic_marks() + self.sports_marks()

result = Result()
print("Total:", result.total())
print("Source:", result.source())
print([cls.__name__ for cls in Result.__mro__])
```

Output:

```text
Total: 90
Source: Academic
['Result', 'Academic', 'Sports', 'object']
```

### Working steps {#working-steps}

1. Academic gives 80 through `academic_marks()`.
2. Sports gives 10 through `sports_marks()`.
3. Result inherits from both.
4. Its `total()` method calls both methods.
5. It adds 80 and 10 to give 90.

### When both parents have the same method name {#when-both-parents-have-the-same-method-name}

Both parents define `source()`. Which version should run?

Python uses the **method search order**, also called MRO. In this example, the order is Result, Academic, Sports, object. Result has no `source()`, so Python finds Academic's version first.

We can see this order using `Result.__mro__`. Do not guess the order for a complicated diagram.

### Diamond example {#diamond-example}

Suppose B and C both inherit from A. Then D inherits from B and C. This shape is called a **diamond** because both paths lead back to A.

For this simple diagram, the search order is D, B, C, A, object. Python makes an order that respects the class links. Some conflicting sets of parent links are not allowed.

### Meaning of super {#meaning-of-super}

`super()` moves to the next method in the search order. It does not always mean one fixed parent. This matters when there are several parents.

When classes are designed to work together, their related methods can each call `super()`. Their inputs must fit together so the calls can continue correctly.

### Good points and limits {#good-points-and-limits}

Multiple inheritance can combine useful features from separate classes. It saves us from copying those methods.

It can also make a program harder to follow. Parents may use the same names or expect different inputs. Keep the parent roles clear and check the search order.

**For 10 to 15 marks:** Give the meaning and class form, draw a two-parent link, write the program and output, explain the same-name case and MRO, and discuss `super`, good points, and limits.

## Answer 4 Instance class and static methods {#answer-4-instance-class-and-static-methods}

**Study next:** Asked in November 2023.

**Question:** Explain the three main types of methods in a Python class.

### Meaning {#meaning-3}

A method is a function linked to a class. The three types differ in what Python gives them automatically when they are called.

An **instance method** gets the current object. A **class method** gets the class. A **static method** gets neither automatically.

| Type | First automatic input | Written above the method | Main use |
| --- | --- | --- | --- |
| Instance | `self`, the object | Nothing extra | Work with one object's data |
| Class | `cls`, the class | `@classmethod` | Work with class data or make objects |
| Static | None | `@staticmethod` | Do a related helper task |

The `@` line is called a **decorator**. Here it tells Python which kind of method we want.

### Program {#program-2}

```python
class Student:
    college = "MCA College"

    def __init__(self, name):
        self.name = name

    def display(self):
        return self.name + " at " + self.college

    @classmethod
    def change_college(cls, new_name):
        cls.college = new_name

    @classmethod
    def from_text(cls, text):
        return cls(text.strip())

    @staticmethod
    def is_valid_mark(mark):
        return 0 <= mark <= 100

student = Student.from_text(" Asha ")
print(student.display())
Student.change_college("New College")
print(student.display())
print(Student.is_valid_mark(75))
```

Output:

```text
Asha at MCA College
Asha at New College
True
```

### Instance method {#instance-method}

`display()` uses one student's name. It gets the student as `self`. It can read or change that object's values.

We call it with `student.display()`. Python gives `student` as the first input automatically.

### Class method {#class-method}

`change_college()` gets the class as `cls`. It changes `cls.college`. The college value belongs to the class, so objects that look up this class value see the new college name.

An object can also have its own attribute with the same name. That separate object value can hide the class value for that object.

`from_text()` is another class method. It removes outer spaces and makes a student object. `cls(...)` makes an object from the class that received the call. This is another way to create an object.

### Static method {#static-method}

`is_valid_mark()` needs only a mark. It does not use one student's name or the class's college value.

It returns true for a mark from zero to 100. It belongs with Student because checking marks is related to students.

### How to choose {#how-to-choose}

Use an instance method for one object's data. Use a class method for class-level work. Use a static method for a related task that needs neither the object nor the class as an automatic input.

**For 10 to 15 marks:** Write the meaning, compare all three types, explain the `@` lines, give the program and output, and explain what each method does.

## Answer 5 Initialisation constructor and destructor {#answer-5-initialisation-constructor-and-destructor}

**Study next:** Asked in December 2024.

**Question:** Explain constructor and destructor with a Python program.

### Setting up a new object {#setting-up-a-new-object}

A new object often needs starting data. For a Book, this can be its title. `__init__` sets these starting values. This work is called **initialisation**.

Many exam books call `__init__` a **constructor**. More exactly, `__new__` creates the object, and `__init__` sets it up. For normal beginner programs, we write `__init__` and let Python handle the creation step.

### Program {#program-3}

```python
class Book:
    def __init__(self, title="Python"):
        self.title = title
        print("Initialised:", self.title)

    def display(self):
        print("Book:", self.title)

    def __del__(self):
        print("Finalising:", self.title)

book = Book("Python Basics")
book.display()
del book
```

A usual output in CPython for this simple program is:

```text
Initialised: Python Basics
Book: Python Basics
Finalising: Python Basics
```

The last line may happen at a different time in another Python system. Do not depend on that line for important program work.

### Working steps {#working-steps-1}

1. `Book("Python Basics")` creates a book object.
2. `__init__` receives the title and saves it in `self.title`.
3. `display()` shows the title.
4. `del book` removes the name `book`.
5. In this simple CPython example, the object then has no remaining reference, and its final message is normally printed.

### Default and given starting values {#default-and-given-starting-values}

`Book()` uses the default title `"Python"`. `Book("Python Basics")` uses the title we give.

Do not return another value from `__init__`; it must return `None`. If we define `__init__` twice in the same class, the second definition replaces the first. It does not keep both versions.

### Destructor {#destructor}

`__del__` is often called a **destructor**. It is also called a **finaliser**. Python may call it when an object is about to be removed.

Deleting a name does not always remove the object. Another name may still point to it.

```python
class Example:
    def __init__(self, value):
        self.value = value

first = Example(10)
second = first
del first
print(second.value)
```

Output: `10`.

`second` still points to the object, even after `first` is deleted. So we can still read its value.

### Compare the methods {#compare-the-methods}

| Point | `__init__` | `__del__` |
| --- | --- | --- |
| Main work | Set starting data | Optional work near object removal |
| When | When setting up a new object | When Python finalises the object |
| Example | Save a book title | Print a final message |
| Timing | Runs as part of the normal class call | Do not depend on the exact time |

For closing files, use `with open(...) as file:`. It closes the file when the block ends. Do not depend on a destructor to do this at the right time.

**For 10 to 15 marks:** Explain the names, give the program and working, show default and given values, compare the methods, and explain why deleting a name may leave an object alive.

Reference for the exact Python rules: [Python data model](https://docs.python.org/3/reference/datamodel.html#object.__del__).
