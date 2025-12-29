#%%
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


#%%
df = spark.read.csv(
    "file:///C:/Descriptiva/Pyspark/data/raw/cars.csv",
    sep=";",
    header=True,
    inferSchema=True
)

from pyspark.sql.functions import col

df = df.filter(col("Name") != "STRING")
df.show(5)



#%%
df.write.mode("overwrite").parquet(
    "file:///C:/Descriptiva/Pyspark/data/processed/cars.parquet"
)
#%%
df_2 = spark.read.parquet(
    "file:///C:/Descriptiva/Pyspark/data/processed/cars.parquet"
)
df_2.show(5)
# %%
