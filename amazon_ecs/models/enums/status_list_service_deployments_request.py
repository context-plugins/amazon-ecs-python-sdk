from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListServiceDeploymentsRequest(str, Enum):
    PENDING = "PENDING"
    SUCCESSFUL = "SUCCESSFUL"
    STOPPED = "STOPPED"
    STOP_REQUESTED = "STOP_REQUESTED"
    IN_PROGRESS = "IN_PROGRESS"
    ROLLBACK_REQUESTED = "ROLLBACK_REQUESTED"
    ROLLBACK_IN_PROGRESS = "ROLLBACK_IN_PROGRESS"
    ROLLBACK_SUCCESSFUL = "ROLLBACK_SUCCESSFUL"
    ROLLBACK_FAILED = "ROLLBACK_FAILED"

    __str__ = str.__str__


StatusListServiceDeploymentsRequestOrStr: TypeAlias = Annotated[
    StatusListServiceDeploymentsRequest | str, open_enum_validator(StatusListServiceDeploymentsRequest)
]
