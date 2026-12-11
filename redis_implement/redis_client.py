
import redis

# Create a connection to the Redis server
redis_client = redis.Redis(
    host="localhost",
    port=6379,
    db=0,
    decode_responses=True
)


# Function to check whether Redis is connected
def check_redis_connection():
    try:
        redis_client.ping()
        return True
    except redis.ConnectionError:
        return False
