from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IncludeAmazonEc2ContainerServiceContainerInstancesApi(str, Enum):
    TAGS = "TAGS"
    CONTAINER_INSTANCE_HEALTH = "CONTAINER_INSTANCE_HEALTH"

    __str__ = str.__str__


IncludeAmazonEc2ContainerServiceContainerInstancesApiOrStr: TypeAlias = Annotated[
    IncludeAmazonEc2ContainerServiceContainerInstancesApi | str,
    open_enum_validator(IncludeAmazonEc2ContainerServiceContainerInstancesApi),
]
