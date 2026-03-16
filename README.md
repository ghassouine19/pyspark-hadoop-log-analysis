# Projet Data Engineering PySpark & Hadoop : Analyse des logs web

## Objectif
Analyser les logs web stockés sur HDFS avec PySpark pour extraire des insights comme les pages les plus consultées.

## Structure du projet
- `data/` : Contient des logs d'exemple.
- `src/` : Scripts PySpark.
- `run_spark.sh` : Script d'exécution du job.
- `docker/Dockerfile` : Image Docker Spark.
- `requirements.txt` : Dépendances Python.

## Etapes pour lancer le projet

1. **Installer Hadoop & Spark (par exemple avec Docker)**
   - Utiliser l'image Bitnami ou [Big Data Europe](https://github.com/big-data-europe/docker-hadoop)
   - Démarrer HDFS et Spark.

2. **Copier les logs sur HDFS**
   ```
   hdfs dfs -mkdir -p /logs
   hdfs dfs -put data/sample_logs.log /logs/
   ```

3. **Construire l'image Docker**
   ```
   docker build -t log-spark docker/
   ```

4. **Lancer le job**
   ```
   ./run_spark.sh
   ```

5. **Voir les résultats sur HDFS**
   ```
   hdfs dfs -ls /output/top_pages
   hdfs dfs -cat /output/top_pages/part-*.csv
   ```

## Aller plus loin
- Agrégation par IP/hour.
- Filtrer les erreurs (`status >= 400`).
- Enrichir avec GeoIP ou User-Agent.
- Orchestration avec Airflow.
- Monitoring du pipeline.

## Exemple de log Apache

```
127.0.0.1 - - [10/Oct/2020:13:55:36 +0200] "GET /index.html HTTP/1.1" 200 2326
192.168.1.1 - - [10/Oct/2020:14:10:05 +0200] "POST /login HTTP/1.1" 403 123
```