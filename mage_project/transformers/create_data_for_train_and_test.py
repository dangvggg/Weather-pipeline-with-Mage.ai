import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, TimeSeriesSplit
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import matplotlib.pyplot as plt
import seaborn as sns

if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test


@transformer
def prepare_data(df, *args, **kwargs):
    """
    Prepare data for modeling.
    
    Args:
        df: pandas DataFrame with the raw data
        
    Returns:
        pandas DataFrame: The prepared data
    """
    # Make a copy to avoid modifying the original
    prepared_df = df.copy()
    
    # Check for missing values
    missing_values = prepared_df.isnull().sum()
    print(f"Missing values:\n{missing_values}")
    
    # Handle missing values if any
    if missing_values.sum() > 0:
        # For numerical columns, fill with median
        num_cols = prepared_df.select_dtypes(include=['int64', 'float64']).columns
        for col in num_cols:
            if prepared_df[col].isnull().sum() > 0:
                prepared_df[col] = prepared_df[col].fillna(prepared_df[col].median())
        
        # For categorical columns, fill with mode
        cat_cols = prepared_df.select_dtypes(include=['object']).columns
        for col in cat_cols:
            if prepared_df[col].isnull().sum() > 0:
                prepared_df[col] = prepared_df[col].fillna(prepared_df[col].mode()[0])
    
    # Convert categorical data to one-hot encoding
    if 'name' in prepared_df.columns:
        prepared_df = pd.get_dummies(prepared_df, columns=['name'], drop_first=True)
    
    print(f"Prepared data shape: {prepared_df.shape}")
    print(f"Final columns: {prepared_df.columns.tolist()}")
    
    return prepared_df


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'
