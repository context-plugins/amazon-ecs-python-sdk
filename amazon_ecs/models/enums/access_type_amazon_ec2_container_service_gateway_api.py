from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccessTypeAmazonEc2ContainerServiceGatewayApi(str, Enum):
    """Specifies whether the gateway is publicly accessible (PUBLIC) or private (PRIVATE). The gateway derives this
    value from its scheme when you create the gateway, and the value is immutable."""

    PUBLIC = "PUBLIC"
    PRIVATE = "PRIVATE"

    __str__ = str.__str__


AccessTypeAmazonEc2ContainerServiceGatewayApiOrStr: TypeAlias = Annotated[
    AccessTypeAmazonEc2ContainerServiceGatewayApi | str,
    open_enum_validator(AccessTypeAmazonEc2ContainerServiceGatewayApi),
]
