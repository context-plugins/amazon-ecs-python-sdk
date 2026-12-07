from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DesiredStatus(str, Enum):
    """The task desired status to use when filtering the ListTasks results. Specifying a desiredStatus of STOPPED limits
    the results to tasks that Amazon ECS has set the desired status to STOPPED. This can be useful for debugging tasks
    that aren't starting properly or have died or finished. The default status filter is RUNNING, which shows tasks that
    Amazon ECS has set the desired status to RUNNING. Although you can filter results based on a desired status of
    PENDING, this doesn't return any results. Amazon ECS never sets the desired status of a task to that value (only a
    task's lastStatus may have a"""

    RUNNING = "RUNNING"
    PENDING = "PENDING"
    STOPPED = "STOPPED"

    __str__ = str.__str__


DesiredStatusOrStr: TypeAlias = Annotated[DesiredStatus | str, open_enum_validator(DesiredStatus)]
