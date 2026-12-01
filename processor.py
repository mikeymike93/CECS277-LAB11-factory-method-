from abc import ABC, abstractmethod

class ValidationProcessor(ABC):
    """Define the process for cleaning and validating records."""

    #abstract factory method
    #subclasses must determine which validator object to create
    @abstractmethod
    def create_validator(self, field):
        """Create and return the appropriate validator"""
        pass

    #concrete method
    def process_record(self, field, record):
        """clean and validate a field and return the results."""

        #create the appropriate validator using the factory method
        validator = self.create_validator(field)

        #clean the selected field and update the record
        record[field] = validator.clean(record[field])

        #check whether the cleaned field is valid
        valid = validator.validate(record[field])

        #return the boolean result and updated record as a tuple
        return valid, record
    