import os
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


def load_dotenv_value(file_path: str, key: str) -> str | None:
    env_file = Path(file_path)
    if not env_file.exists():
        return None

    for line in env_file.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        current_key, value = stripped.split("=", 1)
        if current_key.strip() == key:
            return value.strip().strip('"').strip("'")
    return None

DATABASE_URL = os.getenv("DATABASE_URL") or load_dotenv_value(Path(__file__).with_name(".env"), "DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is not set")


engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    connect_args={"ssl": 
                  {"ssl": True}}
)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()