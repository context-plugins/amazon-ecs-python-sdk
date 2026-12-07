from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonEc2ContainerServiceDaemonTaskDefinitionApi(str, Enum):
    """The log router to use. The valid values are fluentd or fluentbit."""

    FLUENTD = "fluentd"
    FLUENTBIT = "fluentbit"

    __str__ = str.__str__


TypeAmazonEc2ContainerServiceDaemonTaskDefinitionApiOrStr: TypeAlias = Annotated[
    TypeAmazonEc2ContainerServiceDaemonTaskDefinitionApi | str,
    open_enum_validator(TypeAmazonEc2ContainerServiceDaemonTaskDefinitionApi),
]
