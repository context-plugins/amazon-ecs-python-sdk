from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GatewayOperationError(SdkBaseModel):
    operation: Optional[str] = UNSET
    """The IAM-style action identifier of the operation that failed, such as
    elasticloadbalancing:ModifyLoadBalancerAttributes."""

    code: Optional[str] = UNSET
    """The error code returned by the failed operation, passed through from the downstream service, such as
    AccessDenied."""

    message: Optional[str] = UNSET
    """The detailed error message."""


class GatewayOperationErrorDict(TypedDict):
    operation: NotRequired[str]
    code: NotRequired[str]
    message: NotRequired[str]
