# แหล่งอ้างอิงและขอบเขตหลักสูตร

## แหล่งอ้างอิงสาธารณะ

| แหล่งข้อมูล | ใช้สำหรับ |
|---|---|
| [Python 3.12 Documentation](https://docs.python.org/3.12/) | Python syntax, standard library, `csv`, and `sqlite3` |
| [MySQL 8.4 Reference Manual](https://dev.mysql.com/doc/refman/8.4/en/) | SQL dialect examples and MySQL scripts |
| [Apache Spark / PySpark Documentation](https://spark.apache.org/docs/latest/api/python/) | DataFrame, window, and Spark ML API references; check runtime compatibility locally |
| [Databricks Medallion Architecture](https://docs.databricks.com/aws/en/lakehouse/medallion) | Bronze / Silver / Gold terminology |
| [NumPy](https://numpy.org/doc/), [pandas](https://pandas.pydata.org/docs/), and [scikit-learn](https://scikit-learn.org/stable/user_guide.html) documentation | Optional offline data processing and machine learning examples |
| [Worked examples and scaffolding](https://doi.org/10.1177/07356331231174454); [spaced and interleaved retrieval](https://doi.org/10.1145/3291279.3339411) | Learning design context; no individual outcome is guaranteed |

## Curriculum QA notes

The learning materials preserve these general technical conclusions:

1. Compute RFM frequency and monetary values from the full eligible history, rather than only the latest row.
2. Count distinct invoices when the measure is purchase frequency and the input has multiple product rows per invoice.
3. Align each clustering cost with the matching `k` value when constructing an elbow curve.
4. State the recency convention explicitly; this kit uses `as_of_date - MAX(day)`, where a smaller value means a more recent purchase.

## Scope and limits

The curriculum covers SQL, Python, data quality, PySpark, data science, and engineering practice. Examples and assessment-style exercises use synthetic data. The repository does not claim an official syllabus, scoring rubric, employer cutoff, or live assessment coverage. See [the current technical QA report](../exam_prep/QA-REPORT.md) for verification evidence and runtime limits.