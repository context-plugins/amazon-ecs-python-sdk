from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_daemon_circuit_breaker import StatusDaemonCircuitBreakerOrStr


class DaemonCircuitBreaker(SdkBaseModel):
    failure_count: Optional[int] = Field(default=UNSET, alias="failureCount")
    """The number of times the circuit breaker detected a daemon deployment failure."""

    status: Optional[StatusDaemonCircuitBreakerOrStr] = UNSET
    """The circuit breaker status. Amazon ECS is not using the circuit breaker for daemon deployment failures when the
    status is DISABLED."""

    threshold: Optional[int] = UNSET
    """The threshold which determines that the daemon deployment failed."""


class DaemonCircuitBreakerDict(TypedDict):
    failure_count: NotRequired[int]
    status: NotRequired[StatusDaemonCircuitBreakerOrStr]
    threshold: NotRequired[int]
