---
title: "LISP practice programs"
sidebar_label: "Practice programs"
---

Download the [complete notes and programs ZIP](./downloads.md) and extract it before running these examples. Some programs also need the files beside the notes.

These programs use Common Lisp. The full explanations are in Unit 1.

If SBCL is installed, open a terminal in this folder and run:

```bash
sbcl --script factorial.lisp
sbcl --script palindrome.lisp
sbcl --script duplicate_entries.lisp
sbcl --script triangle_type.lisp
sbcl --script list_examples.lisp
```

The triangle program asks for three numeric sides. Type, for example, `3 4 5` and press Enter. The result is `Scalene`.

Factorial expects a whole number zero or greater. Change the sample call to try another value. The list programs expect proper finite lists.

No Common Lisp runtime was available while making these notes. The forms were checked and reviewed, but they were not executed here.
