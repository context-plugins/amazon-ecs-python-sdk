from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDaemonTaskDefinitionSummary(str, Enum):
    """The status of the daemon task definition."""

    ACTIVE = "ACTIVE"
    DELETE_IN_PROGRESS = "DELETE_IN_PROGRESS"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusDaemonTaskDefinitionSummaryOrStr: TypeAlias = Annotated[
    StatusDaemonTaskDefinitionSummary | str, open_enum_validator(StatusDaemonTaskDefinitionSummary)
]
