from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateContainerInstancesState(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_CONTAINER_INSTANCES_STATE = "AmazonEC2ContainerServiceV20141113.UpdateContainerInstancesState"

    __str__ = str.__str__


XAmzTargetUpdateContainerInstancesStateOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateContainerInstancesState | str, open_enum_validator(XAmzTargetUpdateContainerInstancesState)
]
