import io
import pandas as pd
import requests
import datetime
import pytz
if 'data_loader' not in globals():
    from mage_ai.data_preparation.decorators import data_loader
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test


@data_loader
def load_data_from_api(*args, **kwargs):
    
    current_time = datetime.datetime.now()
    current_time_utc = datetime.datetime.now(pytz.utc)
    unix_time = int(current_time_utc.timestamp()) 
    history_time = unix_time - 48*60*60
    
    API_KEY = "d702c290d9fe0158abc86e2865b9e023"
    pollution_data_list = pd.DataFrame()

    input_cities = pd.read_csv("/home/src/mage_project/vietnam_cities.csv")
    for index, row in input_cities.iterrows():
        lat = input_cities['lat'][index]
        lon = input_cities['lng'][index]
        
        pollution_url = f"http://api.openweathermap.org/data/2.5/air_pollution/history?lat={lat}&lon={lon}&start={history_time}&end={unix_time}&appid={API_KEY}"

        pollution_data = requests.get(pollution_url).json()
        pollution_df = pd.json_normalize(pollution_data)

        lat, lon = pollution_df['coord.lat'].iloc[0], pollution_df['coord.lon'].iloc[0]
        df_flattened_p = pd.json_normalize(pollution_df['list'].explode())
        pollution_df = pollution_df.drop(columns=['list'])

        pollution_data_final = pd.concat([pollution_df, df_flattened_p], ignore_index=True)
        pollution_data_final['coord.lat'] = lat
        pollution_data_final['coord.lon'] = lon
        pollution_data_final = pollution_data_final.iloc[1:].reset_index(drop=True)
        
        pollution_data_list = pd.concat([pollution_data_list, pollution_data_final], ignore_index=True) 
    return pollution_data_list


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'
