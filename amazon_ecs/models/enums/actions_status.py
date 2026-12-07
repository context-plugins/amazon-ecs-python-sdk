from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionsStatus(str, Enum):
    """The status of auto repair actions for the capacity provider. When set to ENABLED, Amazon ECS automatically
    replaces container instances with an IMPAIRED health status. When set to DISABLED, Amazon ECS still monitors
    container instance health but does not automatically replace impaired instances."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


ActionsStatusOrStr: TypeAlias = Annotated[ActionsStatus | str, open_enum_validator(ActionsStatus)]
