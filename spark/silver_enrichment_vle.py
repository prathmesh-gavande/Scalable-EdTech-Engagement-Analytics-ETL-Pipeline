from pyspark.sql import SparkSession
from pyspark.sql.functions import col, broadcast

spark = (
    SparkSession.builder
    .appName("OULAD_Silver_Enrichment_VLE")
    .enableHiveSupport()
    .config("spark.sql.shuffle.partitions", "8")
    .getOrCreate()
)

silver_path = "hdfs://localhost:9000/user/datalake/silver/edtech/student_vle_processed"
vle_path = "hdfs://localhost:9000/user/datalake/bronze/edtech/vle/vle.csv"
enriched_path = "hdfs://localhost:9000/user/datalake/silver/edtech/student_vle_enriched"

silver_df = spark.read.parquet(silver_path)

vle_df = (
    spark.read
    .option("header", True)
    .option("inferSchema", True)
    .csv(vle_path)
    .select(
        col("id_site").cast("long"),
        col("code_module"),
        col("code_presentation"),
        col("activity_type")
    )
)

enriched_df = silver_df.join(
    broadcast(vle_df),
    on=["id_site", "code_module", "code_presentation"],
    how="left"
)

(
    enriched_df
    .write
    .mode("overwrite")
    .partitionBy("code_module", "code_presentation")
    .parquet(enriched_path)
)

print("SUCCESS: Silver enrichment with VLE completed.")

spark.stop()
