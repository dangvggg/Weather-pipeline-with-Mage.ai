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
        cursor.execute("
        CREATE TABLE datalake.landing_zone.tekkadan(
            id integer
        ) 
        WITH (
        location = 's3a://datalake/landing_zone/tekkadan_test'
        );
        ")   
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
