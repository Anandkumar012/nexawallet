from datetime import datetime

from app import db


class Customer(db.Model):
    __tablename__ = "customers"

    customer_id = db.Column(
        db.String(16),
        nullable=False,
        primary_key=True
    )

    primary_account_number = db.Column(
        db.String(12),
        db.ForeignKey("accounts.account_number"),
        nullable=True
    )

    name = db.Column(db.String(50), nullable=False)
    gender = db.Column(db.String(20), nullable=False)
    date_of_birth = db.Column(db.Date, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)

    password_status = db.Column(
        db.String(15),
        nullable=False,
        server_default="temporary"
    )

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow
    )

    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    # =========================
    # RELATIONSHIPS
    # =========================

    # Customer → Account
    accounts = db.relationship(
        "Account",
        foreign_keys="Account.customer_id",
        back_populates="customer"
    )

    # Customer → Contact
    contacts = db.relationship(
        "Contact",
        foreign_keys="Contact.customer_id"
    )

    # Customer → Transaction
    transactions = db.relationship(
        "Transaction",
        foreign_keys="Transaction.customer_id"
    )

    # Customer → Beneficiary
    beneficiaries = db.relationship(
        "Beneficiary",
        foreign_keys="Beneficiary.customer_id"
    )

    # Customer → Credit
    credit_cards = db.relationship(
        "CreditCard",
        foreign_keys="CreditCard.customer_id"
    )

    # Customer → Debit
    debit_cards = db.relationship(
        "DebitCard",
        foreign_keys="DebitCard.customer_id"
    )

    # Customer → KycDocument
    kyc_documents = db.relationship(
        "KycDocument",
        foreign_keys="KycDocument.customer_id"
    )


class Contact(db.Model):
    __tablename__ = "contacts"

    contact_id = db.Column(
        db.String(16),
        nullable=False,
        primary_key=True
    )

    customer_id = db.Column(
        db.String(16),
        db.ForeignKey("customers.customer_id"),
        nullable=False
    )

    email = db.Column(db.String(254), nullable=False)
    phone = db.Column(db.String(10), nullable=False)
    address = db.Column(db.String(200), nullable=False)

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow
    )

    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )


class Account(db.Model):
    __tablename__ = "accounts"

    account_number = db.Column(
        db.String(12),
        primary_key=True
    )

    customer_id = db.Column(
        db.String(16),
        db.ForeignKey("customers.customer_id"),
        nullable=False
    )

    contact_id = db.Column(
        db.String(16),
        db.ForeignKey("contacts.contact_id"),
        nullable=False
    )

    document_id = db.Column(
        db.String(16),
        db.ForeignKey("kyc_documents.document_id"),
        nullable=False
    )

    account_status = db.Column(
        db.String(10),
        nullable=False,
        server_default="active"
    )

    account_type = db.Column(
        db.String(20),
        nullable=False
    )

    branch = db.Column(
        db.String(100),
        nullable=False
    )

    nominee_name = db.Column(
        db.String(50),
        nullable=False
    )

    nominee_relationship = db.Column(
        db.String(20),
        nullable=True
    )

    kyc_status = db.Column(
        db.String(15),
        nullable=False,
        server_default="verified"
    )

    transaction_pin_hash = db.Column(
        db.String(200),
        nullable=True
    )

    mpin_hash = db.Column(
        db.String(200),
        nullable=True
    )

    balance = db.Column(
        db.Numeric(20, 2),
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow
    )

    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.now,
        onupdate=datetime.utcnow
    )

    closed_at = db.Column(
        db.DateTime,
        nullable=True
    )

    last_login_time = db.Column(
        db.DateTime,
        nullable=True
    )

    # =========================
    # RELATIONSHIPS
    # =========================

    customer = db.relationship(
        "Customer",
        foreign_keys=[customer_id],
        back_populates="accounts"
    )

    contact = db.relationship(
        "Contact",
        foreign_keys=[contact_id]
    )

    kyc_document = db.relationship(
        "KycDocument",
        foreign_keys=[document_id]
    )

    beneficiaries = db.relationship(
        "Beneficiary",
        foreign_keys="Beneficiary.owner_account"
    )

    debit_cards = db.relationship(
        "DebitCard",
        foreign_keys="DebitCard.account_number"
    )

    credit_cards = db.relationship(
        "CreditCard",
        foreign_keys="CreditCard.account_number"
    )


class Transaction(db.Model):
    __tablename__ = "transactions"

    transaction_id = db.Column(
        db.String(15),
        nullable=False,
        primary_key=True
    )

    customer_id = db.Column(
        db.String(16),
        db.ForeignKey("customers.customer_id"),
        nullable=False
    )

    sender_account_number = db.Column(
        db.String(12),
        db.ForeignKey("accounts.account_number"),
        nullable=True
    )

    receiver_account_number = db.Column(
        db.String(12),
        db.ForeignKey("accounts.account_number"),
        nullable=True
    )

    transaction_type = db.Column(
        db.String(15),
        nullable=False
    )

    amount = db.Column(
        db.Numeric(20, 2),
        nullable=False
    )

    balance_after = db.Column(
        db.Numeric(20, 2),
        nullable=False
    )

    transaction_status = db.Column(
        db.String(10),
        nullable=False,
        server_default="pending"
    )

    description = db.Column(
        db.String(100),
        nullable=True
    )

    reference_number = db.Column(
        db.String(20),
        nullable=False,
        unique=True
    )

    failure_reason = db.Column(
        db.String(100),
        nullable=True
    )

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow
    )


class Beneficiary(db.Model):
    __tablename__ = "beneficiaries"

    beneficiary_id = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    )

    customer_id = db.Column(
        db.String(16),
        db.ForeignKey("customers.customer_id"),
        nullable=False
    )

    owner_account = db.Column(
        db.String(12),
        db.ForeignKey("accounts.account_number"),
        nullable=False
    )

    beneficiary_account_number = db.Column(
        db.String(12),
        db.ForeignKey("accounts.account_number"),
        nullable=False
    )

    status = db.Column(
        db.String(20),
        nullable=False,
        default="active"
    )

    auto_payment = db.Column(
        db.Boolean,
        nullable=False,
        default=False
    )

    auto_payment_amount = db.Column(
        db.Numeric(10, 2),
        nullable=True
    )

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow
    )

    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    last_used_at = db.Column(
        db.DateTime,
        nullable=True
    )


class DebitCard(db.Model):
    __tablename__ = "debit_cards"

    card_id = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    )

    customer_id = db.Column(
        db.String(16),
        db.ForeignKey("customers.customer_id"),
        nullable=False
    )

    account_number = db.Column(
        db.String(12),
        db.ForeignKey("accounts.account_number"),
        nullable=False
    )

    card_type = db.Column(
        db.String(20),
        nullable=False,
        default="bronze"
    )

    card_status = db.Column(
        db.String(20),
        nullable=False,
        default="active"
    )

    card_number = db.Column(
        db.String(16),
        nullable=False,
        unique=True
    )

    expiry_date = db.Column(
        db.Date,
        nullable=False,
        default=datetime.utcnow
    )

    daily_limit = db.Column(
        db.Numeric(12, 2),
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow
    )

    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )


class CreditCard(db.Model):
    __tablename__ = "credit_cards"

    card_id = db.Column(
        db.Integer,
        primary_key=True,
        autoincrement=True
    )

    customer_id = db.Column(
        db.String(16),
        db.ForeignKey("customers.customer_id"),
        nullable=False
    )

    account_number = db.Column(
        db.String(12),
        db.ForeignKey("accounts.account_number"),
        nullable=False
    )

    card_type = db.Column(
        db.String(20),
        nullable=False,
        default="bronze"
    )

    card_status = db.Column(
        db.String(20),
        nullable=False,
        default="active"
    )

    card_number = db.Column(
        db.String(16),
        nullable=False,
        unique=True
    )

    expiry_date = db.Column(
        db.Date,
        nullable=False
    )

    credit_limit = db.Column(
        db.Numeric(12, 2),
        nullable=False
    )

    available_limit = db.Column(
        db.Numeric(12, 2),
        nullable=False
    )

    outstanding_amount = db.Column(
        db.Numeric(12, 2),
        nullable=False,
        default=0
    )

    due_date = db.Column(
        db.Date,
        nullable=True
    )

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow
    )

    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )


class KycDocument(db.Model):
    __tablename__ = "kyc_documents"

    document_id = db.Column(
        db.String(16),
        primary_key=True,
        nullable=False
    )

    customer_id = db.Column(
        db.String(16),
        db.ForeignKey("customers.customer_id"),
        nullable=False
    )

    document = db.Column(
        db.String(30),
        nullable=False
    )

    document_number = db.Column(
        db.String(30),
        nullable=False,
        unique=True
    )

    expiry_date = db.Column(
        db.Date,
        nullable=True
    )

    status = db.Column(
        db.String(20),
        nullable=False,
        default="verified"
    )

    verified_at = db.Column(
        db.DateTime,
        nullable=True,
        default=datetime.utcnow
    )

    added_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow
    )

    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )