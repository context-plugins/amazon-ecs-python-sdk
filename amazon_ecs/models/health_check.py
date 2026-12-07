from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HealthCheck(SdkBaseModel):
    command: list[str]
    """A string array representing the command that the container runs to determine if it is healthy. The string array
    must start with CMD to run the command arguments directly, or CMD-SHELL to run the command with the container's
    default shell. When you use the Amazon Web Services Management Console JSON panel, the Command Line Interface, or
    the APIs, enclose the list of commands in double quotes and brackets. [ "CMD-SHELL", "curl -f http://localhost/ ||
    exit 1" ] You don't include the double quotes and brackets when you use the Amazon Web Services Management Console.
    CMD-SHELL, curl -f http://local"""

    interval: Optional[int] = UNSET
    """The time period in seconds between each health check execution. You may specify between 5 and 300 seconds. The
    default value is 30 seconds. This value applies only when you specify a command."""

    timeout: Optional[int] = UNSET
    """The time period in seconds to wait for a health check to succeed before it is considered a failure. You may
    specify between 2 and 60 seconds. The default value is 5. This value applies only when you specify a command."""

    retries: Optional[int] = UNSET
    """The number of times to retry a failed health check before the container is considered unhealthy. You may specify
    between 1 and 10 retries. The default value is 3. This value applies only when you specify a command."""

    start_period: Optional[int] = Field(default=UNSET, alias="startPeriod")
    """The optional grace period to provide containers time to bootstrap before failed health checks count towards the
    maximum number of retries. You can specify between 0 and 300 seconds. By default, the startPeriod is off. This value
    applies only when you specify a command. If a health check succeeds within the startPeriod, then the container is
    considered healthy and any subsequent failures count toward the maximum number of retries."""


class HealthCheckDict(TypedDict):
    command: list[str]
    interval: NotRequired[int]
    timeout: NotRequired[int]
    retries: NotRequired[int]
    start_period: NotRequired[int]
