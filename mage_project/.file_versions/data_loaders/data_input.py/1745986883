import pandas as pd
from sqlalchemy.engine import create_engine
import requests
import json
from mage_ai.data_preparation.shared.secrets import get_secret_value
import io 
from datetime import date
import trino

if 'data_loader' not in globals():
    from mage_ai.data_preparation.decorators import data_loader
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test


@data_loader
def load_data(*args, **kwargs):
    """
    Template code for loading data from any source.

    Returns:
        Anything (e.g. data frame, dictionary, array, int, str, etc.)
    """
    # Specify your data loading logic here
    trino_host = 'host.docker.internal'
    trino_port = '8080'
    trino_catalog = 'datalake'
    trino_schema = 'raw'
    trino_user = 'admin'

    
    engine = create_engine(f'trino://{trino_user}@{trino_host}:{trino_port}/{trino_catalog}/{trino_schema}')
    query = """
        Select name, dt_txt, temperature, humidity, wind_speed, wind_deg, wind_gust
        from datalake.refined.weather_refined   
        """
    df = pd.read_sql(query, engine)

    if 'dt_txt' in df.columns:
            df['datetime'] = pd.to_datetime(df['dt_txt'])
            df['date'] = df['datetime'].dt.date
            df['year'] = df['datetime'].dt.year
            df['month'] = df['datetime'].dt.month
            df['day'] = df['datetime'].dt.day
            df['hour'] = df['datetime'].dt.hour
            df['dayofweek'] = df['datetime'].dt.dayofweek
            
            # Drop original datetime column to avoid duplicating information
            df = df.drop('dt_txt', axis=1)
            if 'datetime' in df.columns:
                df = df.drop('datetime', axis=1)
        
    print(f"Loaded data with shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
    return df


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'
