"""Reproduce the old-paper basket answers with standard Python."""
from fractions import Fraction
from itertools import combinations
from math import ceil
from pathlib import Path
import json


def apriori(baskets, min_support):
    transactions = [frozenset(basket) for basket in baskets]
    if not transactions:
        return {}, 0
    threshold = ceil(Fraction(str(min_support)) * len(transactions))
    items = sorted(set().union(*transactions))
    candidates = {frozenset([item]) for item in items}
    all_frequent = {}
    size = 1
    while candidates:
        counts = {candidate: sum(candidate <= t for t in transactions)
                  for candidate in candidates}
        level = {candidate: count for candidate, count in counts.items()
                 if count >= threshold}
        if not level:
            break
        all_frequent.update(level)
        size += 1
        candidates = set()
        sets = list(level)
        for i, left in enumerate(sets):
            for right in sets[i + 1:]:
                candidate = left | right
                if len(candidate) != size:
                    continue
                subsets = combinations(sorted(candidate), size - 1)
                if all(frozenset(part) in level for part in subsets):
                    candidates.add(candidate)
    return all_frequent, threshold


def accepted_rules(frequent, min_confidence):
    threshold = Fraction(str(min_confidence))
    rules = []
    for itemset, count in frequent.items():
        for size in range(1, len(itemset)):
            for part in combinations(sorted(itemset), size):
                left = frozenset(part)
                right = itemset - left
                confidence = Fraction(count, frequent[left])
                if confidence >= threshold:
                    rules.append((tuple(sorted(left)), tuple(sorted(right)),
                                  float(confidence)))
    return sorted(rules)


def main():
    path = Path(__file__).resolve().parents[1] / "Worked Apriori Data.json"
    cases = json.loads(path.read_text())
    for name, case in cases.items():
        frequent, threshold = apriori(case["baskets"], case["support"])
        print(name, "minimum count:", threshold)
        for itemset in sorted(frequent, key=lambda x: (len(x), sorted(x))):
            print(" ", "".join(sorted(itemset)), frequent[itemset])
        if case["confidence"] is not None:
            rules = accepted_rules(frequent, case["confidence"])
            print(" accepted rules:", len(rules))
            for left, right, confidence in rules:
                print(" ", "".join(left), "->", "".join(right),
                      f"{100 * confidence:g}%")


if __name__ == "__main__":
    main()
