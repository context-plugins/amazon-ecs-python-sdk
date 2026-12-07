from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccessTypeAmazonEc2ContainerServiceExpressGatewayServiceApi(str, Enum):
    """The type of access to the endpoint for the Express service."""

    PUBLIC = "PUBLIC"
    PRIVATE = "PRIVATE"

    __str__ = str.__str__


AccessTypeAmazonEc2ContainerServiceExpressGatewayServiceApiOrStr: TypeAlias = Annotated[
    AccessTypeAmazonEc2ContainerServiceExpressGatewayServiceApi | str,
    open_enum_validator(AccessTypeAmazonEc2ContainerServiceExpressGatewayServiceApi),
]
