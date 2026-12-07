from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonEc2ContainerServiceDaemonApi(str, Enum):
    """The status of the daemon."""

    ACTIVE = "ACTIVE"
    DELETE_IN_PROGRESS = "DELETE_IN_PROGRESS"

    __str__ = str.__str__


StatusAmazonEc2ContainerServiceDaemonApiOrStr: TypeAlias = Annotated[
    StatusAmazonEc2ContainerServiceDaemonApi | str, open_enum_validator(StatusAmazonEc2ContainerServiceDaemonApi)
]
