"""Reference Solution for A02"""


def pearson_r(xs, ys):
    if not xs or len(xs) != len(ys):
        return 0.0
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sx = sum((x - mx) ** 2 for x in xs)
    sy = sum((y - my) ** 2 for y in ys)
    den = (sx * sy) ** 0.5
    return 0.0 if den == 0 else num / den


def bayes_posterior(prior, likelihood, false_positive):
    tp = likelihood * prior
    fp = false_positive * (1.0 - prior)
    return 0.0 if (tp + fp) == 0 else tp / (tp + fp)
