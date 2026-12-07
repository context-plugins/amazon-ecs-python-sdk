from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusPending(str, Enum):
    """The status of the daemon deployment."""

    PENDING = "PENDING"
    SUCCESSFUL = "SUCCESSFUL"
    STOPPED = "STOPPED"
    STOP_REQUESTED = "STOP_REQUESTED"
    IN_PROGRESS = "IN_PROGRESS"
    ROLLBACK_IN_PROGRESS = "ROLLBACK_IN_PROGRESS"
    ROLLBACK_SUCCESSFUL = "ROLLBACK_SUCCESSFUL"
    ROLLBACK_FAILED = "ROLLBACK_FAILED"

    __str__ = str.__str__


StatusPendingOrStr: TypeAlias = Annotated[StatusPending | str, open_enum_validator(StatusPending)]
