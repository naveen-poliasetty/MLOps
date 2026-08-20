from pathlib import Path

import pandas as pd
from tqdm import tqdm

from publisher.database import database
from publisher.config import config
from publisher.logger import logger

engine = database.get_engine()

chunk_size = config.loader["chunk_size"]

url = "https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-01.parquet"
chunks = pd.read_parquet(url, chunksize=chunk_size)


total_inserted = 0
with engine.begin() as conn:
    for chunk in chunks:
        chunk.to_sql(
            name="Historical_Data",
            con=conn,
            if_exists="append",
            index=False,
            method="multi",
            chunksize=chunk_size
        )
        total_inserted += len(chunk)

logger.info(
    f"Inserted {total_inserted} rows."
)