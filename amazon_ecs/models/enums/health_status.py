from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HealthStatus(str, Enum):
    """The health status of the container. If health checks aren't configured for this container in its task definition,
    then it reports the health status as UNKNOWN."""

    HEALTHY = "HEALTHY"
    UNHEALTHY = "UNHEALTHY"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


HealthStatusOrStr: TypeAlias = Annotated[HealthStatus | str, open_enum_validator(HealthStatus)]
