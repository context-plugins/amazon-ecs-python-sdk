from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_service_deployment_circuit_breaker import StatusServiceDeploymentCircuitBreakerOrStr


class ServiceDeploymentCircuitBreaker(SdkBaseModel):
    status: Optional[StatusServiceDeploymentCircuitBreakerOrStr] = UNSET
    """The circuit breaker status. Amazon ECS is not using the circuit breaker for service deployment failures when the
    status is DISABLED."""

    failure_count: Optional[int] = Field(default=UNSET, alias="failureCount")
    """The number of times the circuit breaker detected a service deploymeny failure."""

    threshold: Optional[int] = UNSET
    """The threshhold which determines that the service deployment failed. The deployment circuit breaker calculates the
    threshold value, and then uses the value to determine when to move the deployment to a FAILED state. The deployment
    circuit breaker has a minimum threshold of 3 and a maximum threshold of 200. and uses the values in the following
    formula to determine the deployment failure. 0.5 * desired task count"""


class ServiceDeploymentCircuitBreakerDict(TypedDict):
    status: NotRequired[StatusServiceDeploymentCircuitBreakerOrStr]
    failure_count: NotRequired[int]
    threshold: NotRequired[int]
