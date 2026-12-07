from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteCapacityProvider(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_CAPACITY_PROVIDER = "AmazonEC2ContainerServiceV20141113.DeleteCapacityProvider"

    __str__ = str.__str__


XAmzTargetDeleteCapacityProviderOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteCapacityProvider | str, open_enum_validator(XAmzTargetDeleteCapacityProvider)
]
