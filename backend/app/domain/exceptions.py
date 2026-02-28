"""Domain-specific exceptions."""


class DomainException(Exception):
    """Base exception for all domain errors."""

    def __init__(self, message: str = ""):
        self.message = message
        super().__init__(self.message)


class FileLimitExceeded(DomainException):
    pass


class CandidateNotFound(DomainException):
    pass


class VacancyNotFound(DomainException):
    pass


class AnalysisError(DomainException):
    pass


class DocumentExtractionError(DomainException):
    pass
