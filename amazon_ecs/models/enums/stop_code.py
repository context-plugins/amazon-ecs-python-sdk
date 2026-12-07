from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StopCode(str, Enum):
    """The stop code indicating why a task was stopped. The stoppedReason might contain additional details. For more
    information about stop code, see Stopped tasks error codes in the Amazon ECS Developer Guide."""

    TASK_FAILED_TO_START = "TaskFailedToStart"
    ESSENTIAL_CONTAINER_EXITED = "EssentialContainerExited"
    USER_INITIATED = "UserInitiated"
    SERVICE_SCHEDULER_INITIATED = "ServiceSchedulerInitiated"
    SPOT_INTERRUPTION = "SpotInterruption"
    TERMINATION_NOTICE = "TerminationNotice"
    INFRASTRUCTURE_HEALTH = "InfrastructureHealth"

    __str__ = str.__str__


StopCodeOrStr: TypeAlias = Annotated[StopCode | str, open_enum_validator(StopCode)]
