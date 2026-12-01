from validator import Validator

class EmailValidator(Validator):
    """clean and validate customer email addresses."""

    def clean(self,value):
        """remove surrounding whitespace and convert to lowercase"""

        #remove leadign and trailing whitespace
        #convert the email to lowercase
        return value.strip().lower()
    
    def validate(self, value):
        """return whether the email address is valid"""

        #an email must contain exactly one @ symbol
        if value.count("@") != 1:
            return False
        
        #seperate the username from the domain
        username, domain = value.split("@")

        #the domain must contain at least one period
        if "." not in domain:
            return False
        
        #seperate the username and domain into individual parts
        parts = username.split(".") + domain.split(".")

        #make sure each part contains only letters and digits
        for part in parts:
            if not part.isascii() or not part.isalnum():
                return False
        
        # all validation checks passed
        return True