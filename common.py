from pathlib import Path
import csv, sqlite3
ROOT = Path(__file__).resolve().parent

def read_rows(name="sales.csv"):
    with (ROOT / "data" / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def sql_db():
    db=sqlite3.connect(":memory:")
    db.executescript("CREATE TABLE sales(line_id INTEGER PRIMARY KEY, invoice TEXT, customer TEXT, day TEXT, quantity INTEGER, price INTEGER); CREATE TABLE customers(customer TEXT PRIMARY KEY, region TEXT);")
    db.executemany("INSERT INTO sales VALUES (?,?,?,?,?,?)", [(int(r['line_id']),r['invoice'],r['customer'],r['day'],int(r['quantity']),int(r['price'])) for r in read_rows()])
    db.executemany("INSERT INTO customers VALUES (?,?)", [(r['customer'],r['region']) for r in read_rows('customers.csv')])
    return db

def spark_session():
    from pyspark.sql import SparkSession
    return SparkSession.builder.master('local[2]').appName('PersonalLearningLab').config('spark.sql.shuffle.partitions','2').getOrCreate()

def spark_sales(spark):
    return spark.read.option('header',True).schema('line_id int, invoice string, customer string, day date, quantity int, price int').csv(str(ROOT/'data'/'sales.csv'))
