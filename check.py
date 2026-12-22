"""Compare aggregate matching with a unit-by-unit queue."""
from itertools import product, combinations_with_replacement

def match(ahead, sizes, remaining):
    drained = 0
    fills = []
    for a, q in zip(ahead, sizes, strict=True):
        external = min(remaining, max(0, a - drained))
        drained += external
        remaining -= external
        fills.append(min(remaining, q))
        remaining -= fills[-1]
    return fills

def reference(ahead, sizes, volume):
    queue = []
    prev = 0
    for i, (a, q) in enumerate(zip(ahead, sizes, strict=True)):
        queue.extend([None] * (a - prev) + [i] * q)
        prev = a
    return [queue[:volume].count(i) for i in range(len(sizes))]

if __name__ == "__main__":
    cases = 0
    for depths in combinations_with_replacement(range(6), 3):
        for qty in product(range(1, 5), repeat=3):
            for v in range(19):
                observed = match(depths, qty, v)
                assert observed == reference(depths, qty, v)
                assert sum(observed) <= v
                cases += 1
    print(cases, "queue comparisons passed")
