from app.services.redis.infrastructure import redis_client


class Cooldown:

    def __init__(self, identifier, purpose, ttl=60):
        self.identifier = str(identifier).strip().lower()
        self.purpose = purpose
        self.ttl = ttl
        self.key = f"cooldown:{self.purpose}:{self.identifier}"

    def check(self):
        remaining = redis_client.ttl(self.key)

        if remaining > 0:
            return False, remaining

        return True, None

    def set(self):
        redis_client.set(
            self.key,
            "cooldown",
            ex=self.ttl
        )

        return True