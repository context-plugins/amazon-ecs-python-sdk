from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListGatewaysRequest(str, Enum):
    ACTIVE = "ACTIVE"
    UPDATE_IN_PROGRESS = "UPDATE_IN_PROGRESS"
    UPDATE_COMPLETE = "UPDATE_COMPLETE"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusListGatewaysRequestOrStr: TypeAlias = Annotated[
    StatusListGatewaysRequest | str, open_enum_validator(StatusListGatewaysRequest)
]
