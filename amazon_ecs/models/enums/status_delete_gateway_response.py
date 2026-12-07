from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteGatewayResponse(str, Enum):
    """The status of the gateway. After a successful delete, the status is DELETED."""

    ACTIVE = "ACTIVE"
    UPDATE_IN_PROGRESS = "UPDATE_IN_PROGRESS"
    UPDATE_COMPLETE = "UPDATE_COMPLETE"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusDeleteGatewayResponseOrStr: TypeAlias = Annotated[
    StatusDeleteGatewayResponse | str, open_enum_validator(StatusDeleteGatewayResponse)
]
