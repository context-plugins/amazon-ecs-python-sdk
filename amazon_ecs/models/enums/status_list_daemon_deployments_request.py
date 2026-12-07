from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListDaemonDeploymentsRequest(str, Enum):
    PENDING = "PENDING"
    SUCCESSFUL = "SUCCESSFUL"
    STOPPED = "STOPPED"
    STOP_REQUESTED = "STOP_REQUESTED"
    IN_PROGRESS = "IN_PROGRESS"
    ROLLBACK_IN_PROGRESS = "ROLLBACK_IN_PROGRESS"
    ROLLBACK_SUCCESSFUL = "ROLLBACK_SUCCESSFUL"
    ROLLBACK_FAILED = "ROLLBACK_FAILED"

    __str__ = str.__str__


StatusListDaemonDeploymentsRequestOrStr: TypeAlias = Annotated[
    StatusListDaemonDeploymentsRequest | str, open_enum_validator(StatusListDaemonDeploymentsRequest)
]
