from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttestationPolicyStatus(str, Enum):
    """The status of the attestation policy for the task. This value is present only for tasks that use the
    CONFIDENTIAL_SANDBOX isolation mode."""

    CONFIGURED = "CONFIGURED"

    __str__ = str.__str__


AttestationPolicyStatusOrStr: TypeAlias = Annotated[
    AttestationPolicyStatus | str, open_enum_validator(AttestationPolicyStatus)
]
