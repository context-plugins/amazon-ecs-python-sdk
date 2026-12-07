from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_managed_load_balancer import StatusManagedLoadBalancerOrStr


class ManagedLoadBalancer(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the load balancer."""

    status: StatusManagedLoadBalancerOrStr
    """The status of the load balancer."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """Information about why the load balancer is in the current status."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The Unix timestamp for when this load balancer was most recently updated."""

    scheme: str
    """The scheme of the load balancer. By default, the scheme of the load balancer is internet-facing."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="subnetIds")
    """The IDs of the subnets associated with the load balancer."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="securityGroupIds")
    """The IDs of the security groups associated with the load balancer."""


class ManagedLoadBalancerDict(TypedDict):
    arn: NotRequired[str]
    status: StatusManagedLoadBalancerOrStr
    status_reason: NotRequired[str]
    updated_at: RFC3339DateTime
    scheme: str
    subnet_ids: NotRequired[list[str]]
    security_group_ids: NotRequired[list[str]]
