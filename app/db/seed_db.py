# app/db/seed_db.py
import json
import os
import time
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from models import ItemModel

# ---- guardrail ----
if os.getenv("SEED_TEST_DATA", "false").lower() != "true":
    print("ℹ️ SEED_TEST_DATA not enabled, skipping seeding.")
    exit(0)

DB_HOST = os.getenv("DB_HOST", "localhost")
DATABASE_URL = f"postgresql://fastapi:fastapi@{DB_HOST}:5432/fastapidb"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

# give postgres a moment
time.sleep(3)

def seed():
    session = SessionLocal()

    with open("db/seed_items.json") as f:
        items = json.load(f)

    for item in items:
        exists = session.query(ItemModel).filter_by(id=item["id"]).first()
        if exists:
            continue

        session.add(
            ItemModel(
                id=item["id"],
                name=item["name"],
                description=item["description"]
            )
        )

    session.commit()
    session.close()
    print("✅ Test data seeded")

if __name__ == "__main__":
    seed()
