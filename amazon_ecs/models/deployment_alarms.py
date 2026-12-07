from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeploymentAlarms(SdkBaseModel):
    alarm_names: list[str] = Field(alias="alarmNames")
    """One or more CloudWatch alarm names. Use a "," to separate the alarms."""

    rollback: bool
    """Determines whether to configure Amazon ECS to roll back the service if a service deployment fails. If rollback is
    used, when a service deployment fails, the service is rolled back to the last deployment that completed
    successfully."""

    enable: bool
    """Determines whether to use the CloudWatch alarm option in the service deployment process."""


class DeploymentAlarmsDict(TypedDict):
    alarm_names: list[str]
    rollback: bool
    enable: bool
