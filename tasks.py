from celery import Celery
from db import SessionLocal, Summary

from utils import chunk_text, cache_get, cache_set

from llm_client import summarize_text

app = Celery(
    "tasks",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)

@app.task
def summary_file(file_name:str, file_text:str):
    session = SessionLocal()
    chunks = chunk_text(file_text)
    all_summaries = []
    
    for idx, chunk in enumerate(chunks):
        cache_key = f"{file_name}:chunk:{idx}"
        summary = cache_get(cache_key)
        
        if not summary:
            summary = summarize_text(chunk)
            cache_set(cache_key, summary)
    
        db_entry= Summary(filename= file_name, chunk_index= idx, summary_text= summary)
        session.add(db_entry)
        all_summaries.append(summary)

    session.commit()
    session.close()
    return "\n".join(all_summaries)




