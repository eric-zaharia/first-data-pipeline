#!/bin/bash
set -e

if [ -e "/opt/airflow/requirements.txt" ]; then
    pip install --upgrade pip
    pip install --no-cache-dir -r /opt/airflow/requirements.txt
fi

exec airflow standalone