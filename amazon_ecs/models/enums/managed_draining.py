from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ManagedDraining(str, Enum):
    """The managed draining option for the Auto Scaling group capacity provider. When you enable this, Amazon ECS
    manages and gracefully drains the EC2 container instances that are in the Auto Scaling group capacity provider."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


ManagedDrainingOrStr: TypeAlias = Annotated[ManagedDraining | str, open_enum_validator(ManagedDraining)]
