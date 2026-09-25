import smtplib
import os
from email.message import EmailMessage

def send_email(to_email, subject, body):
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()

    from_email = os.getenv("app_email")
    password = os.getenv("app_email_password")

    server.login(from_email, password)

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = from_email
    msg["To"] = to_email
    msg.set_content(body)

    server.send_message(msg)
    server.quit()

    return True