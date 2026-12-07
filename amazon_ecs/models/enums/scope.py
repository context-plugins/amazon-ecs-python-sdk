from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Scope(str, Enum):
    """The scope for the Docker volume that determines its lifecycle. Docker volumes that are scoped to a task are
    automatically provisioned when the task starts and destroyed when the task stops. Docker volumes that are scoped as
    shared persist after the task stops."""

    TASK = "task"
    SHARED = "shared"

    __str__ = str.__str__


ScopeOrStr: TypeAlias = Annotated[Scope | str, open_enum_validator(Scope)]
