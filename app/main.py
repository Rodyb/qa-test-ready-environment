# app/main.py
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
import os
import time
import psycopg2

from models import Base, ItemModel

DEFAULT_HOST = os.getenv("DB_HOST", "localhost")
DATABASE_URL = f"postgresql://fastapi:fastapi@{DEFAULT_HOST}:5432/fastapidb"

# --- WAIT FOR POSTGRES ---
def wait_for_postgres():
    while True:
        try:
            conn = psycopg2.connect(
                dbname="fastapidb",
                user="fastapi",
                password="fastapi",
                host=DEFAULT_HOST
            )
            conn.close()
            print(f"✅ PostgreSQL at {DEFAULT_HOST} is ready.")
            break
        except Exception:
            print(f"⏳ Waiting for PostgreSQL at {DEFAULT_HOST}...")
            time.sleep(2)

if os.getenv("WAIT_FOR_DB", "false").lower() == "true":
    wait_for_postgres()

engine = create_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

print("🔧 Creating tables (if not exist)...")
Base.metadata.create_all(bind=engine)
print("✅ Table check complete.")

app = FastAPI()

class Item(BaseModel):
    name: str
    description: str = ""

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/items")
def create_item(item: Item, db: Session = Depends(get_db)):
    db_item = ItemModel(name=item.name, description=item.description)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

@app.get("/items/{item_id}")
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(ItemModel).filter(ItemModel.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item
