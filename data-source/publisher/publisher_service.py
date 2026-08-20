import pandas as pd
from sqlalchemy import text

from database import database
from config import config
from logger import logger


class PublisherService:

    def __init__(self):

        self.engine = database.get_engine()

        self.batch_size = config.publisher["batch_size"]

    def publish_next_batch(self):

        with self.engine.begin() as conn:

            # -------------------------------
            # Step 1 : Read Publisher State
            # -------------------------------

            result = conn.execute(
                text(
                    """
                    SELECT last_sent_id
                    FROM Publisher_State
                    WHERE id = 1
                    """
                )
            )

            last_sent_id = result.scalar()

            logger.info(f"Last Sent ID : {last_sent_id}")

            # -------------------------------
            # Step 2 : Read Next Batch
            # -------------------------------

            query = text(
                f"""
                SELECT TOP {self.batch_size} *
                FROM Historical_Data
                WHERE id > :last_sent_id
                ORDER BY id
                """
            )

            batch_df = pd.read_sql(
                query,
                conn,
                params={
                    "last_sent_id": last_sent_id
                }
            )

            if batch_df.empty:

                logger.info("No New Data Available.")

                return

            # -------------------------------
            # Step 3 : Add Batch ID
            # -------------------------------

            batch_number = (last_sent_id // self.batch_size) + 1

            batch_df.insert(
                0,
                "batch_id",
                batch_number
            )

            # -------------------------------
            # Step 4 : Publish
            # -------------------------------

            batch_df.to_sql(
                "Incoming_Batch",
                conn,
                if_exists="append",
                index=False,
                method="multi",
                chunksize=10000
            )

            # -------------------------------
            # Step 5 : Update Publisher State
            # -------------------------------

            new_last_sent_id = int(batch_df["id"].max())

            conn.execute(
                text(
                    """
                    UPDATE Publisher_State
                    SET

                        last_sent_id = :last_id,

                        last_publish_time = GETDATE()

                    WHERE id = 1
                    """
                ),
                {
                    "last_id": new_last_sent_id
                }
            )

            logger.info("=" * 60)

            logger.info(f"Batch Number : {batch_number}")

            logger.info(f"Rows Published : {len(batch_df)}")

            logger.info(f"Start ID : {batch_df['id'].min()}")

            logger.info(f"End ID : {batch_df['id'].max()}")

            logger.info("=" * 60)