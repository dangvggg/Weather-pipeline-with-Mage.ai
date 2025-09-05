if 'data_exporter' not in globals():
    from mage_ai.data_preparation.decorators import data_exporter


@data_exporter
def run(data, *args, **kwargs):
    # Make sure this returns a Pandas DataFrame
    return data


