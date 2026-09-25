# Flask
from flask import (
    Blueprint,
    redirect,
    url_for,
    render_template,
)
# Forms
from app.services.forms.service import (
    DepositForm,
    WithdrawForm,
    TransferForm,
    BeneficiaryForm,
)
# Models
from app.models import (
    Transaction,
    Account,
    Beneficiary,
    DebitCard,
)
# Services
from app.services.transaction.service import TransactionService
# Utilities
from app.utils.decoraters import login_required
from app.utils.helper import json_response
# Database
from app import db


app_bp = Blueprint("app", __name__)    
    
@app_bp.route("/dashboard")
@login_required
def dashboard(account):
    
    recent_transactions = (
        Transaction.query.filter(
            db.or_(
                Transaction.sender_account_number == account.account_number,
                db.and_(
                    Transaction.sender_account_number.is_(None),
                    Transaction.receiver_account_number == account.account_number,
                ),
            ),
            Transaction.transaction_status == "success",
        )
        .order_by(Transaction.created_at.desc())
        .limit(5)
        .all()
    )

    deposit_form = DepositForm()
    withdraw_form = WithdrawForm()
    transfer_form = TransferForm()

    return render_template(
        "app/dashboard.html",
        account=account,
        recent_txn=recent_transactions,
        deposit_form=deposit_form,
        withdraw_form=withdraw_form,
        transfer_form=transfer_form,
    )


@app_bp.route("/profile")
@login_required
def profile(account):
    return render_template(
        "app/profile.html",account=account
    )


@app_bp.post("/deposit")
@login_required
def deposit(account):

    form = DepositForm()

    if form.validate_on_submit():

        # Demo TPIN verification
        if form.tpin.data != "123456":

            return json_response(
                success=False,
                category="error",
                msg="The TPIN you entered is incorrect. "
                    "Please check your 6-digit transaction PIN "
                    "and try again.",
                url=None
            )

        result, msg = TransactionService.deposit(
            account,
            form.amount.data
        )

        if result:

            db.session.commit()

            return json_response(
                success=True,
                category="success",
                msg="Your deposit was completed successfully. "
                    "The amount has been added to your account balance.",
                url=url_for("app.dashboard")
            )

        return json_response(
            success=False,
            category="error",
            msg=msg or
                "We were unable to complete your deposit. "
                "Please try again.",
            url=None
        )

    return json_response(
        success=False,
        category="error",
        msg="Please check the entered details and try again.",
        url=None
    )


@app_bp.post("/withdraw")
@login_required
def withdraw(account):

    form = WithdrawForm()

    if form.validate_on_submit():

        # Demo TPIN verification
        if form.tpin.data != "123456":

            return json_response(
                success=False,
                category="error",
                msg="The TPIN you entered is incorrect. "
                    "Please check your 6-digit transaction PIN "
                    "and try again.",
                url=None
            )

        result, msg = TransactionService.withdraw(
            account,
            form.amount.data
        )

        if result:

            db.session.commit()

            return json_response(
                success=True,
                category="success",
                msg="Your withdrawal was completed successfully. "
                    "The amount has been deducted from your account balance.",
                url=url_for("app.dashboard")
            )

        return json_response(
            success=False,
            category="error",
            msg=msg or
                "We were unable to complete your withdrawal. "
                "Please check your available balance and try again.",
            url=None
        )

    return json_response(
        success=False,
        category="error",
        msg="Please check the entered details and try again.",
        url=None
    )


@app_bp.post("/transfer")
@login_required
def transfer(account):

    form = TransferForm()

    if form.validate_on_submit():

        # Demo TPIN verification
        if form.tpin.data != "123456":

            return json_response(
                success=False,
                category="error",
                msg="The TPIN you entered is incorrect. "
                    "Please check your 6-digit transaction PIN "
                    "and try again.",
                url=None
            )
        
        receiver_account = Account.query.filter_by(account_number=form.receiver_account.data).first()

        result, msg = TransactionService.transfer(
            account,
            receiver_account,
            form.amount.data
        )
        
        db.session.commit()

        if result:

            

            return json_response(
                success=True,
                category="success",
                msg="Your money transfer was completed successfully. "
                    "The amount has been transferred to the receiver's account.",
                url=url_for("app.dashboard")
            )

        return json_response(
            success=False,
            category="error",
            msg=msg or "We were unable to complete the transfer. "
                "Please check the details and your available balance "
                "and try again.",
            url=None
        )

    return json_response(
        success=False,
        category="error",
        msg="Please check the entered details and try again.",
        url=None
    )


@app_bp.post("/change_password")
def change_password():
	return { "success" : True , 
		"message" : "done" }




@app_bp.route("/beneficiaries", methods=["GET", "POST"])
@login_required
def beneficiaries(customer, account, contact):
    form = BeneficiaryForm()

    beneficiaries = Beneficiary.query.filter_by(
        owner_account=account.account_number
    ).all()

    if form.validate_on_submit():
        beneficiary = Account.query.get(form.receiver_account.data)

        if not beneficiary:
            return redirect(url_for("app.dashboard"))
        if Beneficiary.query.filter(
            db.and_(
                Beneficiary.owner_account == account.account_number,
                Beneficiary.beneficiary_account_number == form.receiver_account.data,
            )
        ).first():
            return redirect(url_for("app.dashboard"))

        if account.account_number == form.receiver_account.data:
            return redirect(url_for("app.dashboard"))

        result = Beneficiary(
            owner_account=account.account_number,
            beneficiary_account_number=beneficiary.account_number,
        )
        db.session.add(result)
        db.session.commit()
        return redirect(url_for("app.beneficiaries"))

    return render_template(
        "app/beneficiaries.html",
        beneficiaries=beneficiaries,
        customer=customer,
        form=form,
    )


@app_bp.route("/remove_beneficiary/<int:beneficiary_id>", methods=["POST"])
def remove_beneficiary(beneficiary_id):

    beneficiary = Beneficiary.query.filter_by(beneficiary_id=beneficiary_id).first()

    if beneficiary:
        db.session.delete(beneficiary)
        db.session.commit()
        return redirect(url_for("app.beneficiaries"))
    return redirect(url_for("app.dashboard"))


@app_bp.route("/cards", methods=["GET", "POST"])
@login_required
def cards(account, customer, contact):
    return render_template("app/cards.html", customer=customer)


@app_bp.route("/request_debit_card", methods=["POST"])
@login_required
def request_debit_card(customer, account, contact):
    active_debit_card = DebitCard.query.filter_by(
        account_number=account.account_number
    ).first()
    return render_template(
        "app/cards.html", customer=customer, active_debit_card=active_debit_card
    )


@app_bp.route("/request_credit_card", methods=["GET", "POST"])
@login_required
def request_credit_card(customer, account, contact):
    return render_template("app/cards.html", customer=customer)


@app_bp.route("/freeze_debit_card", methods=["GET", "POST"])
@login_required
def freeze_debit_card(account, customer, contact):
    return render_template("app/cards.html", customer=customer)


@app_bp.route("/request_card_upgrade/<int:card_id>", methods=["GET", "POST"])
@login_required
def request_card_upgrade(account, customer, contact, card_id):
    card = DebitCard.query.filter_by(card_id=card_id).first()
    if card:
        card.card_status = "active"
        card.card_type = "diamond"
        db.session.commit()
        return redirect(url_for("app.cards"))
    return render_template("app/cards.html", customer=customer)
