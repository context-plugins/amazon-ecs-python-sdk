from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExpressGatewayServiceAwsLogsConfiguration(SdkBaseModel):
    log_group: str = Field(alias="logGroup")
    """The name of the CloudWatch Logs log group to send container logs to."""

    log_stream_prefix: str = Field(alias="logStreamPrefix")
    """The prefix for the CloudWatch Logs log stream names. The default for an Express service is ecs."""


class ExpressGatewayServiceAwsLogsConfigurationDict(TypedDict):
    log_group: str
    log_stream_prefix: str
