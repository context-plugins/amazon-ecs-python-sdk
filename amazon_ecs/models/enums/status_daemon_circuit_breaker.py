from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDaemonCircuitBreaker(str, Enum):
    """The circuit breaker status. Amazon ECS is not using the circuit breaker for daemon deployment failures when the
    status is DISABLED."""

    TRIGGERED = "TRIGGERED"
    MONITORING = "MONITORING"
    MONITORING_COMPLETE = "MONITORING_COMPLETE"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusDaemonCircuitBreakerOrStr: TypeAlias = Annotated[
    StatusDaemonCircuitBreaker | str, open_enum_validator(StatusDaemonCircuitBreaker)
]
