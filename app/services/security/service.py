from app.services.security.otp import create_otp_verification , get_email_message , get_otp_key , handle_otp_attempt
from app.services.notification.service import send_email
from app.services.redis.cooldown import Cooldown
from app.services.redis.rate_limit import RateLimit
from app.services.redis.infrastructure import redis_client
from flask import session
from app.services.security.password import check_password_hash


def send_otp(email, ip, purpose):

    # Get OTP email message
    message = get_email_message(purpose)

    if message is None:
        print(message)
        return {
            "success": False,
            "reason": "message",
            "code": "MESSAGE_NOT_FOUND"
        }

    # Check cooldown
    cooldown = Cooldown(
        identifier=email,
        purpose=purpose,
        ttl=60
    )

    allowed, remaining = cooldown.check()

    if not allowed:
        print(allowed)
        return {
            "success": False,
            "reason": "cooldown",
            "code": "COOLDOWN_ACTIVE" ,
            "remaining" : remaining
        }

    # Create rate-limit object
    rate_limiter = RateLimit(
        email=email,
        ip=ip,
        purpose=f"otp:{purpose}",
        email_limit=5,
        ip_limit=15,
        limit_ttl=21600
    )

    # Reserve rate-limit slot
    allowed, result = rate_limiter.reserve()

    if not allowed:
        return {
            "success": False,
            "reason": result["reason"],
            "code": result["type"]
        }

    try:
        # Generate and store OTP
        otp = create_otp_verification(email, purpose)

        # Prepare email
        subject = message["subject"]
        body = message["body"].format(otp=otp)

        # Send email
        send_email(
            email,
            subject,
            body
        )

        # Start cooldown
        cooldown.set()

        # Commit successful rate-limit usage
        rate_limiter.commit()

        return {
            "success": True,
            "reason": None,
            "code": "OTP_SENT" ,
            "cooldown" : 60
        }

    except Exception as e:
        print(e)
        # Email/OTP process failed,
        # so release the reserved rate-limit slot.
        rate_limiter.release()

        return {
            "success": False,
            "reason": "error",
            "code": "EMAIL_NOT_SENT"
        }



def verify_otp(email, otp, purpose):

    verification_id = session.get("otp_verification_id")

    if not verification_id:
        return {
            "success": False,
            "code": "VERIFICATION_NOT_FOUND"
        }

    key = get_otp_key(
        purpose,
        verification_id
    )

    data = redis_client.hgetall(key)

    if not data:
        return {
            "success": False,
            "code": "OTP_EXPIRED"
        }

    if data["email"] != email:
        return {
            "success": False,
            "code": "WRONG_EMAIL"
        }

    if not check_password_hash(data["hash_otp"], otp):
        return handle_otp_attempt(key)

    # Save verified state first
    try:
        redis_client.set(
            f"{purpose}:process:email:{email}",
            "verified",
            ex=1800
        )

    except Exception:
        return {
            "success": False,
            "code": "VERIFICATION_SAVE_FAILED"
        }

    # Cleanup only after verified state was saved
    try:
        redis_client.delete(key)
        session.pop("otp_verification_id", None)

    except Exception:
        return {
            "success": False,
            "code": "VERIFICATION_CLEANUP_FAILED"
        }

    return {
        "success": True,
        "code": "OTP_VERIFIED"
    }