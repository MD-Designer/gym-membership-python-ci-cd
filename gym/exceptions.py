
class GymError(Exception):
    """Base exception for gym application."""


class InvalidMemberDataError(GymError):
    """Raised when member data is invalid."""


class MemberNotFoundError(GymError):
    """Raised when a member does not exist."""


class DuplicateMemberError(GymError):
    """Raised when a member already exists."""


class InsufficientSessionsError(GymError):
    """Raised when a member has no remaining sessions."""
