class StudentNotFoundException(Exception):
    def __init__(self, message="Student not found"):
        super().__init__(message)
        self.message = message

class StudentAlreadyHasProfileException(Exception):
    def __init__(self, message="This student already has a profile"):
        super().__init__(message)
        self.message = message
