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
    # Specify your custom logic here
    X_train,y_train,X_test,y_test  = [pd.DataFrame(d) for d in data]

    model = LinearRegression()
    model.fit(X_train, y_train)

    # Predict on test data
    predictions = model.predict(X_test)

    # Evaluate the model
    mse = mean_squared_error(y_test, predictions)
    print(f"Mean Squared Error: {mse}")

    # Example Prediction
    print("Predicted:", predictions[:5])
    print("Actual:", y_test['temperature'][:5])

    predictions_df=pd.DataFrame(predictions)
    # Wrap predictions if needed
    y_test = y_test.reset_index(drop=True)
    predictions_df = predictions_df.reset_index(drop=True)

    # Combine side by side
    combined_df = pd.concat([y_test, predictions_df], axis=1)

# Example column renaming for clarity
    combined_df.columns = ['actual_temperature', 'predicted_temperature']

    return combined_df
    
    

@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'
