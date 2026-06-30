# base exception
class LibraryError(Exception):
    """Base class for all library-related errors."""
    pass


# Book exceptions
class BookError(LibraryError):
    pass


class BookNotFoundError(BookError):
    pass


class BookAlreadyExistsError(BookError):
    pass


class BookUnavailableError(BookError):
    pass


class InvalidBookDataError(BookError):
    pass


# Member exceptions
class MemberError(LibraryError):
    pass


class MemberNotFoundError(MemberError):
    pass


class MemberAlreadyExistsError(MemberError):
    pass


class InvalidMemberDataError(MemberError):
    pass

class InvalidMemberFineError(MemberError):
    pass


# Loan exceptions
class LoanError(LibraryError):
    pass


class LoanNotFoundError(LoanError):
    pass


class BookAlreadyBorrowedError(LoanError):
    pass


class LoanLimitExceededError(LoanError):
    pass


class BookReturnLateError(LoanError):
    pass