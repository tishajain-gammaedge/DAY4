
from fastapi import FastAPI, HTTPException
from redis_client import redis_client

# Create the FastAPI application
app = FastAPI()


# 1. Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to our Redis + FastAPI project!"
    }


# 2. Check Redis connection
@app.get("/redis/health")
def redis_health():
    try:
        redis_client.ping()

        return {
            "status": "connected",
            "message": "Redis is working properly!"
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Redis connection failed"
        )


# 3. Store data in Redis
@app.post("/cache/{key}")
def create_cache(key: str, value: str):
    redis_client.set(key, value)

    return {
        "message": "Data stored successfully!",
        "key": key,
        "value": value
    }


# 4. Retrieve data from Redis
@app.get("/cache/{key}")
def get_cache(key: str):
    value = redis_client.get(key)

    if value is None:
        raise HTTPException(
            status_code=404,
            detail="Key not found in Redis"
        )

    return {
        "key": key,
        "value": value
    }


# 5. Delete data from Redis
@app.delete("/cache/{key}")
def delete_cache(key: str):
    deleted = redis_client.delete(key)

    if deleted == 0:
        raise HTTPException(
            status_code=404,
            detail="Key not found in Redis"
        )

    return {
        "message": "Key deleted successfully!",
        "key": key
    }
