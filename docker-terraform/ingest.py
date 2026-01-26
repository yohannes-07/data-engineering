import pandas as pd
from sqlalchemy import create_engine
import os

url_data = "https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2025-11.parquet"
url_zones = "https://github.com/DataTalksClub/nyc-tlc-data/releases/download/misc/taxi_zone_lookup.csv"

if not os.path.exists("green_tripdata_2025-11.parquet"):
    os.system(f"wget {url_data} -O green_tripdata_2025-11.parquet")

if not os.path.exists("taxi_zone_lookup.csv"):
    os.system(f"wget {url_zones} -O taxi_zone_lookup.csv")


# I have used localhost:5433 because that is the port exposed to my WSL/Windows
engine = create_engine('postgresql://postgres:postgres@localhost:5433/ny_taxi')

print("Ingesting Trips...")
df = pd.read_parquet("green_tripdata_2025-11.parquet")
df.to_sql(name='green_taxi_trips', con=engine, if_exists='replace', index=False)

print("Ingesting Zones...")
df_zones = pd.read_csv("taxi_zone_lookup.csv")
df_zones.to_sql(name='zones', con=engine, if_exists='replace', index=False)

print("Done!")