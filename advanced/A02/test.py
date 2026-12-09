def verify(m):
    assert abs(m.pearson_r([1, 2, 3], [2, 4, 6]) - 1.0) < 1e-9
    assert abs(m.pearson_r([1, 2, 3], [6, 4, 2]) - (-1.0)) < 1e-9
    assert m.pearson_r([5, 5, 5], [1, 2, 3]) == 0.0
    assert abs(m.bayes_posterior(0.01, 0.99, 0.05) - (0.0099 / (0.0099 + 0.0495))) < 1e-9
