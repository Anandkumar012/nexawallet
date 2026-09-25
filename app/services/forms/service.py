from app.services.forms import fields
from flask_wtf import FlaskForm



class CreateAccountForm(FlaskForm) :
	
	name = fields.name_field(
		label="Full Name" ,
		placeholder="Enter your full name"
	)
	dob = fields.dob_field()
	gender = fields.gender_field()
	mobile = fields.mobile_field()
	email = fields.email_field()
	otp = fields.otp_field()
	address = fields.address_field()
	kyc_document = fields.kyc_document_field()
	kyc_document_number = fields.kyc_document_number_field()
	account_type = fields.account_type_field()
	amount = fields.amount_field()
	branch = fields.branch_field()
	nominee_name = fields.name_field(
		label="Nominee Name" , 
		placeholder="Enter your nominee name"
	)
	nominee_relationship = fields.nominee_relationship_field()
	business_name = fields.business_name_field()
	gst_no = fields.gst_no_field()			
	
	def validate(self, extra_validators=None):
		
		is_valid = super().validate(extra_validators)
		if self.account_type.data == "current":
			if not self.business_name.data :
				self.business_name.errors.append(
                    "Business name is required for Current Account.")
				is_valid = False
				
			if not self.gst_no.data  :
				self.gst_no.errors.append(
                    "GST number is required for Current Account."
                )
				is_valid = False
				
		return is_valid

class LoginForm(FlaskForm) :
	customer_id = fields.customer_id_field()
	password = fields.password_field()

class DepositForm(FlaskForm) :
	
	amount = fields.amount_field()
	tpin = fields.tpin_field()
	
class WithdrawForm(FlaskForm) :
	
	amount = fields.amount_field()
	tpin = fields.tpin_field()
	
class TransferForm(FlaskForm) :
	
	receiver_account = fields.account_field()
	amount = fields.amount_field()
	tpin = fields.tpin_field()
	
class BeneficiaryForm(FlaskForm) :
	
	receiver_account = fields.account_field()