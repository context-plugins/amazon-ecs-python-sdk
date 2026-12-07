from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonEc2ContainerServiceContainerInstancesApi(str, Enum):
    """The container instance health status."""

    OK = "OK"
    IMPAIRED = "IMPAIRED"
    INSUFFICIENT_DATA = "INSUFFICIENT_DATA"
    INITIALIZING = "INITIALIZING"

    __str__ = str.__str__


StatusAmazonEc2ContainerServiceContainerInstancesApiOrStr: TypeAlias = Annotated[
    StatusAmazonEc2ContainerServiceContainerInstancesApi | str,
    open_enum_validator(StatusAmazonEc2ContainerServiceContainerInstancesApi),
]
