import io
import pandas as pd
import requests
if 'data_loader' not in globals():
    from mage_ai.data_preparation.decorators import data_loader
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test


@data_loader
def load_data_from_api(*args, **kwargs):
    """
    Template for loading data from API
    """
    API_KEY = "d702c290d9fe0158abc86e2865b9e023"
    weather_data_list = []

    input_cities = pd.read_csv("/home/src/mage_project/vietnam_cities.csv")
    for index, row in input_cities.iterrows():
        lat = input_cities['lat'][index]
        lon = input_cities['lng'][index]
        
        weather_url = f"http://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&units=metric&appid={API_KEY}&units=metric"

        weather_data = requests.get(weather_url).json()
        today_forecast = weather_data['list'][:8]
        
        weather_data_list.append(today_forecast) 
        
    
 
    weather_df = pd.json_normalize(weather_data_list)
    print(weather_df)
    # df_flattened_w = pd.json_normalize(weather_df['weather'].explode())  
    # weather_df = weather_df.drop(columns=['weather'])
    # df_flattened_w = df_flattened_w.rename(columns=lambda x: f"weather_{x}" if x in weather_df.columns else x)
    # combined_weather_df = pd.concat([weather_df, df_flattened_w], axis=1)
    return 0
    # return combined_weather_df
    

@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'
