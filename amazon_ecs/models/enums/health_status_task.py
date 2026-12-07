from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HealthStatusTask(str, Enum):
    """The health status for the task. It's determined by the health of the essential containers in the task. If all
    essential containers in the task are reporting as HEALTHY, the task status also reports as HEALTHY. If any essential
    containers in the task are reporting as UNHEALTHY or UNKNOWN, the task status also reports as UNHEALTHY or UNKNOWN.
    The Amazon ECS container agent doesn't monitor or report on Docker health checks that are embedded in a container
    image and not specified in the container definition. For example, this includes those specified in a parent image or
    from the image's Dockerfil"""

    HEALTHY = "HEALTHY"
    UNHEALTHY = "UNHEALTHY"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


HealthStatusTaskOrStr: TypeAlias = Annotated[HealthStatusTask | str, open_enum_validator(HealthStatusTask)]
