from sklearn.preprocessing import StandardScaler

if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test


@transformer
def transform_features(data, *args, **kwargs):
    """
    Apply custom transformations to the data splits.
    
    Args:
        data: Tuple of (X_train, X_test, y_train, y_test)
        
    Returns:
        tuple: Transformed (X_train, X_test, y_train, y_test)
    """
    # Unpack the data splits
    X_train, X_test, y_train, y_test = data
    
    # Create copies to avoid modifying the original data
    X_train_transformed = X_train.copy()
    X_test_transformed = X_test.copy()
    
    # 1. Standardize numerical features
    numerical_cols = X_train_transformed.select_dtypes(include=['int64', 'float64']).columns
    non_binary_cols = [col for col in numerical_cols 
                      if X_train_transformed[col].nunique() > 2]
    
    if len(non_binary_cols) > 0:
        scaler = StandardScaler()
        X_train_transformed[non_binary_cols] = scaler.fit_transform(X_train_transformed[non_binary_cols])
        X_test_transformed[non_binary_cols] = scaler.transform(X_test_transformed[non_binary_cols])
    
    # 2. Create interaction features
    if 'wind_speed' in X_train_transformed.columns and 'humidity' in X_train_transformed.columns:
        X_train_transformed['wind_humidity'] = X_train_transformed['wind_speed'] * X_train_transformed['humidity']
        X_test_transformed['wind_humidity'] = X_test_transformed['wind_speed'] * X_test_transformed['humidity']
    
    # 3. Add polynomial features
    if 'humidity' in X_train_transformed.columns:
        X_train_transformed['humidity_squared'] = X_train_transformed['humidity'] ** 2
        X_test_transformed['humidity_squared'] = X_test_transformed['humidity'] ** 2
    
    # 4. Create time period features
    if 'hour' in X_train_transformed.columns:
        X_train_transformed['is_morning'] = (X_train_transformed['hour'] >= 6) & (X_train_transformed['hour'] < 12)
        X_train_transformed['is_afternoon'] = (X_train_transformed['hour'] >= 12) & (X_train_transformed['hour'] < 18)
        X_train_transformed['is_evening'] = (X_train_transformed['hour'] >= 18) & (X_train_transformed['hour'] < 22)
        X_train_transformed['is_night'] = (X_train_transformed['hour'] >= 22) | (X_train_transformed['hour'] < 6)
        
        X_test_transformed['is_morning'] = (X_test_transformed['hour'] >= 6) & (X_test_transformed['hour'] < 12)
        X_test_transformed['is_afternoon'] = (X_test_transformed['hour'] >= 12) & (X_test_transformed['hour'] < 18)
        X_test_transformed['is_evening'] = (X_test_transformed['hour'] >= 18) & (X_test_transformed['hour'] < 22)
        X_test_transformed['is_night'] = (X_test_transformed['hour'] >= 22) | (X_test_transformed['hour'] < 6)
    
    print(f"Transformed features - training set shape: {X_train_transformed.shape}")
    print(f"New features added: {set(X_train_transformed.columns) - set(X_train.columns)}")
    
    return (X_train_transformed, X_test_transformed, y_train, y_test)


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'
