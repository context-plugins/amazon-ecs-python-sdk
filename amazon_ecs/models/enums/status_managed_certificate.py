from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusManagedCertificate(str, Enum):
    """The status of the ACM; certificate."""

    PROVISIONING = "PROVISIONING"
    ACTIVE = "ACTIVE"
    DEPROVISIONING = "DEPROVISIONING"
    DELETED = "DELETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusManagedCertificateOrStr: TypeAlias = Annotated[
    StatusManagedCertificate | str, open_enum_validator(StatusManagedCertificate)
]
