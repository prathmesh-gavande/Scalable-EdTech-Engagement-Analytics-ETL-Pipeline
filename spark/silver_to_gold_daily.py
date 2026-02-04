from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col,
    countDistinct,
    sum as spark_sum,
    avg
)

spark = (
    SparkSession.builder
    .appName("OULAD_Silver_to_Gold_Daily")
    .enableHiveSupport()
    .config("spark.sql.shuffle.partitions", "8")
    .getOrCreate()
)

silver_enriched_path = (
    "hdfs://localhost:9000/"
    "user/datalake/silver/edtech/student_vle_enriched"
)

gold_path = (
    "hdfs://localhost:9000/"
    "user/datalake/gold/edtech/daily_engagement_metrics"
)

silver_df = spark.read.parquet(silver_enriched_path)

gold_df = (
    silver_df
    .groupBy(
        "code_module",
        "code_presentation",
        "date"
    )
    .agg(
        countDistinct("id_student").alias("daily_active_students"),
        spark_sum("sum_click").alias("total_clicks"),
        avg("sum_click").alias("avg_clicks_per_student")
    )
)

(
    gold_df
    .write
    .mode("overwrite")
    .partitionBy("code_module", "code_presentation")
    .parquet(gold_path)
)

print("SUCCESS: Gold layer (daily engagement metrics) created.")

spark.stop()
