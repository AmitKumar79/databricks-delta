# Databricks Delta Lab
1. Create a cluster in Databricks Community Edition.
2. Upload this notebook (`notebooks/delta_pipeline_demo.py`).
3. Configure MLflow tracking URI: `mlflow.set_tracking_uri("databricks")`
4. Run the pipeline and verify Bronze/Silver outputs.
5. Explore Delta History: `spark.sql("DESCRIBE HISTORY delta.`/mnt/delta/silver_sales`")`
