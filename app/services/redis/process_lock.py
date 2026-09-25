import secrets

from app.services.redis.infrastructure import redis_client


class RedisLock:

    def __init__(self, purpose, identifier, ttl=60):

        self.purpose = purpose
        self.identifier = str(identifier).strip()
        self.ttl = ttl

        self.key = (
            f"{self.purpose}:lock:{self.identifier}"
        )

        self.token = None

    def acquire(self):

        self.token = secrets.token_hex(16)

        acquired = redis_client.set(
            self.key,
            self.token,
            nx=True,
            ex=self.ttl
        )

        if not acquired:
            self.token = None
            return False

        return True

    def release(self):

        if self.token is None:
            return False

        script = """
        local current_token = redis.call(
            "GET",
            KEYS[1]
        )

        if current_token == ARGV[1] then
            redis.call(
                "DEL",
                KEYS[1]
            )
            return 1
        end

        return 0
        """

        result = redis_client.eval(
            script,
            1,
            self.key,
            self.token
        )

        if int(result) == 1:
            self.token = None
            return True

        self.token = None
        return False