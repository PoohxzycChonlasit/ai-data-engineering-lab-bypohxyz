from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from common import spark_session,spark_sales
from pyspark.sql import functions as F, Window
s=spark_session()
try:
    df=spark_sales(s)
    w=Window.partitionBy('customer').orderBy(F.col('day').desc(),F.col('line_id').desc())
    df.withColumn('rn',F.row_number().over(w)).select('customer','line_id','rn').orderBy('customer','rn').show()
finally:s.stop()
