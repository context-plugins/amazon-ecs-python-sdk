from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCreateGatewayResponse(str, Enum):
    """The status of the gateway. A newly created gateway is always ACTIVE."""

    ACTIVE = "ACTIVE"
    UPDATE_IN_PROGRESS = "UPDATE_IN_PROGRESS"
    UPDATE_COMPLETE = "UPDATE_COMPLETE"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusCreateGatewayResponseOrStr: TypeAlias = Annotated[
    StatusCreateGatewayResponse | str, open_enum_validator(StatusCreateGatewayResponse)
]
