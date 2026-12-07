from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListGatewayRoutesRequest(str, Enum):
    ACTIVE = "ACTIVE"
    CREATE_IN_PROGRESS = "CREATE_IN_PROGRESS"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_IN_PROGRESS = "UPDATE_IN_PROGRESS"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETE_IN_PROGRESS = "DELETE_IN_PROGRESS"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusListGatewayRoutesRequestOrStr: TypeAlias = Annotated[
    StatusListGatewayRoutesRequest | str, open_enum_validator(StatusListGatewayRoutesRequest)
]
