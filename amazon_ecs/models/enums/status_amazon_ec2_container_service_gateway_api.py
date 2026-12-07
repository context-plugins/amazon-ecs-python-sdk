from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonEc2ContainerServiceGatewayApi(str, Enum):
    """The status of the association. A new association is ACTIVE."""

    ACTIVE = "ACTIVE"
    DISASSOCIATING = "DISASSOCIATING"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusAmazonEc2ContainerServiceGatewayApiOrStr: TypeAlias = Annotated[
    StatusAmazonEc2ContainerServiceGatewayApi | str, open_enum_validator(StatusAmazonEc2ContainerServiceGatewayApi)
]
