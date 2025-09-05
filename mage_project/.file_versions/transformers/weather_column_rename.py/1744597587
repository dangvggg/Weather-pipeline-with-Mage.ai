import pandas as pd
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
    df = pd.DataFrame(data)
    # Specify your transformation logic here
    df['partition_date'] = pd.to_datetime(df['dt'], unit='s').dt.strftime('%Y-%m-%d')
    
    df = df.rename(columns={
    "coord.lon": "lon",
    "coord.lat": "lat",
    "main.temp" : "main_temp" ,
    "main.feels_like" : "feels_like",
    "main.temp_min" : "temp_min",
    "main.temp_max" : "temp_max",
    "main.pressure" : "pressure",
    "main.humidity" : "humidity",
    "main.sea_level" : "sea_level",
    "main.grnd_level" : "grnd_level",
    "main.temp_kf" : "temp_kf",
    "wind.speed" : "speed",
    "wind.deg" : "deg",
    "sys.pod" : "pod",
    "sys.country" : "country",
    "wind.gust" : "gust",
    "rain.3h" : "rain_3h",
    "clouds.all" : "cloud_all"
    })
    return df
    


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'
