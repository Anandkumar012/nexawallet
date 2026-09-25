import secrets
from app.services.redis.infrastructure import redis_client
from app.services.security.password import generate_password_hash, check_password_hash
from app.services.notification.messages import OTP
from app.utils.helper import generate_uuid
from flask import session

def generate_otp():
    return "".join(secrets.choice("0123456789") for _ in range(6))
  
def create_otp_verification(email, purpose):

    otp = generate_otp()
    
    verification_id = generate_uuid()
    session["otp_verification_id"] = verification_id

    hash_otp = generate_password_hash(otp)

    key = get_otp_key(purpose , verification_id)

    redis_client.hset(
        key,
        mapping={
            "email" : email ,
            "hash_otp": hash_otp,
            "attempts": 0
        }
    )

    redis_client.expire(key, 300)

    return otp


def get_email_message(purpose) :
  return OTP["email"].get(purpose)

def get_otp_key(purpose, verification_id):
    return f"otp:{purpose}:{verification_id}"
 

def get_send_otp_response(result):

    if result["success"]:
        return {
            "success": True,
            "message": OTP["success"]["sent"],
            "cooldown" : result["cooldown"]
        }

    code = result["code"]
    reason = result["reason"]

    if code == "QUOTA":

        if reason == "email":
            message = OTP["warning"]["email_quota_limit"]

        elif reason == "ip":
            message = OTP["warning"]["ip_quota_limit"]

        else:
            message = OTP["error"]["default"]

    elif code == "TEMPORARY":

        if reason == "email":
            message = OTP["warning"]["email_temporary_limit"]

        elif reason == "ip":
            message = OTP["warning"]["ip_temporary_limit"]

        else:
            message = OTP["error"]["default"]

    elif code == "COOLDOWN_ACTIVE":

        remaining = result["remaining"]

        if reason == "cooldown":
            message = OTP["warning"]["cooldown"].format(
                remaining=remaining
            )

        else:
            message = OTP["error"]["default"]

    elif code == "EMAIL_NOT_SENT":

        message = OTP["error"]["email_not_sent"]

    else:

        message = OTP["error"]["default"]

    return {
        "success": False,
        "message": message
    }


def _is_valid_otp_purpose(route, purpose):

    otp_purposes = {
        "public": [
            "account_creation",
            "forgot_password",
        ],

        "authenticated": [
            "change_tpin",
            "change_mpin",
            "change_email",
        ]
    }

    allowed_purposes = otp_purposes.get(route, [])

    return purpose in allowed_purposes
    
 
def validate_otp_request(data, route, action):

    email = data.get("email", "").strip().lower()
    purpose = data.get("purpose", "").strip().lower()

    if not email:
        return {
            "success": False,
            "message": OTP["error"]["email_required"]
        }

    if not purpose:
        return {
            "success": False,
            "message": OTP["error"]["purpose_required"]
        }

    if not _is_valid_otp_purpose(route, purpose):
        return {
            "success": False,
            "message": OTP["error"]["invalid_purpose"]
        }

    if action == "verify":

        otp = data.get("otp", "").strip()

        if not otp:
            return {
                "success": False,
                "message": OTP["error"]["otp_required"]
            }

        return {
            "success": True,
            "email": email,
            "purpose": purpose,
            "otp": otp
        }

    return {
        "success": True,
        "email": email,
        "purpose": purpose
    }
    

def handle_otp_attempt(key):

    attempts = redis_client.hincrby(
        key,
        "attempts",
        1
    )

    if attempts >= 5:
        redis_client.delete(key)

        return {
          "success": False,
          "code": "TOO_MANY_ATTEMPTS"
        }

    return {
    "success": False,
    "code": "INVALID_OTP",
    "attempts": attempts
    }
    

def get_verify_otp_response(result):

    if result["success"]:
        return {
            "success": True,
            "message": OTP["success"]["verified"]
        }

    code = result["code"]
    
    if code == "OTP_EXPIRED":
        message = OTP["error"]["expired"]

    elif code == "WRONG_EMAIL":
        message = OTP["error"]["not_requested"]

    elif code == "INVALID_OTP":
        attempts = result["attempts"]

        message = OTP["warning"]["invalid_attempt"].format(
            attempts=attempts
        )

    elif code == "TOO_MANY_ATTEMPTS":
        message = OTP["warning"]["too_many_attempts"]

    else:
        message = OTP["error"]["default"]

    return {
        "success": False,
        "message": message
    }