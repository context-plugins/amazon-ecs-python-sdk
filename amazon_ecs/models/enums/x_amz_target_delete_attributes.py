from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteAttributes(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_ATTRIBUTES = "AmazonEC2ContainerServiceV20141113.DeleteAttributes"

    __str__ = str.__str__


XAmzTargetDeleteAttributesOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteAttributes | str, open_enum_validator(XAmzTargetDeleteAttributes)
]
