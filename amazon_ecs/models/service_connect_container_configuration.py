from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_level import LogLevelOrStr


class ServiceConnectContainerConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    log_level: Optional[LogLevelOrStr] = Field(default=UNSET, alias="logLevel")
    """The log level of the Service Connect proxy container. Set the log level to debug to collect more detailed proxy
    logs when you troubleshoot connectivity issues between services, and set it back to info when you finish. Debug
    logging increases the volume of logs that the proxy container writes. If you don't specify a log level, the default
    is info."""


class ServiceConnectContainerConfigurationDict(TypedDict):
    log_level: NotRequired[LogLevelOrStr]
