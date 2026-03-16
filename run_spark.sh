#!/bin/bash
# Adapte l'URL HDFS et les variables selon ton infra Docker/Hadoop

spark-submit --master spark://spark-master:7077 parse_logs.py