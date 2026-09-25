from app import db
from app.models import Account, Customer, Contact, KycDocument
from app.services.document.service import DocumentService
from app.services.transaction.service import TransactionService
from app.utils.id_generator import UniqueId
from app.services.security.password import generate_password , password_hash
from sqlalchemy.exc import IntegrityError
import logging


logger = logging.getLogger(__name__)


def max_account_limit(email):
    email = email.strip().lower()

    count = Contact.query.filter_by(email=email).count()

    return count < 3


def _identify_customer(name, dob, gender, email):
    try:
        customer = Customer.query.filter_by(
            name=name,
            date_of_birth=dob,
            gender=gender,
        ).first()

        if not customer:
            return False, None

        email_exists = Contact.query.filter_by(
            customer_id=customer.customer_id,
            email=email,
        ).first()

        if not email_exists:
            return False, None

        return True, customer

    except Exception:
        logger.exception(
            "Failed to identify customer during account creation"
        )
        return False, None


def register(data):
    temp_password = None
    account_number = UniqueId.acc_num()
    contact_id = UniqueId.cont_id()

    try:
        customer_exists, customer = _identify_customer(
            name=data.get("name"),
            dob=data.get("dob"),
            gender=data.get("gender"),
            email=data.get("email"),
        )

        if not customer_exists:
            customer_id = UniqueId.cust_id()

            temp_password = generate_password()
            temp_password_hash = password_hash(temp_password)

            customer = Customer(
                customer_id=customer_id,
                primary_account_number=None,
                name=data["name"],
                gender=data["gender"],
                date_of_birth=data["dob"],
                password_hash=temp_password_hash,
            )

            db.session.add(customer)

        else:
            customer_id = customer.customer_id

        # -------------------------
        # KYC DOCUMENT
        # -------------------------

        document_service = DocumentService(
            model=KycDocument,
            customer_id=customer_id,
            document_type=data["kyc_document"],
            document_number=data["kyc_document_number"],
        )

        document_exists, document = (
            document_service.is_document_exist()
        )

        if document_exists:

            if document.document_number != data["kyc_document_number"]:
                db.session.rollback()

                return {
                    "success": False,
                    "customer_id": None,
                    "account_number": None,
                    "temporary_password": None,
                    "code": "KYC_DOCUMENT_NUMBER_MISMATCH",
                }

            document_id = document.document_id

        else:

            document_used = (
                document_service.is_document_already_used()
            )

            if document_used:
                db.session.rollback()

                return {
                    "success": False,
                    "customer_id": None,
                    "account_number": None,
                    "temporary_password": None,
                    "code": "KYC_DOCUMENT_ALREADY_USED",
                }

            document_id = UniqueId.kyc_doc_id()

            new_kyc_document = KycDocument(
                document_id=document_id,
                customer_id=customer_id,
                document=data["kyc_document"],
                document_number=data["kyc_document_number"],
            )

            db.session.add(new_kyc_document)

        # -------------------------
        # ACCOUNT
        # -------------------------

        account = Account(
            account_number=account_number,
            customer_id=customer_id,
            contact_id=contact_id,
            document_id=document_id,
            nominee_name=data["nominee_name"],
            nominee_relationship=data["nominee_relation"],
            branch=data["branch"],
            balance=0,
            account_type=data["account_type"],
        )

        # -------------------------
        # CONTACT
        # -------------------------

        contact = Contact(
            contact_id=contact_id,
            customer_id=customer_id,
            email=data["email"],
            phone=data.get("phone"),
            address=data["address"],
        )

        db.session.add(account)
        db.session.add(contact)

        # -------------------------
        # INITIAL DEPOSIT
        # -------------------------

        deposit_success, message = TransactionService.deposit(
            account,
            int(data["amount"]),
        )

        if not deposit_success:
            db.session.rollback()

            return {
                "success": False,
                "customer_id": None,
                "account_number": None,
                "temporary_password": None,
                "code": message,
            }

        # -------------------------
        # PRIMARY ACCOUNT
        # -------------------------

        db.session.flush()

        if customer.primary_account_number is None:
            customer.primary_account_number = account_number

        db.session.commit()

        # -------------------------
        # SUCCESS
        # -------------------------

        return {
            "success": True,
            "customer_id": customer_id,
            "account_number": account_number,
            "temporary_password": temp_password,
            "code": None,
        }

    except IntegrityError:
        db.session.rollback()

        logger.exception(
            "Integrity error during account creation"
        )

        return {
            "success": False,
            "customer_id": None,
            "account_number": None,
            "temporary_password": None,
            "code": "ACCOUNT_CREATION_FAILED",
        }

    except Exception:
        db.session.rollback()

        logger.exception(
            "Unexpected error during account creation"
        )

        return {
            "success": False,
            "customer_id": None,
            "account_number": None,
            "temporary_password": None,
            "code": "ACCOUNT_CREATION_FAILED",
        }