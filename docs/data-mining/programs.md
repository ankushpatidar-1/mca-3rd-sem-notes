---
title: "Data mining practice program"
sidebar_label: "Practice programs"
---

Download the [complete notes and programs ZIP](./downloads.md) and extract it before running these examples. Some programs also need the files beside the notes.

Open a terminal in this folder and run:

```bash
python3 apriori_practice.py
```

The program uses only standard Python. It reads `Worked Apriori Data.json` from the parent folder.

It shows support counts for all four different old-paper basket problems. It shows accepted rules only for the two problems that give confidence.

Expected totals:

| Problem | Frequent nonempty sets | Accepted rules |
| --- | --- | --- |
| N23 and M24 | 13 | No confidence threshold supplied |
| D24 | 7 | 7 |
| J25 | 11 | 9 |
| D25 | 7 | No confidence threshold supplied |

Read Unit 4 before running the program. Try working the counts by hand first. The source data is kept separate so you can compare the answer with the question.

Keep the parent JSON file with this program when copying the notes into Obsidian.
