import re
from datetime import date
from wtforms.fields import StringField, SelectField ,DateField , PasswordField , DecimalField
from wtforms.validators import (
    DataRequired,
    Email,
    Length,
    Regexp,
    Optional,
    EqualTo ,
    NumberRange ,
    ValidationError
)




def name_field(label , placeholder) :
	return StringField(
	label ,
        validators=[
            DataRequired(message="Name is required"),
            Length(min=3 ,max=50, message="Name must be between 3 and 50 characters"),
            Regexp(
                r"^[A-Za-z ]+$",
                message="Name can contain only letters and spaces"
            )
            
        ] ,
        render_kw={
    "placeholder": placeholder,
    "autocomplete": "name",
    "inputmode": "text",
    "maxlength": "50"
    
    }
        
    )


def dob_field() :
	return DateField(
    	"Date of Birth",
        validators=[
            DataRequired(message="Date of birth is required") ,
            validate_dob
        ] ,
        format = "%Y-%m-%d" ,
        render_kw={
    "autocomplete": "bday",
    "max": date.today().isoformat()
    }
    )


def email_field() :
	return StringField(
    	"Email",
        validators=[
            DataRequired(message="Email is required"),
            Email(message="Invalid email address")
        ] ,
        render_kw={
    "placeholder": "Enter your email address",
    "autocomplete": "email",
    "inputmode": "email",
    "maxlength": "254"
    }
    )

def otp_field() :
	return StringField(
    "OTP",
    validators=[],
    render_kw={
        "placeholder": "Enter 6-digit OTP",
        "inputmode": "numeric",
        "autocomplete": "one-time-code",
        "maxlength": "6" ,
        "minlength" : "6"
    }
)


def amount_field() :
    return DecimalField(
    	"Amount",
        validators=[
            DataRequired(message="Amount is required"),
            NumberRange(
            	min=0.01 ,
            	max=100000 ,
            	message="Amount must be between ₹0.01 and ₹100000."            	
            )
        ] ,
        render_kw={
    "placeholder": "Enter amount",
    "inputmode": "decimal",
    "min": "0.01",
    "max": "100000",
    "step": "0.01",
    "autocomplete": "off"
}
    )


def address_field() :
    return StringField(
    	"Address",
        validators=[
            DataRequired(message="Address is required"),
            Length(max=200, message="Address must be at most 200 characters")
        ] ,
        render_kw={
    "placeholder": "Enter your address",
    "autocomplete": "street-address",
    "maxlength": "200"
}
    )   


def account_type_field() :
    return SelectField(
    	"Account Type",
        validators=[
            DataRequired(message="Account type is required")
        ],
        choices=[
        ("savings", "Savings Account")
        ]
    )


def business_name_field() :
    return StringField(
    	"Business Name",
        validators=[
            Optional(),
            Length(max=50, message="Business name must be at most 50 characters")
        ] ,
        render_kw={
    "placeholder": "Enter business name",
    "autocomplete": "organization",
    "maxlength": "50"
}
    )


def gst_no_field() :
	return StringField(
        "Gst No.",
        validators=[
            Optional(),
            Length(
                min=15,
                max=15,
                message="GST number must be exactly 15 characters"
            ),
            Regexp(
                r"^[0-9A-Z]{15}$",
                message="Invalid GST number"
            )
        ] ,
        render_kw={
    "placeholder": "Enter GST number",
    "autocomplete": "off",
    "inputmode": "text",
    "maxlength": "15",
    "style": "text-transform: uppercase;"
}
    )
    

def gender_field() :
    return SelectField(
        "Gender",
        choices=[
            ("", "Select Gender"),
            ("male", "Male"),
            ("female", "Female"),
            ("other", "Other"),
        ],
        validators=[
            DataRequired(
                message="Please select your gender."
            )
        ]
    )


def mobile_field() :
    return StringField(
        "Mobile Number",
        description="❗Demo value only. Do not enter a real Mobile Number." ,
        validators=[
            DataRequired(
                message="Mobile number is required."
            ),
            Regexp(
                r"^[6-9][0-9]{9}$",
                message="Enter a valid 10-digit mobile number."
            )
        ],
        render_kw={
    "placeholder": "Enter 10-digit demo mobile number",
    "autocomplete": "tel",
    "inputmode": "numeric",
    "maxlength": "10"
}
    )


def kyc_document_number_field() :
    return StringField(
        "KYC Document Number",
        description="❗Demo value only. Do not enter a real Document Number." ,
        validators=[
        DataRequired() ,
        Length(max=30) ,
        validate_kyc_document_number
        ] ,
        render_kw={
    "placeholder": "Enter document number",
    "autocomplete": "off",
    "inputmode": "text",
    "maxlength": "12"
}
     )
           

def kyc_document_field() :
    return SelectField(
        "KYC Document",
        choices=[
            ("", "Select KYC Type"),
            ("pan", "PAN"),
            ("aadhaar", "Aadhaar"),
            ("passport" , "Passport"),
            ("voter_id" , "Voter ID")
        ],
        validators=[
            DataRequired(
                message="Please select KYC type."
            )
        ]
    )

   
def nominee_relationship_field() :
    return SelectField(
        "Nominee Relationship",
        choices=[
            ("", "Select Relationship"),
            ("father", "Father"),
            ("mother", "Mother"),
            ("spouse", "Spouse"),
            ("son", "Son"),
            ("daughter", "Daughter"),
            ("brother", "Brother"),
            ("sister", "Sister"),
            ("other", "Other"),
        ],
        validators=[
            DataRequired(
                message="Please select nominee relationship."
            )
        ]
    )


def customer_id_field() :
	return StringField(
	"Customer Id" ,
	validators=[
		DataRequired(message="Customer Id is required") ,
		Length(
			max=16 ,
			min=16 ,
			message="Customer ID must be exactly 12 characters."
		) ,
		Regexp(
		r"^CUST[0-9]{12}$" ,
		message="Invalid Customer ID."
		)
	] ,
	render_kw={
            "placeholder": "Enter your customer ID",
            "autocomplete": "username",
            "inputmode": "text",
            "maxlength": "16",
            "minlength": "16" ,
            "required": True,
            "style": "text-transform: uppercase;"
        }
	)

    

def password_field() :
    return PasswordField(
        "Password",
        validators=[
            DataRequired(
                message="Password is required."
            ),
            Length(
                min=8,
                max=128,
                message="Password must be between 8 and 128 characters."
            )               
        ] ,
        render_kw={
    "placeholder": "Enter your password",
    "autocomplete": "new-password",
    "maxlength": "128" ,
    "minlength" : "8" ,
    "required": True
}
    )


def confirm_password_field() :
    return PasswordField(
        "Confirm Password",
        validators=[
            DataRequired(
                message="Please confirm your password."
            ),
            EqualTo(
                "password",
                message="Passwords must match."
            )
        ] ,
        render_kw={
    "placeholder": "Enter your confirm password",
    "autocomplete": "new-password",
    "maxlength": "128" ,
    "minlength" : "8"    
}
    )

    
def branch_field() :
    return SelectField(
        "Branch",
        choices=[
        ("", "Select Branch"),
        ("main" , "ABC Main Branch")
        ] ,
        description="Your account will be linked to ABC Main Branch." ,
        validators=[
            DataRequired(message="Select your branch name."),
        ]
       
    )
    
def account_field() :
    return StringField(
    "Account Number",
    validators=[
        DataRequired(message="Receiver account number is required."),
            Length(
                min=12,
                max=12,
                message="Account number must be 12 digits."
            ),
        Regexp(
            r"^\d{12}$",
            message="Enter a valid 12-digit account number."
        )
    ],
    render_kw={
        "placeholder": "Enter 12-digit account number",
        "inputmode": "numeric",
        "autocomplete": "off",
        "maxlength": "12" ,
        "minlength" : "12"
    }
)

def tpin_field():
    return StringField(
        "Transaction PIN",
        validators=[
            DataRequired(message="Please enter your TPIN."),
            Length(
                min=6,
                max=6,
                message="TPIN must be exactly 6 digits."
            ),
            Regexp(
                r"^\d{6}$",
                message="TPIN must contain only 6 digits."
            )
        ],
        render_kw={
            "type": "password",
            "placeholder": "Enter 6-digit TPIN",
            "inputmode": "numeric",
            "maxlength": "6",
            "autocomplete": "off"
        }
    )
    

# =========================================================
# VALIDATORS
# =========================================================

def validate_dob(form , field) :
    dob = field.data
    today = date.today()
    	
    age = today.year - dob.year
    	
    if (dob.month , dob.day) > (today.month , today.day) :
    	age -= 1
    		
    if age < 18 :
    	raise ValidationError(
            "You must be at least 18 years old."
            )


def validate_kyc_document_number(form ,field) :
     field.data = field.data.strip().upper()
     kyc_document = form.kyc_document.data
     document = field.data
     	
     if kyc_document == "pan":
     	if not re.fullmatch(r"[A-Z]{5}[0-9]{4}[A-Z]", document):
	     	raise ValidationError(
                "Enter a valid PAN number."
                )     	
     	
     elif kyc_document == "aadhaar":
     	if not re.fullmatch(r"\d{12}", document):
     	      raise ValidationError(
                "Aadhaar number must contain 12 digits."
                )
     	
     	
     elif kyc_document == "passport" :
     	if not re.fullmatch(r"[A-Z][0-9]{7}", document):
        	   raise ValidationError(
                "Enter a valid passport number."
            )
     	
     	
     elif kyc_document == "voter_id":
        if not re.fullmatch(r"[A-Z]{3}[0-9]{7}", document):
        	   raise ValidationError(
                "Enter a valid Voter ID."
            )
   	