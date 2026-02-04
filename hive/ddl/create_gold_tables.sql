CREATE DATABASE IF NOT EXISTS edtech_gold;

USE edtech_gold;

CREATE EXTERNAL TABLE IF NOT EXISTS daily_engagement_metrics (
    activity_date INT,
    daily_active_students INT,
    total_clicks BIGINT,
    avg_clicks_per_student DOUBLE
)
PARTITIONED BY (
    code_module STRING,
    code_presentation STRING
)
STORED AS PARQUET
LOCATION '/user/datalake/gold/edtech/daily_engagement_metrics';

--This command: 1)Scans HDFS  2)Finds partition folders  3)Adds them to Hive metastore
MSCK REPAIR TABLE edtech_gold.daily_engagement_metrics;