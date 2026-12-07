from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PropagateTagsService(str, Enum):
    """Determines whether to propagate the tags from the task definition or the service to the task. If no value is
    specified, the tags aren't propagated."""

    TASK_DEFINITION = "TASK_DEFINITION"
    SERVICE = "SERVICE"
    NONE = "NONE"

    __str__ = str.__str__


PropagateTagsServiceOrStr: TypeAlias = Annotated[PropagateTagsService | str, open_enum_validator(PropagateTagsService)]
