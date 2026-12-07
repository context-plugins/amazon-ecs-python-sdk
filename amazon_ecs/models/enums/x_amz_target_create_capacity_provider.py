from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateCapacityProvider(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_CREATE_CAPACITY_PROVIDER = "AmazonEC2ContainerServiceV20141113.CreateCapacityProvider"

    __str__ = str.__str__


XAmzTargetCreateCapacityProviderOrStr: TypeAlias = Annotated[
    XAmzTargetCreateCapacityProvider | str, open_enum_validator(XAmzTargetCreateCapacityProvider)
]
