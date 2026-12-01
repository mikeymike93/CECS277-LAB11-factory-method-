from abc import ABC, abstractmethod

#abstract base class that establishes a common interface
class Validator(ABC):
    """"Interface for cleaning and validating customer fields"""

    #concrete subclasses must implement their own clean method
    @abstractmethod
    def clean(self, value):
        """clean and return the value"""
        pass

    @abstractmethod
    def validate(self, value):
        """return whether the value is valid"""
        pass

    