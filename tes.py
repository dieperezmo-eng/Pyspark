
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .master("local[*]") \
    .appName("WSL-Spark-4-OK") \
    .getOrCreate()

print("Spark version:", spark.version)

df = spark.createDataFrame(
    [(1,"Diego","BI"), (2,"Ana","Data"), (3,"Luis","Spark")],
    ["id","nombre","area"]
)

df.show()

df.write.mode("overwrite").parquet("data/processed/test_parquet")

spark.stop()