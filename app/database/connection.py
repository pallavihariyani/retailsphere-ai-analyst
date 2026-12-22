
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

from sqlalchemy.engine import make_url

if DATABASE_URL:
    parsed_url = make_url(DATABASE_URL)

    print("DATABASE URL CHECK")
    print("Username:", parsed_url.username)
    print("Host:", repr(parsed_url.host))
    print("Database:", parsed_url.database)
    print("Password present:", bool(parsed_url.password))

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is missing from .env")

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

def test_connection():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))

        print("Database connected successfully!")
        print("Test result:", result.scalar())


if __name__ == "__main__":
    test_connection()
