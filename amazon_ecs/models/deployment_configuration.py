from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .canary_configuration import CanaryConfiguration, CanaryConfigurationDict
from .deployment_alarms import DeploymentAlarms, DeploymentAlarmsDict
from .deployment_circuit_breaker import DeploymentCircuitBreaker, DeploymentCircuitBreakerDict
from .deployment_early_success_criteria import DeploymentEarlySuccessCriteria, DeploymentEarlySuccessCriteriaDict
from .deployment_lifecycle_hook import DeploymentLifecycleHook, DeploymentLifecycleHookDict
from .enums.strategy import StrategyOrStr
from .linear_configuration import LinearConfiguration, LinearConfigurationDict


class DeploymentConfiguration(SdkBaseModel):
    deployment_circuit_breaker: Optional[DeploymentCircuitBreaker] = Field(
        default=UNSET, alias="deploymentCircuitBreaker"
    )
    maximum_percent: Optional[int] = Field(default=UNSET, alias="maximumPercent")
    """If a service is using the rolling update (ECS) deployment type, the maximumPercent parameter represents an upper
    limit on the number of your service's tasks that are allowed in the RUNNING or PENDING state during a deployment, as
    a percentage of the desiredCount (rounded down to the nearest integer). This parameter enables you to define the
    deployment batch size. For example, if your service is using the REPLICA service scheduler and has a desiredCount of
    four tasks and a maximumPercent value of 200%, the scheduler may start four new tasks before stopping the four older
    tasks (provided that th"""

    minimum_healthy_percent: Optional[int] = Field(default=UNSET, alias="minimumHealthyPercent")
    """If a service is using the rolling update (ECS) deployment type, the minimumHealthyPercent represents a lower
    limit on the number of your service's tasks that must remain in the RUNNING state during a deployment, as a
    percentage of the desiredCount (rounded up to the nearest integer). This parameter enables you to deploy without
    using additional cluster capacity. For example, if your service has a desiredCount of four tasks and a
    minimumHealthyPercent of 50%, the service scheduler may stop two existing tasks to free up cluster capacity before
    starting two new tasks. If any tasks are unhealthy a"""

    alarms: Optional[DeploymentAlarms] = UNSET
    strategy: Optional[StrategyOrStr] = UNSET
    """The deployment strategy for the service. Choose from these valid values: ROLLING - When you create a service
    which uses the rolling update (ROLLING) deployment strategy, the Amazon ECS service scheduler replaces the currently
    running tasks with new tasks. The number of tasks that Amazon ECS adds or removes from the service during a rolling
    update is controlled by the service deployment configuration. BLUE_GREEN - A blue/green deployment strategy
    (BLUE_GREEN) is a release methodology that reduces downtime and risk by running two identical production
    environments called blue and green. With Amaz"""

    bake_time_in_minutes: Optional[int] = Field(default=UNSET, alias="bakeTimeInMinutes")
    """The time period when both blue and green service revisions are running simultaneously after the production
    traffic has shifted. You must provide this parameter when you use the BLUE_GREEN deployment strategy."""

    lifecycle_hooks: Optional[list[DeploymentLifecycleHook]] = Field(default=UNSET, alias="lifecycleHooks")
    """An array of deployment lifecycle hook objects to run custom logic or pause the deployment at specific stages of
    the deployment lifecycle."""

    linear_configuration: Optional[LinearConfiguration] = Field(default=UNSET, alias="linearConfiguration")
    canary_configuration: Optional[CanaryConfiguration] = Field(default=UNSET, alias="canaryConfiguration")
    early_success_criteria: Optional[DeploymentEarlySuccessCriteria] = Field(
        default=UNSET, alias="earlySuccessCriteria"
    )


class DeploymentConfigurationDict(TypedDict):
    deployment_circuit_breaker: NotRequired[DeploymentCircuitBreakerDict]
    maximum_percent: NotRequired[int]
    minimum_healthy_percent: NotRequired[int]
    alarms: NotRequired[DeploymentAlarmsDict]
    strategy: NotRequired[StrategyOrStr]
    bake_time_in_minutes: NotRequired[int]
    lifecycle_hooks: NotRequired[list[DeploymentLifecycleHookDict]]
    linear_configuration: NotRequired[LinearConfigurationDict]
    canary_configuration: NotRequired[CanaryConfigurationDict]
    early_success_criteria: NotRequired[DeploymentEarlySuccessCriteriaDict]
