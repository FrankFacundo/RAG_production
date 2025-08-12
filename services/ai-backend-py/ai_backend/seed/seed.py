import os

from delete import reset_database
from fill import seed

BLACK_LISTED_ENVIRONMENTS = ["production", ""]


async def main():
    environment = os.getenv("ENVIRONMENT", "")
    if environment not in BLACK_LISTED_ENVIRONMENTS:
        print("Cleaning tables...")
        await reset_database()
        print("Done cleaning.")
        print("Seeding...")
        await seed()
        print(f"Done seeding for environment {environment}.")
        os._exit(0)
    else:
        print(f"Preventing seeding for environment {environment}.")


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())
