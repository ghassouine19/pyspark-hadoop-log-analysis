FROM bitnami/spark:latest

USER root
COPY requirements.txt /app/requirements.txt
COPY src/ /app/src/

RUN pip install --upgrade pip && \
    pip install -r /app/requirements.txt

WORKDIR /app/src