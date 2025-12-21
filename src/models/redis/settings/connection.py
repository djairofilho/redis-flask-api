from redis import Redis
import os
from dotenv import load_dotenv

load_dotenv()

class RedisConnectionHandler:
    def __init__(self) -> None:
        self.__redis_conn = None

    def connect(self) -> Redis:
        redis_conn = Redis(
            host=os.getenv('REDIS_HOST'),
            port=int(os.getenv('REDIS_PORT')),
            decode_responses=True,
            username="default",
            password=os.getenv('REDIS_PASSWORD'),
        )
        self.__redis_conn = redis_conn
        return redis_conn
    
    def get_connection(self) -> Redis:
        return self.__redis_conn
