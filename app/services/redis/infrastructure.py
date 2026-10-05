import json
import logging
import os
import ssl
import redis
from redis.exceptions import RedisError


logger = logging.getLogger(__name__)


# ---------------------------------------------------------
# Redis Configuration
# ---------------------------------------------------------

REDIS_HOST = os.getenv("REDIS_HOST", "127.0.0.1")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))
REDIS_PASSWORD = os.getenv("REDIS_PASSWORD")

REDIS_CONNECT_TIMEOUT = float(
    os.getenv("REDIS_CONNECT_TIMEOUT", "5")
)

REDIS_SOCKET_TIMEOUT = float(
    os.getenv("REDIS_SOCKET_TIMEOUT", "5")
)

REDIS_SSL = False if REDIS_HOST in ("127.0.0.1" , "localhost") else bool(REDIS_PASSWORD)


# ---------------------------------------------------------
# Redis Client
# ---------------------------------------------------------
try:
    redis_client = redis.Redis(
        host=REDIS_HOST,
        port=REDIS_PORT,
        password=REDIS_PASSWORD,
        decode_responses=True,
        ssl=REDIS_SSL,
        ssl_cert_reqs=ssl.CERT_NONE if REDIS_SSL else ssl.CERT_REQUIRED,
        socket_connect_timeout=REDIS_CONNECT_TIMEOUT,
        socket_timeout=REDIS_SOCKET_TIMEOUT,
        health_check_interval=30,
    )
    # Connection verify karne ke liye quick ping test
    redis_client.ping()
    logger.info("Successfully connected to Redis.")

except (RedisError, Exception) as e:
    logger.error(f"Redis initialization failed: {e}")
    redis_client = None



# ---------------------------------------------------------
# Set Data
# ---------------------------------------------------------

def set_data(key, value, ex=None):
    """
    Store JSON-serializable data in Redis.
    """

    if not key:
        return False

    if ex is not None:
        if not isinstance(ex, int) or ex <= 0:
            return False

    try:
        serialized_value = json.dumps(
            value,
            separators=(",", ":")
        )

        return bool(
            redis_client.set(
                name=key,
                value=serialized_value,
                ex=ex
            )
        )

    except (TypeError, ValueError):
        logger.exception(
            "Failed to serialize Redis value for key: %s",
            key
        )
        return False

    except RedisError:
        logger.exception(
            "Redis SET operation failed for key: %s",
            key
        )
        return False


# ---------------------------------------------------------
# Get Data
# ---------------------------------------------------------

def get_data(key):
    """
    Retrieve JSON data from Redis.
    """

    if not key:
        return None

    try:
        value = redis_client.get(key)

        if value is None:
            return None

        return json.loads(value)

    except json.JSONDecodeError:
        logger.exception(
            "Invalid JSON stored in Redis for key: %s",
            key
        )
        return None

    except RedisError:
        logger.exception(
            "Redis GET operation failed for key: %s",
            key
        )
        return None