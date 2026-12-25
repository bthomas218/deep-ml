def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    deltas = ((p1 - p2) ** 2 for p1, p2 in zip(a, b))
    return sum(deltas) ** 0.5
