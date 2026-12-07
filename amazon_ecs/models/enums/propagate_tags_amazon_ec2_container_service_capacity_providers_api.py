from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PropagateTagsAmazonEc2ContainerServiceCapacityProvidersApi(str, Enum):
    """Determines whether tags from the capacity provider are automatically applied to Amazon ECS Managed Instances.
    This helps with cost allocation and resource management by ensuring consistent tagging across your
    infrastructure."""

    CAPACITY_PROVIDER = "CAPACITY_PROVIDER"
    NONE = "NONE"

    __str__ = str.__str__


PropagateTagsAmazonEc2ContainerServiceCapacityProvidersApiOrStr: TypeAlias = Annotated[
    PropagateTagsAmazonEc2ContainerServiceCapacityProvidersApi | str,
    open_enum_validator(PropagateTagsAmazonEc2ContainerServiceCapacityProvidersApi),
]
