from datetime import datetime, timezone
from app.models import Account, Customer, Transaction, Contact , KycDocument
import secrets


class UniqueId :
    
    digits = "0123456789"
    chars = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"

    @classmethod
    def acc_num(cls):
        while True:
            generated_acc_num = "".join(secrets.choice(cls.digits) for _ in range(12))
            account = Account.query.filter_by(account_number=generated_acc_num).first()
            if account is None:
                return generated_acc_num

    @classmethod
    def cust_id(cls):
        while True:
            generated_cust_id = "CUST" + "".join(
                secrets.choice(cls.digits) for _ in range(12)
            )
            customer = Customer.query.filter_by(customer_id=generated_cust_id).first()
            if customer is None:
                return generated_cust_id

    @classmethod
    def cont_id(cls):
        while True:
            generated_cont_id = "CONT" + "".join(
                secrets.choice(cls.digits) for _ in range(12)
            )
            contact = Contact.query.filter_by(
                contact_id=generated_cont_id
            ).first()
            if contact is None:
                return generated_cont_id

    @classmethod
    def txn_id(cls):
        while True:
            generated_txn_id = "TXN" + "".join(
                secrets.choice(cls.digits) for _ in range(12)
            )
            transaction = Transaction.query.filter_by(
                transaction_id=generated_txn_id
            ).first()
            if transaction is None:
                return generated_txn_id

    @classmethod
    def ref_num(cls):
        while True:
            date = datetime.now(timezone.utc).strftime("%Y%m%d")
            random_part = "".join(secrets.choice(cls.chars) for _ in range(7))
            generated_ref_num = f"REF-{date}-{random_part}"
            transaction = Transaction.query.filter_by(
                reference_number=generated_ref_num
            ).first()
            if transaction is None:
                return generated_ref_num
    
    @classmethod
    def kyc_doc_id(cls):
        while True:
            generated_doc_num = "".join(secrets.choice(cls.digits) for _ in range(16))
            document = KycDocument.query.filter_by(document_id=generated_doc_num).first()
            if document is None:
                return generated_doc_num