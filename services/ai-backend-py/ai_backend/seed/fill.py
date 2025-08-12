import os

import yaml
from ai_backend.db.db import get_db_session
from ai_backend.models.models import Conversation, Message, User

project_blacklist_fields = ["dataset", "roles"]
dataset_blacklist_fields = ["assets", "authors"]

tables = [
    {
        "path": "01-users.yml",
        "model": User,
        "useKeyAsId": True,
    },
    {
        "path": "02-conversations.yml",
        "model": Conversation,
        "useKeyAsId": True,
    },
    {
        "path": "03-messages.yml",
        "model": Message,
        "useKeyAsId": True,
    },
]


def read_config(seed_file_name):
    try:
        seed_path = os.path.join(
            os.path.dirname(__file__), f"./config/{seed_file_name}"
        )
        with open(seed_path, "r") as file:
            seed_config = yaml.safe_load(file)
        return seed_config
    except Exception as error:
        print(f"Error reading file {seed_file_name}. Stopping seed.")
        raise error


async def fill_table(table, config, use_key_as_id=True):
    print(f"Filling table {table} with configuration:")
    print(config)
    rows_to_create = [
        table(**({"id": key} if use_key_as_id else {}), **value)
        for key, value in config.items()
    ]

    async_session = get_db_session()
    async with async_session() as session:
        async with session.begin():
            session.add_all(rows_to_create)
            await session.commit()


async def read_and_fill_table(table, seed_file_name, use_key_as_id=True):
    print(f"Seeding file {seed_file_name}")
    config = read_config(seed_file_name)
    await fill_table(table, config, use_key_as_id)


async def seed():
    for table in tables:
        await read_and_fill_table(table["model"], table["path"], table["useKeyAsId"])
