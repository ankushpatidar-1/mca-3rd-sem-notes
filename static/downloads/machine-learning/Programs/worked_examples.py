"""Small exam examples using only standard Python."""
from math import sqrt, exp


def kmeans(values, centres):
    centres = list(centres)
    for _ in range(100):
        groups = [[] for _ in centres]
        for value in values:
            index = min(range(len(centres)),
                        key=lambda i: (abs(value - centres[i]), i))
            groups[index].append(value)
        new = [sum(group) / len(group) if group else centre
               for group, centre in zip(groups, centres)]
        if all(abs(a - b) < 1e-12 for a, b in zip(centres, new)):
            return groups, new
        centres = new
    raise RuntimeError("No stable centres within the example limit")


def q_update(old, reward, next_value, rate=0.1, discount=0.9):
    return old + rate * (reward + discount * next_value - old)


if __name__ == "__main__":
    values = [2, 4, 10, 12, 3, 20, 30, 11, 25]
    groups, centres = kmeans(values, [2, 4])
    print("K-means groups:", [sorted(group) for group in groups])
    print("K-means centres:", centres)
    print("Q-learning example:", round(q_update(2, 3, 5), 2))
    print("SARSA example:", round(q_update(2, 3, 1), 2))
    print("SVM full margin:", 2 / sqrt(3 ** 2 + 4 ** 2))
    print("BLEU-1 illustration:", round(exp(1 - 5 / 4), 4))
