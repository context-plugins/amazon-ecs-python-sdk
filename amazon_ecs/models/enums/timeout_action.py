from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TimeoutAction(str, Enum):
    """The action Amazon ECS takes when the lifecycle hook times out. Valid values are CONTINUE and ROLLBACK."""

    ROLLBACK = "ROLLBACK"
    CONTINUE = "CONTINUE"

    __str__ = str.__str__


TimeoutActionOrStr: TypeAlias = Annotated[TimeoutAction | str, open_enum_validator(TimeoutAction)]
