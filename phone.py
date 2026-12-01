from validator import Validator

class PhoneValidator(Validator):
    """clean and validate customer phone numbers."""

    def clean(self, value):
        """Format the phone numbers or return the original value"""

        #store only the digits from the phone number
        digits = ""

        #examine each character in the original phone number
        for char in value:
            if char in "0123456789":
                digits += char
            
            #return the original value if an invalid character is foun
            elif char not in " -()":
                return value
            
        #a valid phone number must contain exactly 10 digits
        if len(digits) != 10:
            return value
        
        #format the digits into xxx-xxx-xxxx
        return digits[:3] + "-" + digits [3:6] + "-" + digits[6:]
    
    def validate(self,value):
        """return whether the phone number is valid"""
        
        #remove dashes before checking the digits 
        digits = value.replace("-", "")

        #check for exactly 10 digits and no invalid characters 
        return len(digits) == 10 and digits.isascii() and digits.isdigit()
    
