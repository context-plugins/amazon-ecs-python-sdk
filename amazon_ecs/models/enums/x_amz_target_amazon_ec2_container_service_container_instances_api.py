from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEc2ContainerServiceContainerInstancesApi(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DEREGISTER_CONTAINER_INSTANCE = "AmazonEC2ContainerServiceV20141113.DeregisterContainerInstance"

    __str__ = str.__str__


XAmzTargetAmazonEc2ContainerServiceContainerInstancesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEc2ContainerServiceContainerInstancesApi | str,
    open_enum_validator(XAmzTargetAmazonEc2ContainerServiceContainerInstancesApi),
]
