from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeGatewayResources(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_GATEWAY_RESOURCES = "AmazonEC2ContainerServiceV20141113.DescribeGatewayResources"

    __str__ = str.__str__


XAmzTargetDescribeGatewayResourcesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeGatewayResources | str, open_enum_validator(XAmzTargetDescribeGatewayResources)
]
