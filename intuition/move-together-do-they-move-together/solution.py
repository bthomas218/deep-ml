import statistics as stats
def together(xs, ys):
    # xs, ys: two lists of the same length, e.g. hours studied and test scores
    # return one number: how much they move together
    x_mean = stats.mean(xs)
    y_mean = stats.mean(ys)
    x_std = stats.pstdev(xs)
    y_std = stats.pstdev(ys)
    n = len(xs)
    cov = (1 / n) * sum(((x - x_mean) * (y - y_mean) for x, y in zip(xs, ys)))
    return cov / (x_std * y_std)
