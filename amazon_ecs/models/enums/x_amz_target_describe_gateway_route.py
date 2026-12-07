from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeGatewayRoute(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_GATEWAY_ROUTE = "AmazonEC2ContainerServiceV20141113.DescribeGatewayRoute"

    __str__ = str.__str__


XAmzTargetDescribeGatewayRouteOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeGatewayRoute | str, open_enum_validator(XAmzTargetDescribeGatewayRoute)
]
