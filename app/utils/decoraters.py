from functools import wraps
from flask import session, redirect, url_for, request
from app.models import Account, Customer, Contact


def login_required(view):

    @wraps(view)
    def wrapped_view(*args, **kwargs):

        customer_id = session.get("customer_id")
        account_number = session.get("account_number")

        if not customer_id or not account_number:
            return redirect(url_for("public.hero"))

        customer = Customer.query.filter_by(customer_id=customer_id).first()

        if not customer:
            session.clear()
            return redirect(url_for("public.hero"))
            
        account = Account.query.filter_by(
        	customer_id=customer_id ,
        	account_number=account_number
        	).first()

        return view(account , *args, **kwargs)

    return wrapped_view
