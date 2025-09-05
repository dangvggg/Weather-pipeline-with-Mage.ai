import trino
from datetime import date

if 'custom' not in globals():
    from mage_ai.data_preparation.decorators import custom
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test
@custom
def land_to_raw(data,data_2):
    # connect to trino by trino sdk 
    # -> write script to insert into 
    # -> record id increment?(count)
    # can u partition? -> by lat, lon ? by datetime ? 
    # -> run api -> date time not the same perfectly?
    conn = trino.dbapi.connect(
        host="host.docker.internal",  
        port=8080,         
        user="admin",      
        catalog="datalake",        
    )

    cursor = conn.cursor()
    try:
        cursor.execute("""
        INSERT INTO datalake.raw.pollution_raw
        SELECT * FROM parquet.'datalake/landing_zone/pollution_2025-04-12.parquet'
        """)
        # AS SELECT * FROM datalake.raw.weather_raw WITH NO DATA
        # cursor.execute("""
        # INSERT INTO datalake.raw.weather_raw
        # SELECT * FROM datalake.landing_zone.temp_weather""")
        # cursor.execute("""
        # DROP TABLE datalake.landing_zone.temp_weather
        # """)
        rows = cursor.fetchall()
        for row in rows:
            print(row)
    except Exception as e:
        print(f" {e}")
    finally:
        cursor.close()
        conn.close()

    
   

    return 0

@test
def test_output(output, *args) -> None:
    """
    Template code for testing the output of the block.
    """
    assert output is not None, 'The output is undefined'
