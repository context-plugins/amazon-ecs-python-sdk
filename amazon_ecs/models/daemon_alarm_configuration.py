from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DaemonAlarmConfiguration(SdkBaseModel):
    alarm_names: Optional[list[str]] = Field(default=UNSET, alias="alarmNames")
    """The CloudWatch alarm names to monitor during a daemon deployment."""

    enable: Optional[bool] = UNSET
    """Determines whether to use the CloudWatch alarm option in the daemon deployment process. The default value is
    false."""


class DaemonAlarmConfigurationDict(TypedDict):
    alarm_names: NotRequired[list[str]]
    enable: NotRequired[bool]
