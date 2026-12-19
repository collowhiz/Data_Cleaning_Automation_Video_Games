FROM apache/airflow:3.0.2

USER root
RUN mkdir -p /opt/airflow/dags /opt/airflow/data /opt/airflow/logs /opt/airflow/plugins /opt/airflow/data_cleaning \
    && chown -R airflow:0 /opt/airflow/dags /opt/airflow/data /opt/airflow/logs /opt/airflow/plugins /opt/airflow/data_cleaning \
    && chmod -R g+rwX /opt/airflow/dags /opt/airflow/data /opt/airflow/logs /opt/airflow/plugins /opt/airflow/data_cleaning

USER airflow
COPY --chown=airflow:0 data_cleaning /opt/airflow/data_cleaning
