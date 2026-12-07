from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListDaemonTaskDefinitionsRequest(str, Enum):
    """The daemon task definition status to filter the ListDaemonTaskDefinitions results with. By default, only ACTIVE
    daemon task definitions are listed. If you set this parameter to DELETE_IN_PROGRESS, only daemon task definitions
    that are in the process of being deleted are listed. If you set this parameter to ALL, all daemon task definitions
    are listed regardless of status."""

    ACTIVE = "ACTIVE"
    DELETE_IN_PROGRESS = "DELETE_IN_PROGRESS"
    ALL = "ALL"

    __str__ = str.__str__


StatusListDaemonTaskDefinitionsRequestOrStr: TypeAlias = Annotated[
    StatusListDaemonTaskDefinitionsRequest | str, open_enum_validator(StatusListDaemonTaskDefinitionsRequest)
]
