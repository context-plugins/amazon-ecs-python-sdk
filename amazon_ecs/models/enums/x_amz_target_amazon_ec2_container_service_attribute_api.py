from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEc2ContainerServiceAttributeApi(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_ATTRIBUTES = "AmazonEC2ContainerServiceV20141113.ListAttributes"

    __str__ = str.__str__


XAmzTargetAmazonEc2ContainerServiceAttributeApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEc2ContainerServiceAttributeApi | str,
    open_enum_validator(XAmzTargetAmazonEc2ContainerServiceAttributeApi),
]
