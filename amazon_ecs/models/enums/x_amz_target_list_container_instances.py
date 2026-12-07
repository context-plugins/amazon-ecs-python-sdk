from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListContainerInstances(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_CONTAINER_INSTANCES = "AmazonEC2ContainerServiceV20141113.ListContainerInstances"

    __str__ = str.__str__


XAmzTargetListContainerInstancesOrStr: TypeAlias = Annotated[
    XAmzTargetListContainerInstances | str, open_enum_validator(XAmzTargetListContainerInstances)
]
