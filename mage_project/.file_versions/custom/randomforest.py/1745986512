from sklearn.model_selection import train_test_split

if 'custom' not in globals():
    from mage_ai.data_preparation.decorators import custom
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test


@custom
def split_data(df, *args, **kwargs):
    """
    Split data into training and testing sets.
    
    Args:
        df: pandas DataFrame with prepared data
        
    Returns:
        tuple: (X_train, X_test, y_train, y_test)
    """
    # Define features and target
    # Assuming 'temperature' is the target variable - change if needed
    target_column = 'temperature'
    
    # Check if target column exists
    if target_column not in df.columns:
        raise ValueError(f"Target column '{target_column}' not found in data. Available columns: {df.columns.tolist()}")
    
    # Extract features and target
    X = df.drop(target_column, axis=1)
    y = df[target_column]
    
    # Drop non-feature columns if they exist
    drop_cols = ['date']
    for col in drop_cols:
        if col in X.columns:
            X = X.drop(col, axis=1)
    
    # Split the data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print(f"X_train shape: {X_train.shape}")
    print(f"X_test shape: {X_test.shape}")
    
    return (X_train, X_test, y_train, y_test)


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'
