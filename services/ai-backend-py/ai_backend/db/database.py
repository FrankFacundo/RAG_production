import os

from sqlalchemy import MetaData, Table, create_engine, inspect


class Database:
    DATABASE_TYPE = os.getenv("AI__PG_DATABASE_TYPE")
    USERNAME = os.getenv("VA__PG_USERNAME")
    PASSWORD = os.getenv("VA__PG_PASSWORD")
    HOST = os.getenv("VA__PG_HOST")
    PORT = os.getenv("VA__PG_PORT")
    DATABASE_NAME = os.getenv("VA__PG_DATABASE_NAME")
    TABLE_USERS = os.getenv("VA__PG_TABLE_USERS")
    TABLE_CONVERSATION = os.getenv("VA__PG_TABLE_CONVERSATION")
    TABLE_MESSAGE = os.getenv("VA__PG_TABLE_MESSAGE")

    def __init__(self) -> None:
        self.con_addr = (
            f"{Database.DATABASE_TYPE}"
            f"://{Database.USERNAME}:{Database.PASSWORD}"
            f"@{Database.HOST}:{Database.PORT}"
            f"/{Database.DATABASE_NAME}"
        )
        self.engine = create_engine(self.con_addr)
        self.connection = self.engine.connect()
        self.metadata = MetaData()

    def get_tables(self):
        insp = inspect(self.engine)
        return insp.get_table_names()

    def select_all(self, table_name: str):
        table = Table(
            table_name, self.metadata, entend_existing=True, autoload_with=self.engine
        )

        select_query = table.select()
        print("select_query: \n***\n", select_query, "\n***\n")

        results = self.connection.execute(select_query)
        return results

    def get_columns(self, table: Table):
        return list(table.columns)

    def insert(self, table_name: str, values: dict):
        table = Table(
            table_name, self.metadata, extend_existing=True, autoload_with=self.engine
        )
        insert_query = table.insert().values(**values)
        print("insert_query: \n***\n", insert_query, "\n***\n")

        self.connection.execute(insert_query)
        return True

    def __del__(self):
        self.connection.close()
