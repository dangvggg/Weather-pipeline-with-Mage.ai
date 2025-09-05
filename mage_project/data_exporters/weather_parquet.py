import pandas as pd
from sqlalchemy.engine import create_engine
import requests
import json
from mage_ai.data_preparation.shared.secrets import get_secret_value
import io 
from datetime import date
import trino

if 'data_exporter' not in globals():
    from mage_ai.data_preparation.decorators import data_exporter


@data_exporter
def export_data(data, *args, **kwargs):

    df = pd.DataFrame(data)

    trino_host = 'host.docker.internal'
    trino_port = '8080'
    trino_catalog = 'datalake'
    trino_schema = 'raw'
    trino_user = 'admin'

    engine = create_engine(f'trino://{trino_user}@{trino_host}:{trino_port}/{trino_catalog}/{trino_schema}')
    df.to_sql('weather_raw', engine, if_exists='append',chunksize=500, index=False,method='multi') 
    print('complete')