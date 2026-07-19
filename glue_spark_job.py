import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql.functions import col, lit, to_date, date_format, round, coalesce

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)

datasource = glueContext.create_dynamic_frame.from_catalog(
    database = "spotify_raw_db",
    table_name = "spotify_history_csv"
    )
df = datasource.toDF()
df.show(5)

# Check is not empty track name and artist name
df_cleaned = df.filter(df["track_name"].isNotNull() & df["artist_name"].isNotNull())

#change played milliseconds to minutes
df_cleaned = df_cleaned.withColumn("minutes_played", round(col("ms_played")/60000))

#Check shuffle and skipped in null replace False
df_cleaned = df_cleaned.withColumn("shuffle", coalesce(col("shuffle"), lit(False)))
df_cleaned = df_cleaned.withColumn("skipped", coalesce(col("skipped"), lit(False)))

df_cleaned = df_cleaned.withColumn("platform", coalesce(col("platform"), lit("UNKNOWN")))

df_cleaned = df_cleaned.withColumn("played_date", to_date("ts"))
df_cleaned = df_cleaned.withColumn("played_time", date_format("ts", "HH:mm:ss"))


df_cleaned.show(5)
target_s3_path = "s3://spotify-streaming-history/spotify-cleaned-data/"

df_cleaned.write.mode("overwrite").parquet(target_s3_path)

job.commit()