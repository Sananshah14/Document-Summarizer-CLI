import redis
redis_client = redis.Redis(host="localhost",port=6379,db=0)

def cache_get(key:str):
    value = redis_client.get(key)
    return value.decode("utf-8") if value else None

def cache_set(key: str, value: str):
    redis_client.set(key, value)
    
def chunk_text(text:str,chunk_size=5000):
        chunks= []
        start =0
        while start < len(text):
            chunks.append(text[start:start + chunk_size])
            start += chunk_size
        
        return chunks
        