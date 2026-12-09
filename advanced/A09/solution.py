"""Reference Solution for A09"""


def leak_free_scale(train_vals, test_vals):
    if not train_vals:
        return [], []
    mu = sum(train_vals) / len(train_vals)
    std = (sum((x - mu) ** 2 for x in train_vals) / len(train_vals)) ** 0.5
    transform = lambda vals: [0.0 if std == 0 else (x - mu) / std for x in vals]
    return transform(train_vals), transform(test_vals)
