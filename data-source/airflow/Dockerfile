FROM apache/airflow:2.10.0

USER root

RUN apt-get update && \
    apt-get install -y gcc g++ unixodbc unixodbc-dev curl && \
    curl https://packages.microsoft.com/keys/microsoft.asc | apt-key add - && \
    curl https://packages.microsoft.com/config/debian/12/prod.list > /etc/apt/sources.list.d/mssql-release.list && \
    apt-get update && \
    ACCEPT_EULA=Y apt-get install -y msodbcsql18

USER airflow

COPY ../publisher /opt/airflow/publisher

COPY ../config /opt/airflow/config

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt