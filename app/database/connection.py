
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL


from sqlalchemy.orm import sessionmaker

# Load environment variables from .env
load_dotenv()

# Build the database URL safely
database_url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("AIVEN_USER"),
    password=os.getenv("AIVEN_PASSWORD"),
    host=os.getenv("AIVEN_HOST"),
    port=int(os.getenv("AIVEN_PORT")),
    database=os.getenv("AIVEN_DATABASE"),
    query={
        "sslmode": os.getenv("AIVEN_SSLMODE", "require")
    }
)

# Create SQLAlchemy engine
engine = create_engine(
    database_url,
    pool_pre_ping=True
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)
def test_connection():
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            print("Database connection successful!")
            print("Query result:", result.scalar())

    except Exception as error:
        print("Database connection failed!")
        print("Error:", error)
        raise
