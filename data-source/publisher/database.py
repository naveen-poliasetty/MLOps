from sqlalchemy import create_engine
from sqlalchemy.engine import Engine

from config import config
class Database:

    def __init__(self):

        db = config.database

        connection_string = (

            f"mssql+pyodbc://"
            f"{db['username']}:{db['password']}"
            f"@{db['host']}:{db['port']}"
            f"/{db['database']}"
            f"?driver={db['driver'].replace(' ', '+')}"
            f"&TrustServerCertificate=yes"

        )

        self.engine = create_engine(
            connection_string,
            fast_executemany=True,
            pool_pre_ping=True
        )

    def get_engine(self) -> Engine:
        return self.engine


database = Database()