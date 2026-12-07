from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateGatewayResponse(str, Enum):
    """The status of the gateway. After a successful update request, the status is UPDATE_IN_PROGRESS."""

    ACTIVE = "ACTIVE"
    UPDATE_IN_PROGRESS = "UPDATE_IN_PROGRESS"
    UPDATE_COMPLETE = "UPDATE_COMPLETE"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusUpdateGatewayResponseOrStr: TypeAlias = Annotated[
    StatusUpdateGatewayResponse | str, open_enum_validator(StatusUpdateGatewayResponse)
]
