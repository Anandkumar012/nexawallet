import secrets
from werkzeug.security import generate_password_hash, check_password_hash

    
def generate_password():
    chars = "ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz23456789@#$&*%^!"
    return "".join(secrets.choice(chars) for _ in range(10))


def password_hash(password):
    return generate_password_hash(password)

def verify_password(password, password_hash):
    return check_password_hash(password_hash, password)
