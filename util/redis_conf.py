from dotenv import load_dotenv
import os
import redis.asyncio as redis

load_dotenv()

redis_host = os.environ["REDIS_HOST"]
redis_port = int(os.environ["REDIS_PORT"])
redis_user = os.environ["REDIS_USER"]
redis_pswd = os.environ["REDIS_PSWD"]

def get_redis() -> redis.Redis:
    return redis.Redis(
        host=redis_host,
        port=redis_port,
        username=redis_user,
        password=redis_pswd,
        decode_responses=True
    )

    