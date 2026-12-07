from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRegisterContainerInstance(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_REGISTER_CONTAINER_INSTANCE = "AmazonEC2ContainerServiceV20141113.RegisterContainerInstance"

    __str__ = str.__str__


XAmzTargetRegisterContainerInstanceOrStr: TypeAlias = Annotated[
    XAmzTargetRegisterContainerInstance | str, open_enum_validator(XAmzTargetRegisterContainerInstance)
]
