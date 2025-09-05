from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
import pandas as pd
import numpy as np

if 'custom' not in globals():
    from mage_ai.data_preparation.decorators import custom
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test


@custom
def transform_custom(data, *args, **kwargs):
    """
    args: The output from any upstream parent blocks (if applicable)

    Returns:
        Anything (e.g. data frame, dictionary, array, int, str, etc.)
    """
    
    df = pd.DataFrame(data)

    df['dt_txt'] = pd.to_datetime(df['dt_txt'])  # Ensure dt is datetime
    df = df.sort_values('dt_txt')

    train_df = pd.DataFrame()
    test_df = pd.DataFrame()

    test_days = 3
    

    for city in df['name'].unique():
        city_data = df[df['name'] == city].copy()
        
        # Get the unique dates for this city
        unique_dates = city_data['dt_txt'].dt.date.unique()
        
        # Split based on dates - newest 'test_days' days go to test
        if len(unique_dates) > test_days:
            test_dates = unique_dates[-test_days:]  # Take the most recent dates
            
            # Split the data
            city_test = city_data[city_data['dt_txt'].dt.date.isin(test_dates)]
            city_train = city_data[~city_data['dt_txt'].dt.date.isin(test_dates)]
            
            test_df = pd.concat([test_df, city_test])
            train_df = pd.concat([train_df, city_train])
        else:
            # If we don't have enough days, put all in train (or handle as needed)
            print(f"Warning: City {n} has fewer than {test_days} days of data")
            train_df = pd.concat([train_df, city_data])

    # 3. Now prepare features as you did before
    # Encode categorical variables
    train_df['city_encoded'] = train_df['name'].astype('category').cat.codes
    test_df['city_encoded'] = test_df['name'].astype('category').cat.codes

    # Ensure that the city encoding is the same in both datasets
    city_mapping = dict(zip(train_df['name'].unique(), train_df['city_encoded'].unique()))
    test_df['city_encoded'] = test_df['name'].map(city_mapping)

    # Select features and target
    X_train = train_df[['humidity', 'wind_speed', 'wind_deg', 'wind_gust', 'city_encoded']]
    y_train = train_df['temperature']

    X_test = test_df[['humidity', 'wind_speed', 'wind_deg', 'wind_gust', 'city_encoded']]
    y_test = test_df['temperature']


    rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
    rf_model.fit(X_train, y_train)

    # Predict and evaluate
    y_pred = rf_model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    print(f"Random Forest Mean Squared Error: {mse}")


    print("Predicted:", y_pred)
    print("Actual:", y_test)

    # Ensure all data is numeric
    y_pred_df=pd.DataFrame(y_pred)
    # Wrap predictions if needed
    y_test = y_test.reset_index(drop=True)
    y_pred_df = y_pred_df.reset_index(drop=True)

    # Combine side by side
    combined_df = pd.concat([y_test, y_pred_df], axis=1)

# Example column renaming for clarity
    combined_df.columns = ['actual_temperature', 'predicted_temperature']

    return combined_df





@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'
