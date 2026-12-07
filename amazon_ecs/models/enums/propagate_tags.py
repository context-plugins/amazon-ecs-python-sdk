from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PropagateTags(str, Enum):
    """Specifies whether to propagate the tags from the task definition to the task. If no value is specified, the tags
    aren't propagated. Tags can only be propagated to the task during task creation. To add tags to a task after task
    creation, use the TagResource API action. You must set this to a value other than NONE when you use Cost Explorer.
    For more information, see Amazon ECS usage reports in the Amazon Elastic Container Service Developer Guide. The
    default is NONE."""

    TASK_DEFINITION = "TASK_DEFINITION"
    SERVICE = "SERVICE"
    NONE = "NONE"

    __str__ = str.__str__


PropagateTagsOrStr: TypeAlias = Annotated[PropagateTags | str, open_enum_validator(PropagateTags)]
