from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameAmazonEc2ContainerServiceTasksApi(str, Enum):
    """The name of the managed agent. When the execute command feature is turned on, the managed agent name is
    ExecuteCommandAgent."""

    EXECUTE_COMMAND_AGENT = "ExecuteCommandAgent"

    __str__ = str.__str__


NameAmazonEc2ContainerServiceTasksApiOrStr: TypeAlias = Annotated[
    NameAmazonEc2ContainerServiceTasksApi | str, open_enum_validator(NameAmazonEc2ContainerServiceTasksApi)
]
