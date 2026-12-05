---
title: "Python practice programs"
sidebar_label: "Practice programs"
---

Download the [complete notes and programs ZIP](./downloads.md) and extract it before running these examples. Some programs also need the files beside the notes.

These programs come from the unit notes. Open a terminal in this folder and run, for example:

```bash
python3 linear_search.py
python3 binary_search.py
python3 selection_sort.py
python3 student.py
python3 word_count.py
```

Each example uses simple sample values. Change those values and guess the new result before running it.

## Programs with command line arguments {#programs-with-command-line-arguments}

```bash
python3 add_arguments.py 10 20
python3 copy_file.py source.txt copied.txt
```

The copy program creates or replaces `copied.txt`. The sample `source.txt` is included. Use different source and destination filenames.

## Modules and packages {#modules-and-packages}

Run `python3 use_calculator.py` for the module example. Run `python3 main.py` for the package example. Keep `calculator.py` and the `mypackage` folder in place.

`word_count.py` reads the included `words.txt`. Run it from this folder so that the filename is found.

The optional factorial example belongs to the extra syllabus answer. NumPy and pandas examples remain in the Unit 5 notes because the libraries they need are not installed here.
