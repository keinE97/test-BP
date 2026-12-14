from enum import Enum


class OnboardingStatus(str, Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    MANUAL_REVIEW = "manual_review"
    ADDITIONAL_INFORMATION_REQUIRED = "additional_information_required"
    TECHNICAL_ERROR = "technical_error"