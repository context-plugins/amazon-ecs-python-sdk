from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_daemon_deployment_alarms import StatusDaemonDeploymentAlarmsOrStr


class DaemonDeploymentAlarms(SdkBaseModel):
    status: Optional[StatusDaemonDeploymentAlarmsOrStr] = UNSET
    """The status of the alarms check. Amazon ECS is not using alarms for daemon deployment failures when the status is
    DISABLED."""

    alarm_names: Optional[list[str]] = Field(default=UNSET, alias="alarmNames")
    """The name of the CloudWatch alarms that determine when a daemon deployment failed."""

    triggered_alarm_names: Optional[list[str]] = Field(default=UNSET, alias="triggeredAlarmNames")
    """One or more CloudWatch alarm names that have been triggered during the daemon deployment."""


class DaemonDeploymentAlarmsDict(TypedDict):
    status: NotRequired[StatusDaemonDeploymentAlarmsOrStr]
    alarm_names: NotRequired[list[str]]
    triggered_alarm_names: NotRequired[list[str]]
