# Databricks notebook source
from pyspark.sql import functions as F
from pyspark.sql.window import Window

LANDING = "s3://<bucket>/landing/weather/"  # Azure: abfss://lake@<account>.dfs.core.windows.net/landing/weather/
cols = ["city", "observed_at", "temperature_c", "humidity_pct", "rain_mm"]

spark.sql("CREATE SCHEMA IF NOT EXISTS main.weather")

# bronze: raw Kafka files
spark.read.parquet(LANDING).withColumn("loaded_at", F.current_timestamp()) \
    .write.mode("overwrite").saveAsTable("main.weather.bronze_stream")

stream = spark.table("main.weather.bronze_stream").select(*cols).withColumn("priority", F.lit(1))
batch = spark.table("main.weather_api.weather_hourly").select(*cols).withColumn("priority", F.lit(2))

w = Window.partitionBy("city", "observed_at").orderBy("priority")
silver = (stream.unionByName(batch)
          .withColumn("observed_at", F.to_timestamp("observed_at"))
          .filter(F.col("temperature_c").between(-10, 60))
          .withColumn("rn", F.row_number().over(w))
          .filter("rn = 1").drop("rn", "priority"))

silver.write.mode("overwrite").saveAsTable("main.weather.silver_weather")

opts = {"sfUrl": "<account_identifier>.snowflakecomputing.com", "sfUser": "<user>",
        "pem_private_key": dbutils.secrets.get("weather", "sf_private_key"),
        "sfDatabase": "WEATHER", "sfSchema": "RAW", "sfWarehouse": "COMPUTE_WH"}
silver.write.format("snowflake").options(**opts).option("dbtable", "SILVER_WEATHER").mode("overwrite").save()
