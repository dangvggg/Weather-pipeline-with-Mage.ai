import pandas as pd

if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test


@transformer
def run(*args, **kwargs):
    data = {
        'city': ['Hanoi', 'Ho Chi Minh', 'Da Nang'],
        'temperature': [29.5, 32.0, 28.0],
        'pm25': [45, 65, 35]
    }
    df = pd.DataFrame(data)
    return df


@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'
