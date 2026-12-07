from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .threshold_configuration import ThresholdConfiguration, ThresholdConfigurationDict


class DeploymentCircuitBreaker(SdkBaseModel):
    enable: bool
    """Determines whether to use the deployment circuit breaker logic for the service."""

    rollback: bool
    """Determines whether to configure Amazon ECS to roll back the service if a service deployment fails. If rollback is
    on, when a service deployment fails, the service is rolled back to the last deployment that completed
    successfully."""

    reset_on_healthy_task: Optional[bool] = Field(default=UNSET, alias="resetOnHealthyTask")
    """Specifies whether the deployment circuit breaker resets its failure count when a task reaches a healthy state.
    When set to true, a task that reaches a healthy state resets the failure count to 0. When set to false, Amazon ECS
    does not reset the failure count. The default is true."""

    threshold_configuration: Optional[ThresholdConfiguration] = Field(default=UNSET, alias="thresholdConfiguration")


class DeploymentCircuitBreakerDict(TypedDict):
    enable: bool
    rollback: bool
    reset_on_healthy_task: NotRequired[bool]
    threshold_configuration: NotRequired[ThresholdConfigurationDict]
