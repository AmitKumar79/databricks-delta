from pyspark.sql import SparkSession
from delta.tables import DeltaTable
import mlflow

spark = SparkSession.builder.appName("DeltaPipelineDemo").getOrCreate()

# Create Bronze Delta table
df = spark.read.csv("/mnt/data/raw/sales.csv", header=True, inferSchema=True)
df.write.format("delta").mode("overwrite").save("/mnt/delta/bronze_sales")

# Transform → Silver
bronze = spark.read.format("delta").load("/mnt/delta/bronze_sales")
silver = bronze.filter("amount > 0")
silver.write.format("delta").mode("overwrite").save("/mnt/delta/silver_sales")

# Register MLflow experiment
mlflow.set_experiment("/Shared/delta_demo")
with mlflow.start_run():
    mlflow.log_param("records", silver.count())
    mlflow.log_metric("avg_amount", silver.agg({"amount":"avg"}).collect()[0][0])

print("✅ Delta pipeline completed.")
