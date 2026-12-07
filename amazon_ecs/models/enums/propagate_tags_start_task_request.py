from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PropagateTagsStartTaskRequest(str, Enum):
    """Specifies whether to propagate the tags from the task definition or the service to the task. If no value is
    specified, the tags aren't propagated."""

    TASK_DEFINITION = "TASK_DEFINITION"
    SERVICE = "SERVICE"
    NONE = "NONE"

    __str__ = str.__str__


PropagateTagsStartTaskRequestOrStr: TypeAlias = Annotated[
    PropagateTagsStartTaskRequest | str, open_enum_validator(PropagateTagsStartTaskRequest)
]
