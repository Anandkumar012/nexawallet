ACCOUNT = {

    "email": {

        "account_created": {
            "subject": "🎉 ABC Bank — Account Created Successfully",

            "body": """Dear {name},

🎉 Congratulations!

Your ABC Bank account has been created successfully.

📋 Account Details

• 👤 Customer ID: {customer_id}
• 🏦 Account Number: {account_number}
• 🔑 Temporary Password: {password}

🔐 Login Information

You can use the above credentials to log in to your ABC Bank account.

⚠️ Important Security Information

• 🔒 Keep your Customer ID and password confidential.
• 🚫 Never share your login credentials with anyone.
• 🔄 After your first login, please change your temporary password.
• 🔢 Set your Transaction PIN before making any transactions.

💙 Thank you for choosing ABC Bank.
We are pleased to have you with us.

Regards,
🏦 ABC Bank"""
        },


        "duplicate_account": {
            "subject": "🎉 Your Additional ABC Bank Account Has Been Created",

            "body": """Dear {name},

🎉 Congratulations!

Your new ABC Bank account has been created successfully.

🔗 Your new account has been linked to your existing ABC Bank customer profile.

📋 Account Details

• 👤 Customer ID: {customer_id}
• 🏦 Account Number: {account_number}

🔐 Important Information

• 🔑 Your existing login credentials remain unchanged.
• ✅ You do not need a new password for this account.
• 🔒 Keep your Customer ID and login credentials confidential.
• 🔢 Your Transaction PIN should be set before making transactions.

💙 Thank you for banking with ABC Bank.

Regards,
🏦 ABC Bank"""
        }
    },


    "error": {

        "email_not_verified": (
            "⚠️ Email Verification Required\n\n"
            "The email address you entered does not verified. "
            "Please verify this email address and try again."
        ),

        "kyc_document_number_mismatch": (
            "⚠️ KYC Document Verification Failed\n\n"
            "We found an existing account matching your details, but the "
            "KYC document number provided does not match our records.\n\n"
            "💡 Tip:\n"
            "Please enter the KYC document number previously linked to your "
            "account. If you don't remember it, check the Profile section "
            "of your existing account.\n\n"
            "🔄 Alternatively, you may use a different KYC document."
        ),

        "kyc_document_already_used": (
            "🚫 KYC Document Already Linked\n\n"
            "This KYC document is already linked to another customer.\n\n"
            "💡 Tip:\n"
            "Please use a different KYC document. Make sure the document "
            "you provide belongs to you and is not already linked to "
            "another customer account."
        ),

        "processing_failed": (
            "⚠️ We Couldn't Process Your Request\n\n"
            "We were unable to process your request due to a temporary "
            "server error.\n\n"
            "🔄 Please try again after a moment."
        )
    },


    "warning" : {

        "email_rate_limit": (
            "🚦 Too Many Account Creation Attempts\n\n"
            "Too many account creation attempts were made using this email.\n\n"
            "🕐 Please try again in a moment."
        ),

        "ip_rate_limit": (
            "🚦 Too Many Account Creation Attempts\n\n"
            "Too many account creation attempts were made from this network.\n\n"
            "🕐 Please try again in a moment."
        ),

        "email_daily_limit": (
            "⚠️ Daily Limit Reached\n\n"
            "The daily account creation limit for this email has been reached.\n\n"
            "🕐 Please try again after 24 hours."
        ),

        "ip_daily_limit": (
            "⚠️ Daily Limit Reached\n\n"
            "The daily account creation limit for this network has been reached.\n\n"
            "🕐 Please try again after 24 hours."
        ),

        "creation_in_progress": (
            "⏳ Account Creation Already in Progress\n\n"
            "An account creation request is already in progress.\n\n"
            "🔄 Please try again in a moment."
        ),

        "maximum_account_limit": (
            "⚠️ Account Limit Reached\n\n"
            "This email has already reached the maximum account limit."
        )
    },


    "success": {

        "created": (
            "🎉 Account Created Successfully!\n\n"
            "Your ABC Bank account has been created successfully.\n\n"
            "📧 Your login details have been sent to your registered email "
            "address.\n\n"
            "📬 Please check your email for your login credentials.\n"
            "🔐 Keep your credentials confidential and do not share them "
            "with anyone."
        )
    }
}


OTP = {
    "email": {
        "account_creation": {
            "subject": "🔐 ABC Bank — Email Verification OTP",

            "body": """
<div style="font-family: Arial, sans-serif; line-height: 1.6;">

    <p>Dear Customer,</p>

    <h2>🔐 Account Creation — Email Verification</h2>

    <p>
        We received a request to create an ABC Bank account
        using this email address.
    </p>

    <p>Your One-Time Password (OTP) is:</p>

    <div style="
        margin: 20px 0;
        padding: 15px;
        text-align: center;
        font-size: 28px;
        font-weight: bold;
        letter-spacing: 6px;
        border: 1px solid #ddd;
    ">
        {otp}
    </div>

    <p>⏱️ This OTP is valid for <strong>5 minutes</strong>.</p>

    <h3>⚠️ Security Notice</h3>

    <ul>
        <li>🔒 Never share this OTP with anyone.</li>
        <li>🚫 ABC Bank will never ask you to disclose your OTP.</li>
        <li>🛡️ If you did not request this account creation, please ignore this email.</li>
    </ul>

    <p>
        Once verified, you can continue with your account creation process.
    </p>

    <p>
        Thank you for choosing ABC Bank.
    </p>

    <p>
        Regards,<br>
        🏦 <strong>ABC Bank</strong>
    </p>

</div>
"""
        },

        "forgot_password": {
            "subject": "🔐 ABC Bank — PASSWORD Recovery OTP",

            "body": """Dear Customer,

🔐 Password Recovery Request

We received a request to recover your ABC Bank password.

Your One-Time Password (OTP) is:

━━━━━━━━━━━━━━━━━━━━
        {otp}
━━━━━━━━━━━━━━━━━━━━

⏱️ This OTP is valid for 5 minute.

⚠️ Security Notice

• 🔒 Never share this OTP with anyone.
• 🚫 ABC Bank will never ask you to disclose your OTP.
• 🛡️ If you did not request Password recovery, please ignore this email.

After successful verification, you can continue with the Password recovery process.

Thank you for choosing ABC Bank.

Regards,
🏦 ABC Bank
"""
        },

        "change_tpin": {
            "subject": "🔐 ABC Bank — TPIN Change Verification OTP",

            "body": """Dear Customer,

🔐 TPIN Change Request

We received a request to change your ABC Bank TPIN.

Your One-Time Password (OTP) is:

━━━━━━━━━━━━━━━━━━━━
        {otp}
━━━━━━━━━━━━━━━━━━━━

⏱️ This OTP is valid for 5 minute.

⚠️ Security Notice

• 🔒 Never share this OTP with anyone.
• 🚫 ABC Bank will never ask you to disclose your OTP.
• 🛡️ If you did not request a TPIN change, please ignore this email.

After successful verification, you can continue with the TPIN change process.

Thank you for choosing ABC Bank.

Regards,
🏦 ABC Bank
"""
        }
    } ,

    
    "warning": {

        "email_temporary_limit": (
            "An OTP request for this email is already in progress. "
            "Please wait a moment and try again."
        ),

        "ip_temporary_limit": (
            "Too many OTP requests are currently in progress. "
            "Please wait a moment and try again."
        ),

        "email_quota_limit": (
            "You have reached the OTP request limit for this email. "
            "Please try again after the limit resets."
        ),

        "ip_quota_limit": (
            "You have reached the OTP request limit for this network. "
            "Please try again after the limit resets."
        ),

        "cooldown": (
            "Please wait {remaining} seconds before requesting another OTP."
        ) ,
        
        "invalid_attempt": (
            "❌ Invalid OTP\n"
            "The OTP you entered is incorrect. "
            "Please check the OTP and try again. Attempt {attempts}/5."
        ),
        
         "too_many_attempts": (
            "🚫 Too Many Attempts\n"
            "Too many incorrect OTP attempts have been made.\n"
            "🕐 Please request a new OTP."
        ),
    },


    "error": {

        "expired": (
            "⏰ OTP Expired\n"
            "This OTP has expired. "
            "Please request a new OTP to continue."
        ),

        "not_requested": (
            "⚠️ OTP Not Requested\n"
            "Please request an OTP before attempting to verify your email."
        ),

        "invalid_purpose": (
            "⚠️ Invalid OTP Purpose\n"
            "The requested OTP purpose is invalid."
        ),

        "email_required": (
            "⚠️ Email Required\n"
            "Please provide an email address to request an OTP."
        ),

        "purpose_required": (
            "⚠️ OTP Purpose Required\n"
            "Please provide the OTP purpose to continue."
        ),

        "email_not_sent": (
            "❌ OTP Not Sent\n"
            "We could not send the OTP to your email. "
            "Please try again later."
        ) ,
        
        "default" : (
            "Something went wrong on our server.\n"
            "Please try again later."
        )
    },



    "success": {

        "sent": (
            "📧 OTP Sent Successfully\n\n"
            "A verification OTP has been sent to your registered email address."
        ),

        "verified": (
            "✅ Email Verified Successfully\n\n"
            "Your email address has been verified successfully."
        )
    }
}

TRANSFER = {

    "email": {
        # Transfer related emails will go here
    },


    "error": {

        "invalid_amount": "Please enter a valid transfer amount.",

        "insufficient_balance": "Insufficient balance.",

        "self_transfer": (
            "You cannot transfer money to your own account."
        ),

        "beneficiary_not_found": "Beneficiary could not be found."
    },


    "success": {

        "completed": "Money transferred successfully."
    }
}


BENEFICIARY = {

    "email": {
        # Beneficiary related emails will go here
    },


    "error": {

        "not_found": "Beneficiary could not be found.",

        "already_exists": "This beneficiary already exists.",

        "cannot_add_self": (
            "You cannot add your own account as a beneficiary."
        )
    },


    "success": {

        "added": "Beneficiary added successfully.",

        "removed": "Beneficiary removed successfully."
    }
}


DEPOSIT = {

    "email": {
        # Deposit related emails will go here
    },


    "error": {

        "invalid_amount": "Please enter a valid deposit amount.",

        "limit_exceeded": "The deposit amount exceeds the allowed limit."
    },


    "success": {

        "completed": "Deposit completed successfully."
    }
}


WITHDRAW = {

    "email": {
        # Withdrawal related emails will go here
    },


    "error": {

        "invalid_amount": "Please enter a valid withdrawal amount.",

        "insufficient_balance": "Insufficient balance.",

        "limit_exceeded": "The withdrawal amount exceeds the allowed limit."
    },


    "success": {

        "completed": "Withdrawal completed successfully."
    }
}    