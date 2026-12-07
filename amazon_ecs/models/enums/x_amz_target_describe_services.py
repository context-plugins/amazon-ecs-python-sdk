from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeServices(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_SERVICES = "AmazonEC2ContainerServiceV20141113.DescribeServices"

    __str__ = str.__str__


XAmzTargetDescribeServicesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeServices | str, open_enum_validator(XAmzTargetDescribeServices)
]
