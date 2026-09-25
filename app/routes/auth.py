from flask import (
    Blueprint,
    request,
    url_for,
    session,
    render_template,
    jsonify,
)

from app.services.account.service import (
    register,
    max_account_limit,
)

from app.services.forms.service import (
    CreateAccountForm,
    LoginForm,
)

from app.models import Customer

from app.services.notification.messages import ACCOUNT, OTP

from app.utils.helper import (
    format_form_errors,
    json_response,
)

from app.services.notification.service import send_email

from app.services.security.otp import (
    validate_otp_request,
    get_send_otp_response,
    get_verify_otp_response,
)
from app.services.security.service import send_otp , verify_otp
from app.services.redis.rate_limit import RateLimit
from app.services.redis.process_lock import RedisLock
from app.services.security.varification.validator import EmailVerification
# ============================================================
# ================ Authentication =====================

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/create_account", methods=["GET", "POST"])
def create_account():
    form = CreateAccountForm()

    if request.method == "GET":
        return render_template(
            "auth/create_account.html",
            form=form
        )

    if form.validate_on_submit():

        email = form.email.data.strip().lower()
        ip = request.remote_addr

        account_warning = ACCOUNT["warning"]
        account_email = ACCOUNT["email"]
        account_error = ACCOUNT["error"]
        account_success = ACCOUNT["success"]

        rate_limiter = RateLimit(
            email=email,
            ip=ip,
            purpose="account_creation",
            email_limit=5,
            ip_limit=15,
            limit_ttl=86400,
        )

        allowed, reservation = rate_limiter.reserve()

        # Reservation create nahi hui
        if not allowed:

            if reservation["reason"] == "email":

                if reservation["type"] == "TEMPORARY":
                    return json_response(
                        success=False,
                        category="warning",
                        msg=account_warning["email_rate_limit"],
                        url=None
                    )

                return json_response(
                    success=False,
                    category="warning",
                    msg=account_warning["email_daily_limit"],
                    url=url_for("auth.create_account")
                )

            if reservation["reason"] == "ip":

                if reservation["type"] == "TEMPORARY":
                    return json_response(
                        success=False,
                        category="warning",
                        msg=account_warning["ip_rate_limit"],
                        url=None
                    )

                return json_response(
                    success=False,
                    category="warning",
                    msg=account_warning["ip_daily_limit"],
                    url=url_for("auth.create_account")
                )


        try:

            # ------------------------------------------------
            # Email verification
            # ------------------------------------------------
            email_verification = EmailVerification(
              "account_creation" ,
              email
            )

            success, status = email_verification.is_verified()

            if not success:
                return json_response(
                    success=False,
                    category="error",
                    msg=account_error["email_not_verified"],
                    url=None
                )

            # ------------------------------------------------
            # Account creation lock
            # ------------------------------------------------

            lock = RedisLock(
                "account_creation",
                email
            )

            lock_acquired = lock.acquire()

            if not lock_acquired:
                return json_response(
                    success=False,
                    category="warning",
                    msg=account_warning["creation_in_progress"],
                    url=url_for("auth.create_account")
                )

            try:

                # ------------------------------------------------
                # Maximum account limit
                # ------------------------------------------------

                result = max_account_limit(email)

                if not result:
                    return json_response(
                        success=False,
                        category="warning",
                        msg=account_warning["maximum_account_limit"],
                        url=url_for("auth.create_account")
                    )

                # ------------------------------------------------
                # Account data
                # ------------------------------------------------

                data = {
                    "name": form.name.data,
                    "gender": form.gender.data,
                    "dob": form.dob.data,
                    "nominee_name": form.nominee_name.data,
                    "nominee_relation": form.nominee_relationship.data,
                    "email": email,
                    "phone": form.mobile.data,
                    "kyc_document": form.kyc_document.data,
                    "kyc_document_number": form.kyc_document_number.data,
                    "amount": form.amount.data,
                    "branch": form.branch.data,
                    "account_type": form.account_type.data,
                    "address": form.address.data,
                }

                # ------------------------------------------------
                # Register account
                # ------------------------------------------------

                result = register(data)

                if not result["success"]:

                    if result["code"] == "KYC_DOCUMENT_NUMBER_MISMATCH":
                        return json_response(
                            success=False,
                            category="error",
                            msg=account_error[
                                "kyc_document_number_mismatch"
                            ],
                            url=None
                        )

                    if result["code"] == "KYC_DOCUMENT_ALREADY_USED":
                        return json_response(
                            success=False,
                            category="error",
                            msg=account_error[
                                "kyc_document_already_used"
                            ],
                            url=None
                        )

                    return json_response(
                        success=False,
                        category="error",
                        msg=account_error["processing_failed"],
                        url=None
                    )

                # ------------------------------------------------
                # Commit rate limit reservation
                # ------------------------------------------------

                rate_limiter.commit()
                email_verification.delete()

            finally:
                # Account creation lock release
                lock.release()

        finally:
            rate_limiter.release()

        # --------------------------------------------------------
        # Send account email
        # --------------------------------------------------------

        if result["temporary_password"]:

            email_msg = account_email["account_created"]

            send_email(
                data.get("email"),
                email_msg.get("subject"),
                email_msg.get("body").format(
                    name=data.get("name").upper(),
                    customer_id=result["customer_id"],
                    account_number=result["account_number"],
                    password=result["temporary_password"],
                )
            )

        else:

            email_msg = account_email["duplicate_account"]

            send_email(
                data.get("email"),
                email_msg.get("subject"),
                email_msg.get("body").format(
                    name=data.get("name").upper(),
                    customer_id=result["customer_id"],
                    account_number=result["account_number"]
                )
            )

        return json_response(
            success=True,
            category="success",
            msg=account_success["created"],
            url=url_for("public.hero")
        )

    return json_response(
        success=False,
        category="error",
        msg=format_form_errors(form),
        url=None
    )
    

@auth_bp.post("/public_send_email_otp")
def public_send_email_otp():

    data = request.get_json(silent=True) or {}

    validation = validate_otp_request(
        data=data,
        route="public",
        action="send"
    )

    if not validation["success"]:
        return jsonify(validation), 400

    email = validation["email"]
    purpose = validation["purpose"]

    ip = request.remote_addr

    result = send_otp(
        email=email,
        ip=ip,
        purpose=purpose
    )

    response = get_send_otp_response(result)
    
    if not response["success"] :
      return jsonify(response) , 400

    return jsonify(response) , 200


@auth_bp.post("/public_verify_email_otp")
def public_verify_email_otp():

    data = request.get_json(silent=True) or {}

    validation = validate_otp_request(
        data=data,
        route="public",
        action="verify"
    )

    if not validation["success"]:
        return jsonify(validation), 400

    email = validation["email"]
    entered_otp = validation["otp"]
    purpose = validation["purpose"]

    result = verify_otp(
        email=email,
        otp=entered_otp,
        purpose=purpose
    )

    response = get_verify_otp_response(result)

    if not response["success"]:
        return jsonify(response), 400

    return jsonify(response), 200
    
    

@auth_bp.post("/login")
def login():
    
    login_form = LoginForm()
    
    if not login_form.validate_on_submit() :
    	return jsonify({
    "success": False,
    "category": "error",
    "message": "The information you entered is invalid.\nPlease check your details and try again.",
    "redirect_url": None
})
    	
    login_cust_id = request.form.get("customer_id").strip()
    login_pass = request.form.get("password").strip()
    
    customer = Customer.query.filter_by(customer_id=login_cust_id).first()
    if not customer:
        return jsonify({
    "success": False,
    "category": "error",
    "message": "Invalid Customer ID.",
    "redirect_url": None
})

    if not PasswordService.verify_password(login_pass, customer.password_hash):
        return jsonify({
    "success": False,
    "category": "error",
    "message": "Invalid password.",
    "redirect_url": None
})
    
    session["customer_id"] = customer.customer_id
    session["account_number"] = customer.primary_account_number
    
    return jsonify({
    "success": True,
    "category": "success",
    "message": "Login successful.",
    "redirect_url": url_for("app.dashboard")
})