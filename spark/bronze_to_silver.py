from pyspark.sql import SparkSession
from pyspark.sql.functions import col, current_date, current_timestamp

spark = (
    SparkSession.builder
    .appName("OULAD_Bronze_to_Silver")
    .enableHiveSupport()
    .config("spark.sql.adaptive.enabled", "true")
    .config("spark.sql.shuffle.partitions", "8")
    .getOrCreate()
)

bronze_path = "hdfs://localhost:9000/user/datalake/bronze/edtech/student_vle/studentVle.csv"
silver_path = "hdfs://localhost:9000/user/datalake/silver/edtech/student_vle_processed"

bronze_df = spark.read.csv(
    bronze_path,
    header=True,
    inferSchema=True
)

total_rows = bronze_df.count()
print(f"Rows read from Bronze: {total_rows}")

cleaned_df = (
    bronze_df
    .dropna(subset=["id_student", "id_site"])
    .filter(col("sum_click") > 0)
    .filter(col("date") >= 0)
)

cleaned_rows = cleaned_df.count()
print(f"Rows after cleaning: {cleaned_rows}")

silver_df = cleaned_df.select(
    col("code_module").cast("string"),
    col("code_presentation").cast("string"),
    col("id_student").cast("long"),
    col("id_site").cast("long"),
    col("date").cast("int"),
    col("sum_click").cast("int")
).withColumn(
    "ingestion_date", current_date()
).withColumn(
    "ingestion_timestamp", current_timestamp()
)

(
    silver_df
    .write
    .mode("overwrite")
    .partitionBy("code_module", "code_presentation")
    .parquet(silver_path)
)

print("SUCCESS: Bronze → Silver transformation completed.")

spark.stop()
