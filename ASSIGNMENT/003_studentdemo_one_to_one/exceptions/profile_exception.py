class ProfileNotFoundException(Exception):
    def __init__(self, message="Student profile not found"):
        super().__init__(message)
        self.message = message
