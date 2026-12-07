from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_service_deployment_alarms import StatusServiceDeploymentAlarmsOrStr


class ServiceDeploymentAlarms(SdkBaseModel):
    status: Optional[StatusServiceDeploymentAlarmsOrStr] = UNSET
    """The status of the alarms check. Amazon ECS is not using alarms for service deployment failures when the status is
    DISABLED."""

    alarm_names: Optional[list[str]] = Field(default=UNSET, alias="alarmNames")
    """The name of the CloudWatch alarms that determine when a service deployment failed. A "," separates the alarms."""

    triggered_alarm_names: Optional[list[str]] = Field(default=UNSET, alias="triggeredAlarmNames")
    """One or more CloudWatch alarm names that have been triggered during the service deployment. A "," separates the
    alarm names."""


class ServiceDeploymentAlarmsDict(TypedDict):
    status: NotRequired[StatusServiceDeploymentAlarmsOrStr]
    alarm_names: NotRequired[list[str]]
    triggered_alarm_names: NotRequired[list[str]]
