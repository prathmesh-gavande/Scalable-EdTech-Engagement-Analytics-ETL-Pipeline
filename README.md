# Scalable EdTech Data Lakehouse & Engagement Analytics Engine

##  Project Overview
This project implements an end-to-end **Big Data Lakehouse pipeline** using the **Medallion Architecture (Bronze → Silver → Gold)** to analyze large-scale student engagement data from the Open University Learning Analytics Dataset (OULAD).

The system processes raw Virtual Learning Environment (VLE) interaction logs, transforms them using Apache Spark, stores optimized analytics-ready data in Apache Hive, and visualizes insights using Tableau Public.

---

##  Architecture
**Medallion Architecture**
- **Bronze Layer**: Raw CSV ingestion into HDFS
- **Silver Layer**: Cleaned, enriched, optimized Parquet data
- **Gold Layer**: Aggregated analytics tables for BI reporting

## Architecture Diagram
![Architecture Diagram](assets/images/architecture.jpeg)
---

##  Tech Stack
| Component | Technology |
|--------|-----------|
| Storage | HDFS (Hadoop 3.3.2) |
| Processing | PySpark (Standalone Cluster) |
| Data Warehouse | Hive 3.1.2 |
| Orchestration | Apache Airflow 2.11.0 |
| Visualization | Tableau Public |
| Dataset | OULAD (Kaggle) |

---

##  Project Structure
```
EdTech_ETL_pipeline/
│
├── data/
│ └── raw/
│
├── spark/
│ ├── bronze_to_silver.py
│ ├── silver_enrichment.py
│ └── silver_to_gold_daily.py
│
├── hive/
│ ├── ddl/
│ │ └── gold_tables.sql
│ └── queries/
│
├── airflow/
│ └── dags/
│ └── edtech_etl_dag.py
│
├── tableau_export/
│ └── edtech_engagement.csv
│
└── README.md
```


---

##  Data Pipeline Flow
1. Raw CSV files ingested into **HDFS Bronze Layer**
2. PySpark cleans and validates data → **Silver Layer**
3. Broadcast joins enrich student activity with VLE metadata
4. Sessionized & aggregated metrics written to **Gold Layer**
5. Hive external tables expose analytics data
6. Airflow automates daily execution
7. Tableau Public visualizes engagement metrics


---

##  Airflow DAG
- Tasks:
  - Bronze → Silver transformation
  - Silver enrichment
  - Silver → Gold aggregation

---
##  Project Screenshots
#### Medallion Architecture
![Medallion Architecture](assets/images/hadoop_medallion.png)

#### Spark Applications 
![spark](assets/images/spark_worker.png)

#### Airflow
![airflow 1](assets/images/airflow1.png)
####
![airflow 2](assets/images/airflow2.png)

#### Tableau Analytics
![analytics](assets/images/analytics.jpeg)
---


##  Dataset Source
- Open University Learning Analytics Dataset (OULAD)  
- Source: https://www.kaggle.com/datasets/tedogogoladze/open-university-analytics-datasets-unzipped

---


##  Future Enhancements
- Incremental loads
- Real-time streaming ingestion
- Advanced sessionization
- ML-based engagement prediction



