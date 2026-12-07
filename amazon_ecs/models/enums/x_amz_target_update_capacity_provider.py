from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateCapacityProvider(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_CAPACITY_PROVIDER = "AmazonEC2ContainerServiceV20141113.UpdateCapacityProvider"

    __str__ = str.__str__


XAmzTargetUpdateCapacityProviderOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateCapacityProvider | str, open_enum_validator(XAmzTargetUpdateCapacityProvider)
]
