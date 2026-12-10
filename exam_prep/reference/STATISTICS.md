# Statistics and Data Science — quick reference

## Descriptive measures

- Count rows separately from count of non-missing values.
- Mean = sum / count; sensitive to extreme values. Median = middle after sorting; robust to a few outliers. For skewed business measures, inspect/report both and explain the gap.
- Range = max − min; population variance divides squared deviations by `N`; sample variance estimates population spread and divides by `n−1` (`statistics.variance`).
- IQR = p75 − p25; useful spread measure when outliers/skew make standard deviation misleading. Quantile interpolation conventions can differ by library.

```python
from statistics import mean, median, pstdev
values = [2, 3, 3, 100]
print(mean(values))    # 27.0: pulled by outlier
print(median(values))  # 3.0: typical middle observation
print(pstdev(values))  # population standard deviation
print(max(values) - min(values))  # range; sensitive to the largest value
```

## Missingness and data quality

State the denominator and missing-data policy before comparing averages. Dropping, imputing, treating empty strings as values, or zero-filling answer different questions. Zero is a real value, not the same as unknown. Report how many records were excluded and why. Check duplicate business keys before statistics.

## Relationship and inference

Correlation describes association, not cause. A subgroup difference may be confounded by time, selection, or mix. A sample statistic is uncertain; without an appropriate sampling design do not present it as population truth. Descriptive totals do not predict future behavior. In this exam kit the data are synthetic; results teach calculations only.

## NumPy / pandas note

NumPy `mean` propagates `NaN`; `nanmean` skips it. pandas reductions often skip missing values by default. Verify counts (`size`, `count`, `notna().sum()`) alongside statistics. Use [PANDAS.md](PANDAS.md) for transformation syntax; library availability in the assessment is unknown.
