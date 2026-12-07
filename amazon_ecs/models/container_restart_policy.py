from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContainerRestartPolicy(SdkBaseModel):
    enabled: bool
    """Specifies whether a restart policy is enabled for the container."""

    ignored_exit_codes: Optional[list[int]] = Field(default=UNSET, alias="ignoredExitCodes")
    """A list of exit codes that Amazon ECS will ignore and not attempt a restart on. You can specify a maximum of 50
    container exit codes. By default, Amazon ECS does not ignore any exit codes."""

    restart_attempt_period: Optional[int] = Field(default=UNSET, alias="restartAttemptPeriod")
    """A period of time (in seconds) that the container must run for before a restart can be attempted. A container can
    be restarted only once every restartAttemptPeriod seconds. If a container isn't able to run for this time period and
    exits early, it will not be restarted. You can set a minimum restartAttemptPeriod of 60 seconds and a maximum
    restartAttemptPeriod of 1800 seconds. By default, a container must run for 300 seconds before it can be
    restarted."""


class ContainerRestartPolicyDict(TypedDict):
    enabled: bool
    ignored_exit_codes: NotRequired[list[int]]
    restart_attempt_period: NotRequired[int]
