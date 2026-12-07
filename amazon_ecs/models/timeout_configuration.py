from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TimeoutConfiguration(SdkBaseModel):
    idle_timeout_seconds: Optional[int] = Field(default=UNSET, alias="idleTimeoutSeconds")
    """The amount of time in seconds a connection will stay active while idle. A value of 0 can be set to disable
    idleTimeout. The idleTimeout default for HTTP/HTTP2/GRPC is 5 minutes. The idleTimeout default for TCP is 1 hour."""

    per_request_timeout_seconds: Optional[int] = Field(default=UNSET, alias="perRequestTimeoutSeconds")
    """The amount of time waiting for the upstream to respond with a complete response per request. A value of 0 can be
    set to disable perRequestTimeout. perRequestTimeout can only be set if Service Connect appProtocol isn't TCP. Only
    idleTimeout is allowed for TCP appProtocol."""


class TimeoutConfigurationDict(TypedDict):
    idle_timeout_seconds: NotRequired[int]
    per_request_timeout_seconds: NotRequired[int]
