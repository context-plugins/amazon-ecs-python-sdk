from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetTypeAmazonEc2ContainerServiceAttributeApi(str, Enum):
    """The type of the target to attach the attribute with. This parameter is required if you use the short form ID for
    a resource instead of the full ARN."""

    CONTAINER_INSTANCE = "container-instance"

    __str__ = str.__str__


TargetTypeAmazonEc2ContainerServiceAttributeApiOrStr: TypeAlias = Annotated[
    TargetTypeAmazonEc2ContainerServiceAttributeApi | str,
    open_enum_validator(TargetTypeAmazonEc2ContainerServiceAttributeApi),
]
