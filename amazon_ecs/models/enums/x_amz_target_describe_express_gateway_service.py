from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeExpressGatewayService(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_EXPRESS_GATEWAY_SERVICE = "AmazonEC2ContainerServiceV20141113.DescribeExpressGatewayService"

    __str__ = str.__str__


XAmzTargetDescribeExpressGatewayServiceOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeExpressGatewayService | str, open_enum_validator(XAmzTargetDescribeExpressGatewayService)
]
