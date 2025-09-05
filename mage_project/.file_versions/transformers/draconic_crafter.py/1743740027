import pandas as pd
if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test


@transformer
def transform(data, *args, **kwargs):
    pollution_df = pd.json_normalize(data)
    # Specify your transformation logic here
    lat, lon = pollution_df['coord.lat'].iloc[0], pollution_df['coord.lon'].iloc[0]
    df_flattened_p = pd.json_normalize(pollution_df['list'].explode())
    pollution_df = pollution_df.drop(columns=['list'])

    pollution_data_final = pd.concat([pollution_df, df_flattened_p], ignore_index=True)
    pollution_data_final['coord.lat'] = lat
    pollution_data_final['coord.lon'] = lon
    pollution_data_final = pollution_data_final.iloc[1:].reset_index(drop=True)
    return pollution_data_final


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'
