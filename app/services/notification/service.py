import os
from mailjet_rest import Client


mailjet = Client(
    auth=(
        os.getenv("MJ_API_KEY"),
        os.getenv("MJ_SECRET_KEY")
    ),
    version="v3.1"
)



def send_email(to_email, subject, html):
    data = {
        "Messages": [
            {
                "From": {
                    "Email": os.getenv("MJ_EMAIL"),
                    "Name": "ABC Bank"
                },
                "To": [
                    {
                        "Email": to_email
                    }
                ],
                "Subject": subject,
                "HTMLPart": html
            }
        ]
    }

    return mailjet.send.create(data=data)