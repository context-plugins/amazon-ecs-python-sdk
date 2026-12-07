from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonEc2ContainerServiceDaemonTaskDefinitionApi(str, Enum):
    """The status of the daemon task definition. The valid values are ACTIVE, DELETE_IN_PROGRESS, and DELETED."""

    ACTIVE = "ACTIVE"
    DELETE_IN_PROGRESS = "DELETE_IN_PROGRESS"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusAmazonEc2ContainerServiceDaemonTaskDefinitionApiOrStr: TypeAlias = Annotated[
    StatusAmazonEc2ContainerServiceDaemonTaskDefinitionApi | str,
    open_enum_validator(StatusAmazonEc2ContainerServiceDaemonTaskDefinitionApi),
]
