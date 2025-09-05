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
    """
    Exports data to some source.

    Args:
        data: The output from the upstream parent block
        args: The output from any additional upstream blocks (if applicable)

    Output (optional):
        Optionally return any object and it'll be logged and
        displayed when inspecting the block run.
    """
    df = pd.DataFrame(data)

    trino_host = 'host.docker.internal'
    trino_port = '8080'
    trino_catalog = 'datalake'
    trino_schema = 'raw'
    trino_user = 'admin'

    
    engine = create_engine(f'trino://{trino_user}@{trino_host}:{trino_port}/{trino_catalog}/{trino_schema}')
    df.to_sql('pollution_raw', engine,chunksize=500, if_exists='append', index=False,method='multi')
    print('complete')
