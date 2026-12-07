from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GatewayConnectorHealthCheckMatcher(SdkBaseModel):
    http_code: Optional[str] = Field(default=UNSET, alias="httpCode")
    """The HTTP codes that indicate a successful response from a target."""

    grpc_code: Optional[str] = Field(default=UNSET, alias="grpcCode")
    """The gRPC codes that indicate a successful response from a target."""


class GatewayConnectorHealthCheckMatcherDict(TypedDict):
    http_code: NotRequired[str]
    grpc_code: NotRequired[str]
