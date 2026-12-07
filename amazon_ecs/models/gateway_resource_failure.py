from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gateway_operation_error import GatewayOperationError, GatewayOperationErrorDict


class GatewayResourceFailure(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the resource that failed to update, such as a load balancer ARN."""

    errors: Optional[list[GatewayOperationError]] = UNSET
    """The errors that were encountered while operating on the resource."""


class GatewayResourceFailureDict(TypedDict):
    arn: NotRequired[str]
    errors: NotRequired[list[GatewayOperationErrorDict]]
