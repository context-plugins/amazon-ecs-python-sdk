from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutAttributes(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_PUT_ATTRIBUTES = "AmazonEC2ContainerServiceV20141113.PutAttributes"

    __str__ = str.__str__


XAmzTargetPutAttributesOrStr: TypeAlias = Annotated[
    XAmzTargetPutAttributes | str, open_enum_validator(XAmzTargetPutAttributes)
]
