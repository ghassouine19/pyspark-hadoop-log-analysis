from pyspark.sql import SparkSession
from pyspark.sql.functions import regexp_extract, col

spark = SparkSession.builder.appName("LogAnalysis").getOrCreate()

input_path = "hdfs://namenode:9000/logs/sample_logs.log"  # adapte ce path selon ton infra

log_pattern = r'(\S+) (\S+) (\S+) \[(.*?)\] "(.*?)" (\d{3}) (\S+)'

logs = spark.read.text(input_path)

extracted_df = logs.select(
    regexp_extract('value', log_pattern, 1).alias('ip'),
    regexp_extract('value', log_pattern, 4).alias('timestamp'),
    regexp_extract('value', log_pattern, 5).alias('request'),
    regexp_extract('value', log_pattern, 6).alias('status'),
)

# Top pages visitées
top_pages = extracted_df.filter(col('status') == '200') \
    .groupBy('request').count() \
    .orderBy(col('count').desc())

top_pages.show(10)

# Sauvegarde sur HDFS
top_pages.write.csv("hdfs://namenode:9000/output/top_pages", mode="overwrite")