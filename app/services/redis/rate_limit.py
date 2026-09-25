import time
import uuid

from app.services.redis.infrastructure import redis_client


class RateLimit:

    RESERVATION_TTL = 30

    def __init__(
        self,
        email,
        ip,
        purpose,
        email_limit,
        ip_limit,
        limit_ttl
    ):
        self.email = email.lower().strip()
        self.ip = str(ip).strip()
        self.purpose = purpose

        self.email_limit = email_limit
        self.ip_limit = ip_limit
        self.limit_ttl = limit_ttl

        self.reservation_id = None

        # Object create hote hi keys ek baar bana do.
        self._keys()

    def _keys(self):
        self.email_key = (
            f"{self.purpose}:email:{self.email}"
        )

        self.ip_key = (
            f"{self.purpose}:ip:{self.ip}"
        )

        self.email_reserved_key = (
            f"{self.purpose}:reserved:email:{self.email}"
        )

        self.ip_reserved_key = (
            f"{self.purpose}:reserved:ip:{self.ip}"
        )

    def reserve(self):
        self.reservation_id = str(uuid.uuid4())
        current_time = time.time()

        script = """
        local current_time = tonumber(ARGV[1])
        local email_limit = tonumber(ARGV[2])
        local ip_limit = tonumber(ARGV[3])
        local reservation_ttl = tonumber(ARGV[4])
        local reservation_id = ARGV[5]

        -- Expired email reservations remove karo
        redis.call(
            "ZREMRANGEBYSCORE",
            KEYS[3],
            "-inf",
            current_time
        )

        -- Expired IP reservations remove karo
        redis.call(
            "ZREMRANGEBYSCORE",
            KEYS[4],
            "-inf",
            current_time
        )

        -- Successful request counts
        local email_count = tonumber(
            redis.call("GET", KEYS[1]) or "0"
        )

        local ip_count = tonumber(
            redis.call("GET", KEYS[2]) or "0"
        )
        
         -- Actual quota check

        if email_count >= email_limit then
            return {0, "email", "QUOTA"}
        end

        if ip_count >= ip_limit then
            return {0, "ip", "QUOTA"}
        end

        -- Active reservations
        local email_reserved = redis.call(
            "ZCARD",
            KEYS[3]
        )

        local ip_reserved = redis.call(
            "ZCARD",
            KEYS[4]
        )

        -- Email limit check
        if email_count + email_reserved >= email_limit then
            return {0, "email", "TEMPORARY"}
        end

        -- IP limit check
        if ip_count + ip_reserved >= ip_limit then
            return {0, "ip", "TEMPORARY"}
        end

        -- Reservation create karo
        local expiry_time = current_time + reservation_ttl

        redis.call(
            "ZADD",
            KEYS[3],
            expiry_time,
            reservation_id
        )

        redis.call(
            "ZADD",
            KEYS[4],
            expiry_time,
            reservation_id
        )

        return {1, reservation_id, "RESERVED"}
        """

        result = redis_client.eval(
            script,
            4,
            self.email_key,
            self.ip_key,
            self.email_reserved_key,
            self.ip_reserved_key,
            current_time,
            self.email_limit,
            self.ip_limit,
            self.RESERVATION_TTL,
            self.reservation_id
        )

        if int(result[0]) == 1:
            return True, self.reservation_id

        self.reservation_id = None

        return False, {
            "reason": result[1],
            "type": result[2]
        }

    def commit(self):
        if self.reservation_id is None:
            return False

        current_time = time.time()

        script = """
        local current_time = tonumber(ARGV[1])
        local reservation_id = ARGV[2]
        local limit_ttl = tonumber(ARGV[3])

        -- Email reservation ki expiry check
        local email_expiry = redis.call(
            "ZSCORE",
            KEYS[3],
            reservation_id
        )

        -- IP reservation ki expiry check
        local ip_expiry = redis.call(
            "ZSCORE",
            KEYS[4],
            reservation_id
        )

        -- Reservation dono jagah honi chahiye
        if not email_expiry or not ip_expiry then
            return 0
        end

        -- Reservation expire ho chuki hai
        if tonumber(email_expiry) <= current_time
           or tonumber(ip_expiry) <= current_time then

            redis.call(
                "ZREM",
                KEYS[3],
                reservation_id
            )

            redis.call(
                "ZREM",
                KEYS[4],
                reservation_id
            )

            return 0
        end

        -- Reservation remove karo
        redis.call(
            "ZREM",
            KEYS[3],
            reservation_id
        )

        redis.call(
            "ZREM",
            KEYS[4],
            reservation_id
        )

        -- Successful request count increase karo
        local email_count = redis.call(
            "INCR",
            KEYS[1]
        )

        local ip_count = redis.call(
            "INCR",
            KEYS[2]
        )

        -- First successful request par TTL lagao
        if email_count == 1 then
            redis.call(
                "EXPIRE",
                KEYS[1],
                limit_ttl
            )
        end

        if ip_count == 1 then
            redis.call(
                "EXPIRE",
                KEYS[2],
                limit_ttl
            )
        end

        return 1
        """

        result = redis_client.eval(
            script,
            4,
            self.email_key,
            self.ip_key,
            self.email_reserved_key,
            self.ip_reserved_key,
            current_time,
            self.reservation_id,
            self.limit_ttl
        )

        success = int(result) == 1

        # Commit ho gaya ya reservation expire ho gayi,
        # dono cases mein current reservation khatam.
        self.reservation_id = None

        return success

    def release(self):
        if self.reservation_id is None:
            return False

        script = """
        local reservation_id = ARGV[1]

        local removed_email = redis.call(
            "ZREM",
            KEYS[1],
            reservation_id
        )

        local removed_ip = redis.call(
            "ZREM",
            KEYS[2],
            reservation_id
        )

        if removed_email == 1 or removed_ip == 1 then
            return 1
        end

        return 0
        """

        result = redis_client.eval(
            script,
            2,
            self.email_reserved_key,
            self.ip_reserved_key,
            self.reservation_id
        )

        success = int(result) == 1

        self.reservation_id = None

        return success