from app.services.forms.service import LoginForm
from flask import (
  session ,
  render_template ,
  Blueprint
  )
# ================= Public Services ===================

public_bp = Blueprint("public", __name__)

@public_bp.route("/")
def hero():
    session.clear()
    
    login_form = LoginForm()
    return render_template("public/hero.html" , login_form=login_form)


@public_bp.route("/privacy")
def privacy():
    return render_template("public/policy.html")


@public_bp.route("/terms")
def terms():
    return render_template("public/terms.html")


@public_bp.route("/security")
def security():
    return render_template("public/security.html")
