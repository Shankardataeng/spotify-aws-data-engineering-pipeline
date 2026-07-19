# Spotify End-to-End Data Engineering Pipeline using AWS

This project demonstrates a fully serverless, production-grade Data Engineering pipeline built on AWS to process, clean, and analyze Spotify streaming history. 

## 🏗️ Architecture Diagram
`S3 (Raw CSV) ➔ AWS Glue (PySpark ETL) ➔ S3 (Cleaned Parquet) ➔ AWS Glue Crawler ➔ Amazon Athena (SQL Analytics)`

<img width="1408" height="768" alt="Spotify_arch" src="https://github.com/user-attachments/assets/69b2bd94-8160-4c9b-997d-1722bc6ec574" />

## 🚀 Key Features
- **Serverless Data Lake:** Implemented using Amazon S3 with separate zones for Raw and Cleaned data.
- **PySpark ETL Job:** Developed an AWS Glue job to clean data, handle null values, convert data types, and derive new features (`played_date`, `played_time`, `minutes_played`).
- **Columnar Storage Optimization:** Transformed raw CSV data into **Parquet format** to reduce storage costs and speed up Athena queries.
- **Cloud SQL Analytics:** Used Amazon Athena to run analytical queries and generate business insights directly from the data lake without dbt dependencies.

## 📂 Project Structure
- `glue_spark_job.py`: The core PySpark script executed by AWS Glue for ETL.
- `athena_analytics_queries.sql`: SQL scripts used for data modeling (Fact Table creation) and analytical insights.

## 📊 Analytics & Insights Generated
Using Amazon Athena (Presto SQL), the following insights were uncovered:
1. **Most Played Tracks:** Top songs based on total minutes listened.
2. **Device/Platform Distribution:** Analysis of streaming hours across different devices (Android, iOS, Web).
3. **Weekly Listening Patterns:** Custom `CASE WHEN` logic to determine the busiest days of the week for music streaming.
4. **Skip Rate Metrics:** Percentage of skipped vs. fully played tracks.

## 🛠️ Tech Stack
- **Cloud:** AWS (S3, Glue, Athena, IAM)
- **Languages:** PySpark (Python), SQL (Presto/Trino)
- **Data Format:** CSV (Raw), Parquet (Target)

---
Developed by SHANKAR
