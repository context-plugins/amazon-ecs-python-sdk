from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDisassociateGatewayFromClusterResponse(str, Enum):
    """The status of the association. After a successful request, the status is DISASSOCIATING until all routes are
    removed, after which the association is deleted."""

    ACTIVE = "ACTIVE"
    DISASSOCIATING = "DISASSOCIATING"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusDisassociateGatewayFromClusterResponseOrStr: TypeAlias = Annotated[
    StatusDisassociateGatewayFromClusterResponse | str,
    open_enum_validator(StatusDisassociateGatewayFromClusterResponse),
]
