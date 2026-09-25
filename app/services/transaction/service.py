from datetime import datetime
from app import db
from app.models import Transaction
from app.utils.id_generator import UniqueId
from sqlalchemy.orm import Session

class TransactionHistory:
    """Create transaction history records."""

    @staticmethod
    def create(
        txn_type,
        amount,
        txn_status,
        customer_id,
        sender_account=None,
        receiver_account=None,
        balance_after=None,
        description=None,
        failure_reason=None,
    ):
        """Add a transaction history record to the database session."""

        try:
            transaction = Transaction(
                transaction_id=UniqueId.txn_id(),
                customer_id=customer_id,
                reference_number=UniqueId.ref_num(),
                sender_account_number=sender_account,
                receiver_account_number=receiver_account,
                transaction_type=txn_type,
                transaction_status=txn_status,
                description=description,
                amount=amount,
                balance_after=balance_after,
                failure_reason=failure_reason,
            )

            
            return True , transaction

        except Exception as e:
            print(f"Transaction history error: {e}")
            return False , None


class TransactionService:
    """Handle deposit, withdrawal and transfer operations."""

    MAX_AMOUNT = 100000

    @staticmethod
    def _validate_amount(amount):
        """Validate transaction amount."""

        if not 0 < amount <= TransactionService.MAX_AMOUNT:
            return False, "INVALID_AMOUNT"

        return True, None

    @staticmethod
    def _is_closed(account):
        """Check whether an account is closed."""

        return account.account_status == "closed"

    @staticmethod
    def _update_time(*accounts):
        """Update the modification time of accounts."""

        current_time = datetime.utcnow()

        for account in accounts:
            account.updated_at = current_time

    @staticmethod
    def _failed_transaction(
        txn_type,
        amount,
        reason,
        description,
        customer_id,
        balance_after,
        sender_account=None,
        receiver_account=None,
    ):
        """Create a failed transaction history."""
        
        session = Session(db.engine)

        status , data =  TransactionHistory.create(
            txn_type=txn_type,
            amount=amount,
            customer_id=customer_id,
            txn_status="failed",
            balance_after=balance_after,
            sender_account=sender_account,
            receiver_account=receiver_account,
            description=description,
            failure_reason=reason,
        )
        try :
          if not status :
            return False
          session.add(data)
          session.commit()
          return True
        except Exception as e:
          session.rollback()
          print(f"Failed transaction history error: {e}")
          return False
        finally:
          session.close()
        

    @staticmethod
    def _success_transaction(
        txn_type,
        amount,
        description,
        balance_after,
        customer_id,
        sender_account=None,
        receiver_account=None,
    ):
        """Create a successful transaction history."""

        status , data = TransactionHistory.create(
            txn_type=txn_type,
            amount=amount,
            customer_id=customer_id,
            txn_status="success",
            sender_account=sender_account,
            receiver_account=receiver_account,
            balance_after=balance_after,
            description=description,
        )
        if not status :
          return False
        db.session.add(data)
        return status

    @staticmethod
    def deposit(account, amount):
        """Deposit money into an account."""

        txn_type = "deposit"

        try:
            if account is None:
                return False, "ACCOUNT_NOT_FOUND"

            valid, error = TransactionService._validate_amount(amount)

            if not valid:
                return False, error

            if TransactionService._is_closed(account):
                TransactionService._failed_transaction(
                    txn_type=txn_type,
                    amount=amount,
                    balance_after=account.balance,
                    reason="ACCOUNT_IS_CLOSED",
                    description="Deposit failed",
                    receiver_account=account.account_number,
                    customer_id=account.customer_id,
                )

                return False, "ACCOUNT_IS_CLOSED"

            account.balance += amount
            TransactionService._update_time(account)

            history_created = TransactionService._success_transaction(
                txn_type=txn_type,
                amount=amount,
                description="Deposit",
                balance_after=account.balance,
                receiver_account=account.account_number,
                customer_id=account.customer_id,
            )

            if not history_created:
                db.session.rollback()
                return False, "TRANSACTION_HISTORY_FAILED"

            return True, "DEPOSIT_SUCCESSFUL"

        except Exception as e:
            print(f"Deposit error: {e}")
            db.session.rollback()
            return False, "DEPOSIT_FAILED"

    @staticmethod
    def withdraw(account, amount):
        """Withdraw money from an account."""

        txn_type = "withdraw"

        try:
            if account is None:
                return False, "ACCOUNT_NOT_FOUND"

            valid, error = TransactionService._validate_amount(amount)

            if not valid:
                return False, error

            if TransactionService._is_closed(account):
                TransactionService._failed_transaction(
                    txn_type=txn_type,
                    amount=amount,
                    balance_after=account.balance,
                    reason="ACCOUNT_IS_CLOSED",
                    description="Withdraw failed",
                    sender_account=account.account_number,
                    customer_id=account.customer_id,
                )

                return False, "ACCOUNT_IS_CLOSED"

            if account.balance < amount:
                TransactionService._failed_transaction(
                    txn_type=txn_type,
                    amount=amount,
                    balance_after=account.balance,
                    reason="INSUFFICIENT_BALANCE",
                    description="Withdraw failed",
                    sender_account=account.account_number,
                    customer_id=account.customer_id,
                )

                return False, "INSUFFICIENT_BALANCE"

            account.balance -= amount
            TransactionService._update_time(account)

            history_created = TransactionService._success_transaction(
                txn_type=txn_type,
                amount=amount,
                description="Withdraw",
                balance_after=account.balance,
                sender_account=account.account_number,
                customer_id=account.customer_id,
            )

            if not history_created:
                db.session.rollback()
                return False, "TRANSACTION_HISTORY_FAILED"

            return True, "WITHDRAW_SUCCESSFUL"

        except Exception as e:
            print(f"Withdraw error: {e}")
            db.session.rollback()
            return False, "WITHDRAW_FAILED"

    @staticmethod
    def transfer(sender_account, receiver_account, amount):
        """Transfer money between two accounts."""

        txn_type = "transfer"

        try:
            if sender_account is None:
                return False, "SENDER_ACCOUNT_NOT_FOUND"

            if receiver_account is None:
                TransactionService._failed_transaction(
                    txn_type=txn_type,
                    amount=amount,
                    balance_after=sender_account.balance,
                    reason="RECEIVER_ACCOUNT_NOT_VALID",
                    description="Transfer failed",
                    sender_account=sender_account.account_number,
                    customer_id=sender_account.customer_id,
                )

                return False, "RECEIVER_ACCOUNT_NOT_VALID"

            valid, error = TransactionService._validate_amount(amount)

            if not valid:
                return False, error

            if TransactionService._is_closed(sender_account):
                TransactionService._failed_transaction(
                    txn_type=txn_type,
                    amount=amount,
                    reason="SENDER_ACCOUNT_IS_CLOSED",
                    balance_after=sender_account.balance,
                    description="Transfer failed",
                    sender_account=sender_account.account_number,
                    customer_id=sender_account.customer_id,
                    receiver_account=receiver_account.account_number,
                )

                return False, "SENDER_ACCOUNT_IS_CLOSED"

            if sender_account.balance < amount:
                TransactionService._failed_transaction(
                    txn_type=txn_type,
                    amount=amount,
                    balance_after=sender_account.balance,
                    reason="INSUFFICIENT_BALANCE",
                    description="Transfer failed",
                    sender_account=sender_account.account_number,
                    receiver_account=receiver_account.account_number,
                    customer_id=sender_account.customer_id,
                )

                return False, "INSUFFICIENT_BALANCE"

            if TransactionService._is_closed(receiver_account):
                TransactionService._failed_transaction(
                    txn_type=txn_type,
                    amount=amount,
                    balance_after=sender_account.balance,
                    reason="RECEIVER_ACCOUNT_IS_CLOSED",
                    description="Transfer failed",
                    sender_account=sender_account.account_number,
                    receiver_account=receiver_account.account_number,
                    customer_id=sender_account.customer_id,
                )

                return False, "RECEIVER_ACCOUNT_IS_CLOSED"

            sender_account.balance -= amount
            receiver_account.balance += amount

            TransactionService._update_time(
                sender_account,
                receiver_account,
            )

            sender_history = TransactionService._success_transaction(
                txn_type=txn_type,
                amount=amount,
                description="Money sent",
                balance_after=sender_account.balance,
                sender_account=sender_account.account_number,
                receiver_account=receiver_account.account_number,
                customer_id=sender_account.customer_id,
            )

            receiver_history = TransactionService._success_transaction(
                txn_type=txn_type,
                amount=amount,
                description="Money received",
                balance_after=receiver_account.balance,
                sender_account=sender_account.account_number,
                receiver_account=receiver_account.account_number,
                customer_id=receiver_account.customer_id,
            )

            if not sender_history or not receiver_history:
                db.session.rollback()
                return False, "TRANSACTION_HISTORY_FAILED"

            return True, "TRANSFER_SUCCESSFUL"

        except Exception as e:
            print(f"Transfer error: {e}")
            db.session.rollback()
            return False, "TRANSFER_FAILED"