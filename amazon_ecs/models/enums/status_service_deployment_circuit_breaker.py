from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusServiceDeploymentCircuitBreaker(str, Enum):
    """The circuit breaker status. Amazon ECS is not using the circuit breaker for service deployment failures when the
    status is DISABLED."""

    TRIGGERED = "TRIGGERED"
    MONITORING = "MONITORING"
    MONITORING_COMPLETE = "MONITORING_COMPLETE"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusServiceDeploymentCircuitBreakerOrStr: TypeAlias = Annotated[
    StatusServiceDeploymentCircuitBreaker | str, open_enum_validator(StatusServiceDeploymentCircuitBreaker)
]
