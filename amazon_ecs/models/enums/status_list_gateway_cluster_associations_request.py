from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListGatewayClusterAssociationsRequest(str, Enum):
    ACTIVE = "ACTIVE"
    DISASSOCIATING = "DISASSOCIATING"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusListGatewayClusterAssociationsRequestOrStr: TypeAlias = Annotated[
    StatusListGatewayClusterAssociationsRequest | str, open_enum_validator(StatusListGatewayClusterAssociationsRequest)
]
