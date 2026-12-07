from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PropagateTagsRunTaskRequest(str, Enum):
    """Specifies whether to propagate the tags from the task definition to the task. If no value is specified, the tags
    aren't propagated. Tags can only be propagated to the task during task creation. To add tags to a task after task
    creation, use theTagResource API action. An error will be received if you specify the SERVICE option when running a
    task."""

    TASK_DEFINITION = "TASK_DEFINITION"
    SERVICE = "SERVICE"
    NONE = "NONE"

    __str__ = str.__str__


PropagateTagsRunTaskRequestOrStr: TypeAlias = Annotated[
    PropagateTagsRunTaskRequest | str, open_enum_validator(PropagateTagsRunTaskRequest)
]
