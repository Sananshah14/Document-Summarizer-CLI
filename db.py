import os
from sqlalchemy import create_engine, Column, Integer, String, Text
from sqlalchemy.orm import declarative_base, sessionmaker
from dotenv import load_dotenv
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base= declarative_base()

class Summary(Base):
    __tablename__ = "summaries"
    id= Column(Integer, primary_key=True,autoincrement=True)
    filename = Column(String,nullable=False)
    chunk_index = Column(Integer,nullable=False)
    summary_text = Column(Text, nullable=False)
    
def init_db():
    Base.metadata.create_all(engine)