from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeGateway(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_GATEWAY = "AmazonEC2ContainerServiceV20141113.DescribeGateway"

    __str__ = str.__str__


XAmzTargetDescribeGatewayOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeGateway | str, open_enum_validator(XAmzTargetDescribeGateway)
]
