from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonEc2ContainerServiceContainerInstancesApi(str, Enum):
    """The type of container instance health status that was verified."""

    CONTAINER_RUNTIME = "CONTAINER_RUNTIME"
    ACCELERATED_COMPUTE = "ACCELERATED_COMPUTE"
    DAEMON = "DAEMON"
    AGENT_CONNECTIVITY = "AGENT_CONNECTIVITY"

    __str__ = str.__str__


TypeAmazonEc2ContainerServiceContainerInstancesApiOrStr: TypeAlias = Annotated[
    TypeAmazonEc2ContainerServiceContainerInstancesApi | str,
    open_enum_validator(TypeAmazonEc2ContainerServiceContainerInstancesApi),
]
