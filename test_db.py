from sqlalchemy import create_engine

DATABASE_URL = "postgresql+psycopg2://postgres:sanan654@localhost:5432/summarizer_db"

try:
    engine = create_engine(DATABASE_URL)
    conn = engine.connect()
    print("✅ Connected to PostgreSQL!")
    conn.close()
except Exception as e:
    print("❌ Connection failed:")
    print(e)
