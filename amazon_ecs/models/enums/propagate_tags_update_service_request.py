from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PropagateTagsUpdateServiceRequest(str, Enum):
    """Determines whether to propagate the tags from the task definition or the service to the task. If no value is
    specified, the tags aren't propagated. Only tasks launched after the update will reflect the update. To update the
    tags on all tasks, set forceNewDeployment to true, so that Amazon ECS starts new tasks with the updated tags. This
    parameter doesn't trigger a new service deployment."""

    TASK_DEFINITION = "TASK_DEFINITION"
    SERVICE = "SERVICE"
    NONE = "NONE"

    __str__ = str.__str__


PropagateTagsUpdateServiceRequestOrStr: TypeAlias = Annotated[
    PropagateTagsUpdateServiceRequest | str, open_enum_validator(PropagateTagsUpdateServiceRequest)
]
