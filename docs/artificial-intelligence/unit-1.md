---
title: "Unit 1 AI Basics and LISP"
sidebar_label: "Unit 1: AI Basics and LISP"
---

This unit explains AI and LISP. Read the meaning first. Then learn the points and examples. The last answer has the four LISP program tasks from the old papers.

Counts and paper numbers are in [01 Important Topics and Repeated Questions](./important-topics.md). Hard exam words are explained in [04 Easy Word Meanings](./word-meanings.md).

## Answer 1 AI meaning techniques and uses {#answer-1-ai-meaning-techniques-and-uses}

**Study first:** This group was asked in 3 of 5 papers.

**Question:** What is AI? What is an AI technique? Explain its uses and features.

### Meaning {#meaning}

**Artificial Intelligence**, or **AI**, is a part of computer science. It builds systems for tasks such as learning, reasoning, understanding language, and choosing actions.

**Artificial** means made by people. Here, **intelligence** means the ability to use information to solve a task. A system may use stored rules, search, or patterns learned from examples.

AI does not have to think exactly like a person. A route finder can compare roads and choose a route using costs.

The method must fit the task. Results need checking because wrong data or rules can lead to wrong answers.

Source: [eStudyHindi: Artificial intelligence](https://estudyhindi.com/2026/04/29/artificial-intelligence-kya-hai-types-hindi/).

### Example {#example}

Suppose a robot must reach a room. It knows which doors connect the rooms. It checks possible routes and chooses one. The room links are its knowledge. The route-finding method is its search technique.

### Features of a useful AI technique {#features-of-a-useful-ai-technique}

1. It stores knowledge in a form the program can use.
2. It can use general rules, rather than only one saved answer.
3. People should be able to understand and change its knowledge where possible.
4. It can use knowledge to reduce unnecessary search.
5. It can work with missing or uncertain facts when the chosen method supports this.
6. It can explain its steps when the system is designed to do so.

Not every AI system has all these abilities. For example, some trained models are hard to explain.

### Main tasks {#main-tasks}

| Task | Easy example |
| --- | --- |
| Search | Find a route through a maze |
| Reasoning | Use facts and rules to reach a new fact |
| Learning | Improve from examples |
| Language work | Read a question and find its meaning |
| Planning | Choose steps to reach a goal |
| Seeing patterns | Find objects in a picture |

### Uses {#uses}

AI is used in route finding, speech tools, translation, games, fault finding, and suggesting useful items. An expert system can use rules to help find a machine fault. A game program can search future moves.

### Good points and limits {#good-points-and-limits}

AI can check many choices and handle repeated work. It can help people make decisions. Some systems improve when given more useful examples.

But an answer may be wrong. Poor data or missing rules can cause poor results. A system built for one task may fail on a different task. Some methods need much time and memory.

### Simple working order {#simple-working-order}

```text
Input → use knowledge → check choices → choose an answer → output
```

**For 10 to 15 marks:** Give both meanings, explain knowledge and search, write the features, give uses and one full example, and mention limits.

## Answer 2 Four ways of describing AI {#answer-2-four-ways-of-describing-ai}

**Study next:** Directly asked in May 2024 and December 2024.

**Question:** Explain the four categories of AI with examples.

### Meaning {#meaning-1}

The question does not name the classification it wants. In a basic AI course, a common answer is the following four ways of describing AI. Write the name of this grouping at the start.

The two main questions are: does the system think or act, and is it compared with people or with a correct goal-based method?

### Four approaches {#four-approaches}

| Approach | Easy meaning | Example |
| --- | --- | --- |
| Thinking like people | Try to model how people think | A model of human memory |
| Acting like people | Try to produce human-like behaviour | A program that holds a conversation |
| Thinking rationally | Use rules of logic to reach correct conclusions | Prove a result from facts |
| Acting rationally | Choose an action that best reaches a goal with the information available | A route planner chooses a suitable route |

**Rational** means choosing or thinking in a way that fits the goal and known facts. It does not mean the system is always correct.

### Thinking like people {#thinking-like-people}

This approach studies human thought. It may use ideas from psychology. The aim is to model the process people use, not only to get an answer.

### Acting like people {#acting-like-people}

This approach studies behaviour. A system may answer questions or use language in a human-like way. The Turing test is a well-known idea related to this approach. Human-like conversation alone does not prove that a machine thinks like a person.

### Thinking by logic {#thinking-by-logic}

The system uses facts and correct reasoning rules. For example, all students in a class have an ID. Asha is in the class. Therefore Asha has an ID.

This is clear when the facts are correct. Real situations may have missing or uncertain information.

### Acting to reach a goal {#acting-to-reach-a-goal}

The system chooses actions based on the result it wants. For example, a robot chooses a safe route. If it cannot know everything, it chooses using the information it has.

### Another possible grouping {#another-possible-grouping}

Some books use four ability-based types: reactive machines, limited memory, theory of mind, and self-aware AI. Reactive systems use the current situation. Limited-memory systems use some past information. The last two describe human social understanding and self-awareness as proposed abilities; they should not be presented as established human-like abilities of present machines.

If your class uses that grouping, use its names. The old-paper question itself does not settle this choice.

**For 10 to 15 marks:** State the grouping, draw or write the four-part table, explain each part with an example, compare the aims, and mention the alternative only when needed.

## Answer 3 Problem features and choice of AI method {#answer-3-problem-features-and-choice-of-ai-method}

**Study next:** Directly asked in June 2025 Q7b.

**Question:** How do the features of a problem help us choose an AI technique?

### Meaning {#meaning-2}

Different problems need different methods. Before choosing a method, we should understand the task, its goal, and its limits.

A **problem feature** is something about the task that affects how we solve it. For example, we may be able to undo a game move, but we may not be able to undo a robot action in the real world.

### Main features {#main-features}

| Feature | Question to ask | Example and effect |
| --- | --- | --- |
| Can be split | Can smaller parts be solved separately | Some maths tasks can be divided into smaller sums |
| Can be undone | Can we reverse a choice | A puzzle move can often be reversed |
| Predictable | Do we know what each action will do | A simple board puzzle has clear move results |
| Path matters | Do we need the steps or only the final state | A route task needs the full path |
| Best answer needed | Must the answer be the cheapest or only good enough | Route cost may need the cheapest path |
| Knowledge needed | Do rules help reduce choices | Expert rules help find a fault |
| Interaction | Must we respond while the world changes | A robot may need to act quickly |

### How features guide the choice {#how-features-guide-the-choice}

For a small finite space, simple search may be enough. If every move has the same cost and we need the fewest moves, breadth first search is useful.

When costs differ, cost-based search is more suitable. If a useful estimate of remaining cost is available, A* may reduce the search.

When a problem can be split into parts that must all be solved, an AND OR graph is useful. When values must meet many rules, use a constraint satisfaction method.

For an uncertain result, probability can help. If the main knowledge is expert IF THEN rules, a rule-based system may fit.

### Worked choice {#worked-choice}

Consider a timetable. We must assign a time and room to each class. Two classes cannot use the same room at the same time. A teacher cannot teach two classes together.

This is not mainly a route problem. It is a task of assigning values while meeting rules. So a constraint satisfaction method is a useful choice.

### Why this matters {#why-this-matters}

A poor method may check too many choices or use too much memory. Choosing a suitable method can save work and make the result easier to explain.

No one method is best for every problem. A real system may combine search, rules, learning, and probability.

**For 10 to 15 marks:** Define problem features, explain at least six, show how they guide method choice, and work through one example.

## Answer 4 LISP features structure and list functions {#answer-4-lisp-features-structure-and-list-functions}

**Study first:** LISP features or use in AI appeared in 4 papers. List functions were directly asked in May 2024.

**Question:** Why is LISP useful for AI? Explain its basic form and list functions.

### Meaning {#meaning-3}

LISP is a family of programming languages. Its name comes from **list processing**. A list keeps items in an order.

Early AI programs often used symbols, rules, and lists. LISP made this kind of work convenient. The examples here use **Common Lisp**.

### Main features {#main-features-1}

1. Lists are easy to make and process.
2. Symbols can stand for names, facts, and ideas.
3. Functions can call themselves. This is recursion.
4. Programs and list data use a similar written form.
5. We can try small expressions interactively.
6. The system handles much of the memory cleanup.
7. Functions can be passed around and used as values.

These features help with rule systems, tree search, and symbolic reasoning. They do not mean LISP is the only language suitable for AI.

### Basic writing form {#basic-writing-form}

The operation comes first inside parentheses:

```lisp
(+ 2 3)
(* 4 5)
(+ 2 (* 3 4))
```

The results are 5, 20, and 14. The inner multiplication runs before the outer addition.

A quote says to treat a list as data, rather than call its first item:

```lisp
'(A B C)
```

`T` means true. `NIL` means false and also the empty list. Symbol letters are normally read without a case difference unless special quoting is used.

### List functions {#list-functions}

| Expression | Result | Work |
| --- | --- | --- |
| `(car '(A B C))` | `A` | First item |
| `(cdr '(A B C))` | `(B C)` | List after the first item |
| `(cons 'A '(B C))` | `(A B C)` | Add an item at the front |
| `(list 1 2 3)` | `(1 2 3)` | Make a list |
| `(append '(1 2) '(3 4))` | `(1 2 3 4)` | Join lists |
| `(length '(A B C))` | `3` | Count items |
| `(reverse '(A B C))` | `(C B A)` | Reverse order |
| `(nth 1 '(A B C))` | `B` | Read index one |
| `(null NIL)` | `T` | Check for an empty list |
| `(equal '(1 2) '(1 2))` | `T` | Compare list contents |

`member` searches for an item. If it finds one, it returns the list part starting there, not necessarily `T`. Any result other than `NIL` is treated as true in a condition.

### Functions local values and output {#functions-local-values-and-output}

```lisp
(defun square (number)
  (* number number))

(let ((answer (square 5)))
  (format t "Square = ~A~%" answer))
```

Output: `Square = 25`.

`defun` makes a function. `let` creates a local name. `format` shows output. `~A` shows a value and `~%` makes a new line. `read` reads one input object.

`if` chooses between two results. `cond` checks several choices in order. `atom` checks whether a value is not a cons cell; `NIL` is also an atom. Use `null` when you specifically want an empty-list test.

**For 10 to 15 marks:** Explain LISP's role, features, writing form, quote, true and false, list tools, and one function with output.

## Answer 5 Important LISP programs {#answer-5-important-lisp-programs}

**Study first as a group:** A LISP program task was asked in 4 different papers. Each of the four specific tasks below appeared once.

**Question:** Explain and write the requested LISP program. Study the meaning, steps, code, output, and dry run for that program.

### Recursion and factorial {#recursion-and-factorial}

**Asked:** November 2022 Q6a.

Recursion means a function calls itself. It needs a stopping rule and a step that makes the problem smaller.

Factorial multiplies all whole numbers from one to N. `4! = 4 * 3 * 2 * 1 = 24`. The factorial of zero is one.

Steps: reject a negative input, return one for zero, otherwise multiply N by factorial of N minus one.

```lisp
(defun factorial (n)
  (cond ((< n 0) (error "Use zero or a positive integer"))
        ((= n 0) 1)
        (t (* n (factorial (- n 1))))))

(format t "~A~%" (factorial 4))
```

Output: `24`.

The calls go from 4 to 3 to 2 to 1 to 0. At zero, return one. Then the waiting calls return 1, 2, 6, and 24. This version expects an integer. A stopping rule is called the **base case**.

Time and saved calls grow with N. Too many calls can use too much stack memory. A loop can avoid the saved calls.

### Palindrome list {#palindrome-list}

**Asked:** November 2023 Q2a.

A palindrome reads the same from left to right and right to left. `(A B A)` is a palindrome. `(A B C)` is not.

Steps: reverse the list, compare the two lists, and return the comparison result.

```lisp
(defun palindrome (items)
  (equal items (reverse items)))

(format t "~A~%" (palindrome '(A B A)))
(format t "~A~%" (palindrome '(A B C)))
```

Output:

```text
T
NIL
```

`reverse` makes the reverse sequence. `equal` compares contents. Use `equal`, rather than `eq`, for this list-content test.

For `(A B A)`, the reverse is also `(A B A)`, so the result is true. Empty and one-item lists also read the same both ways.

The reverse and comparison take time that grows with the number of items. The reversed list needs extra memory.

### Repeated entries {#repeated-entries}

**Asked:** December 2024 Q2a. The paper names the function `duplicate_entries`.

We must return true if any item occurs more than once. Otherwise return `NIL`.

Steps: stop with false for an empty list. Search for the first item in the rest. If found, return true. Otherwise repeat with the rest.

```lisp
(defun duplicate_entries (items)
  (cond ((null items) nil)
        ((member (car items) (cdr items) :test #'equal) t)
        (t (duplicate_entries (cdr items)))))

(format t "~A~%" (duplicate_entries '(A B A)))
(format t "~A~%" (duplicate_entries '(A B C)))
```

Output:

```text
T
NIL
```

For `(A B A)`, the first A is found in `(B A)`. The function returns `T`. For `(A B C)`, no first item is ever found later, so it reaches the empty list and returns `NIL`.

`:test #'equal` tells `member` how to compare items. The search may repeat through many list parts, so worst-case time grows like N squared. The recursive calls also need memory.

### Triangle type {#triangle-type}

**Asked:** June 2025 Q1b.

An equilateral triangle has three equal sides. An isosceles triangle has at least two equal sides. Here we report the three-equal case separately. A scalene triangle has three different sides.

First check validity. All sides must be positive, and the sum of any two must be greater than the third.

```lisp
(defun triangle-type (a b c)
  (cond ((or (<= a 0) (<= b 0) (<= c 0)
             (<= (+ a b) c)
             (<= (+ a c) b)
             (<= (+ b c) a)) "Not a triangle")
        ((and (= a b) (= b c)) "Equilateral")
        ((or (= a b) (= b c) (= a c)) "Isosceles")
        (t "Scalene")))

(format t "Enter three numeric sides: ")
(let ((a (read)) (b (read)) (c (read)))
  (format t "~A~%" (triangle-type a b c)))
```

For input `3 3 3`, the result is `Equilateral`. For `3 3 4`, it is `Isosceles`. For `3 4 5`, it is `Scalene`. For `1 2 3`, it is `Not a triangle`.

The three-equal test must come before the two-equal test. The program expects numeric inputs. `read` reads each number. `cond` uses the first true test.

**For 10 to 15 marks:** For the program asked, write its purpose, terms, steps, full code, sample results, and dry run. Explain its important functions and special inputs. Do not write all four programs if the question asks for only one.

For the exact Common Lisp rules, see [DEFUN](https://www.lispworks.com/documentation/HyperSpec/Body/m_defun.htm) and [MEMBER](https://www.lispworks.com/documentation/HyperSpec/Body/f_mem_m.htm).
