from pyspark.ml.feature import VectorAssembler, StandardScaler
from pyspark.ml.clustering import KMeans
def cluster(df,k):
    x=VectorAssembler(inputCols=['recency','frequency','monetary'],outputCol='features').transform(df)
    scaled=StandardScaler(inputCol='features',outputCol='scaled').fit(x).transform(x)
    model=KMeans(k=k,seed=42,featuresCol='scaled').fit(scaled)
    return model.transform(scaled)
