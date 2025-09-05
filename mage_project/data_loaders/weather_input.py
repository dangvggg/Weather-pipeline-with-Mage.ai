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

    # Read the cities data from CSV
    input_cities = pd.read_csv("/home/src/mage_project/vietnam_cities.csv")

    weather_data_final = pd.DataFrame()

    # Loop through each city in the CSV
    for index, row in input_cities.iterrows():
        lat = row['lat']
        lon = row['lng']
    
        # Fetch weather data from OpenWeather API
        weather_url = f"http://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&units=metric&appid={API_KEY}"
        weather_data = requests.get(weather_url).json()

        weather_list = weather_data['list']  


        weather_list_df = pd.json_normalize(weather_list) 
        df_flattened_w = pd.json_normalize(weather_list_df['weather'].explode())

        weather_list_df = weather_list_df.drop(columns=['weather'])

        combined_weather_df = pd.concat([weather_list_df, df_flattened_w], axis=1)

        city_info = weather_data['city'] 
        city_df = pd.json_normalize(city_info)
        city_df = city_df.rename(columns={'id': 'city_id'}) 

        city_df_repeated = pd.concat([city_df] * len(weather_list), ignore_index=True)
        combined_weather_df_2 = pd.concat([combined_weather_df, city_df_repeated], axis=1)
    
        weather_data_final = pd.concat([weather_data_final, combined_weather_df_2], ignore_index=True)
    
    
    
    return weather_data_final
    # return combined_weather_df
    

@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'
