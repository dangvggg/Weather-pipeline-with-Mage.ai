import matplotlib.pyplot as plt
import seaborn as sns
import pickle
import os
import pandas as pd
import numpy as np

if 'custom' not in globals():
    from mage_ai.data_preparation.decorators import custom
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test


@custom
def evaluate_and_export(results, *args, **kwargs):
    """
    Evaluate model performance in more detail and export the model.
    
    Args:
        results: Dict containing model, predictions, and metrics
        
    Returns:
        dict: Final evaluation report and export status
    """
    # Unpack results
    model = results['model']
    y_pred = results['predictions']
    y_test = results['actual']
    metrics = results['metrics']
    feature_importance = results['feature_importance']
    
    # Convert y_test and y_pred to numeric arrays if they're not already
    try:
        # Handle potential type issues
        if isinstance(y_test, dict) or isinstance(y_pred, dict):
            print("Warning: Received dictionary instead of array for y_test or y_pred")
            # If they're dictionaries, try to extract values
            if isinstance(y_test, dict):
                y_test = list(y_test.values())
            if isinstance(y_pred, dict):
                y_pred = list(y_pred.values())
        
        # Convert to numpy arrays
        y_test = np.array(y_test, dtype=float)
        y_pred = np.array(y_pred, dtype=float)
        
        # Create a DataFrame for predictions vs actuals
        eval_df = pd.DataFrame({
            'Actual': y_test,
            'Predicted': y_pred
        })
        
        # Calculate error and percent error
        eval_df['Error'] = eval_df['Actual'] - eval_df['Predicted']
        
        # Handle division by zero in percent error calculation
        with np.errstate(divide='ignore', invalid='ignore'):
            eval_df['Percent_Error'] = (eval_df['Error'] / eval_df['Actual']) * 100
            # Replace infinities and NaNs
            eval_df['Percent_Error'].replace([np.inf, -np.inf], np.nan, inplace=True)
        
        # Generate summary statistics of errors
        error_stats = eval_df['Error'].describe()
        percent_error_stats = eval_df['Percent_Error'].describe()
        
        print("Error Statistics:")
        print(error_stats)
        print("\nPercent Error Statistics:")
        print(percent_error_stats)
        
    except Exception as e:
        print(f"Error in evaluation calculations: {str(e)}")
        print(f"Type of y_test: {type(y_test)}")
        print(f"Type of y_pred: {type(y_pred)}")
        if isinstance(y_test, (list, np.ndarray)) and len(y_test) > 0:
            print(f"Sample y_test value: {y_test[0]}, type: {type(y_test[0])}")
        if isinstance(y_pred, (list, np.ndarray)) and len(y_pred) > 0:
            print(f"Sample y_pred value: {y_pred[0]}, type: {type(y_pred[0])}")
        
        # Fallback with empty statistics
        error_stats = pd.Series().describe()
        percent_error_stats = pd.Series().describe()
    
    # Export the model
    try:
        model_dir = 'models'
        if not os.path.exists(model_dir):
            os.makedirs(model_dir)
        
        model_path = os.path.join(model_dir, 'weather_rf_model.pkl')
        with open(model_path, 'wb') as f:
            pickle.dump(model, f)
        
        # Export feature importance
        feature_imp_path = os.path.join(model_dir, 'feature_importance.csv')
        feature_importance.to_csv(feature_imp_path, index=False)
        
        export_status = {
            'success': True,
            'model_path': model_path,
            'feature_importance_path': feature_imp_path
        }
    except Exception as e:
        export_status = {
            'success': False,
            'error': str(e)
        }
    
    # Return evaluation results and export status
    return {
        'metrics': metrics,
        'error_stats': {
            'error': error_stats.to_dict() if hasattr(error_stats, 'to_dict') else {},
            'percent_error': percent_error_stats.to_dict() if hasattr(percent_error_stats, 'to_dict') else {}
        },
        'top_features': feature_importance.head(10).to_dict() if hasattr(feature_importance, 'head') else {},
        'export_status': export_status
    }