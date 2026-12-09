# Hints — A02
1. `pearson_r`: คำนวณ `mx = sum(xs)/n`, `my = sum(ys)/n`, `num = sum((x-mx)*(y-my) ...)`, `den = (sx * sy) ** 0.5`
2. `bayes_posterior`: `tp = likelihood * prior`, `fp = false_positive * (1 - prior)`, คืน `tp / (tp + fp)`
