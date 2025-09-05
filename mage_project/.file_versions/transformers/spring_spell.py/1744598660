import pandas as pd
import io
from datetime import date

if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test


@transformer
def transform(data, *args, **kwargs):
    """
    Template code for a transformer block.

    Add more parameters to this function if this block has multiple parent blocks.
    There should be one parameter for each output variable from each parent block.

    Args:
        data: The output from the upstream parent block
        args: The output from any additional upstream blocks (if applicable)

    Returns:
        Anything (e.g. data frame, dictionary, array, int, str, etc.)
    """
    # Specify your transformation logic here
    df = pd.DataFrame(data)
    df['partition_date'] = pd.to_datetime(df['dt'], unit='s').dt.strftime('%Y-%m-%d')
    df = df.rename(columns={
    "coord.lon": "lon",
    "coord.lat": "lat",
    "main.aqi" : "aqi" ,
    "components.co" : "co" ,
    "components.no" : "nitro_oxide",
    "components.no2": "no2",
    "components.o3" : "o3",
    "components.so2": "so2" ,
    "components.pm2_5": "pm2_5",
    "components.pm10" : "pm10" ,
    "components.nh3"  : "nh3"
    })
    return df


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'
