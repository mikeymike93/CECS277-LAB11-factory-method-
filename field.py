from processor import ValidationProcessor
from email import EmailValidator
from phone import PhoneValidator

class FieldProcessor(ValidationProcessor):
    """Create the appropriate validator for a customer field."""

    #override the abstract factory method from ValidationProcessor
    def create_validator(self, field):
        """return an email or phone validaotr object"""

        #create an email validator if the user selects option 1
        if field == 1:
            return EmailValidator()
        
        #otherwise, createa. phone validator
        else:
            return PhoneValidator()
        