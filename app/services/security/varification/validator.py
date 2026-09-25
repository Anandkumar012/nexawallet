from app.services.redis.infrastructure import redis_client


class EmailVerification:
    def __init__(self, purpose, email):
        email = email.strip().lower()
        self.key = f"{purpose}:process:email:{email}"

    def is_verified(self):
        verified_status = redis_client.get(self.key)

        if verified_status is None:
            return False, "EMAIL_NOT_VERIFIED"

        return True, "EMAIL_VERIFIED"

    def delete(self):
        redis_client.delete(self.key)