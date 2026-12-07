from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListTaskDefinitionsRequest(str, Enum):
    """The task definition status to filter the ListTaskDefinitions results with. By default, only ACTIVE task
    definitions are listed. By setting this parameter to INACTIVE, you can view task definitions that are INACTIVE as
    long as an active task or service still references them. If you paginate the resulting output, be sure to keep the
    status value constant in each subsequent request."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    DELETE_IN_PROGRESS = "DELETE_IN_PROGRESS"

    __str__ = str.__str__


StatusListTaskDefinitionsRequestOrStr: TypeAlias = Annotated[
    StatusListTaskDefinitionsRequest | str, open_enum_validator(StatusListTaskDefinitionsRequest)
]
