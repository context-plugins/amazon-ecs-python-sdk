from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonEc2ContainerServiceTaskDefinitionsApi(str, Enum):
    """The status of the task definition."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    DELETE_IN_PROGRESS = "DELETE_IN_PROGRESS"

    __str__ = str.__str__


StatusAmazonEc2ContainerServiceTaskDefinitionsApiOrStr: TypeAlias = Annotated[
    StatusAmazonEc2ContainerServiceTaskDefinitionsApi | str,
    open_enum_validator(StatusAmazonEc2ContainerServiceTaskDefinitionsApi),
]
