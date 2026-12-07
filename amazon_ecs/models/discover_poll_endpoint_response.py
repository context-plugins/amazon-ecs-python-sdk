from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DiscoverPollEndpointResponse(SdkBaseModel):
    endpoint: Optional[str] = UNSET
    """The endpoint for the Amazon ECS agent to poll."""

    telemetry_endpoint: Optional[str] = Field(default=UNSET, alias="telemetryEndpoint")
    """The telemetry endpoint for the Amazon ECS agent."""

    service_connect_endpoint: Optional[str] = Field(default=UNSET, alias="serviceConnectEndpoint")
    """The endpoint for the Amazon ECS agent to poll for Service Connect configuration. For more information, see
    Service Connect in the Amazon Elastic Container Service Developer Guide."""


class DiscoverPollEndpointResponseDict(TypedDict):
    endpoint: NotRequired[str]
    telemetry_endpoint: NotRequired[str]
    service_connect_endpoint: NotRequired[str]
