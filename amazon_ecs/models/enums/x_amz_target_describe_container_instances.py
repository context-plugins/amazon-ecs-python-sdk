from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeContainerInstances(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_CONTAINER_INSTANCES = "AmazonEC2ContainerServiceV20141113.DescribeContainerInstances"

    __str__ = str.__str__


XAmzTargetDescribeContainerInstancesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeContainerInstances | str, open_enum_validator(XAmzTargetDescribeContainerInstances)
]
