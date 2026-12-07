from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteDaemonResponse(str, Enum):
    """The status of the daemon. After you call DeleteDaemon, the status changes to DELETE_IN_PROGRESS."""

    ACTIVE = "ACTIVE"
    DELETE_IN_PROGRESS = "DELETE_IN_PROGRESS"

    __str__ = str.__str__


StatusDeleteDaemonResponseOrStr: TypeAlias = Annotated[
    StatusDeleteDaemonResponse | str, open_enum_validator(StatusDeleteDaemonResponse)
]
