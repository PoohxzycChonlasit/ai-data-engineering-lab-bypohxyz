from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from common import spark_session
from pyspark.ml.feature import VectorAssembler, StandardScaler
from pyspark.ml.clustering import KMeans
s=spark_session()
try:
    df=s.createDataFrame([(1,1,10.0),(2,1,12.0),(8,5,90.0),(9,6,110.0)],['recency','frequency','monetary'])
    x=VectorAssembler(inputCols=['recency','frequency','monetary'],outputCol='features').transform(df)
    scaled=StandardScaler(inputCol='features',outputCol='scaled').fit(x).transform(x)
    model=KMeans(k=2,seed=42,featuresCol='scaled').fit(scaled)
    model.transform(scaled).select('prediction').show()
    print(model.summary.trainingCost)
finally:s.stop()
