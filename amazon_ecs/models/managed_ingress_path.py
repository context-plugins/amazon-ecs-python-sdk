from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.access_type_amazon_ec2_container_service_express_gateway_service_api import (
    AccessTypeAmazonEc2ContainerServiceExpressGatewayServiceApiOrStr,
)
from .managed_certificate import ManagedCertificate, ManagedCertificateDict
from .managed_listener import ManagedListener, ManagedListenerDict
from .managed_listener_rule import ManagedListenerRule, ManagedListenerRuleDict
from .managed_load_balancer import ManagedLoadBalancer, ManagedLoadBalancerDict
from .managed_security_group import ManagedSecurityGroup, ManagedSecurityGroupDict
from .managed_target_group import ManagedTargetGroup, ManagedTargetGroupDict


class ManagedIngressPath(SdkBaseModel):
    access_type: AccessTypeAmazonEc2ContainerServiceExpressGatewayServiceApiOrStr = Field(alias="accessType")
    """The type of access to the endpoint for the Express service."""

    endpoint: str
    """The endpoint for access to the Express service."""

    load_balancer: Optional[ManagedLoadBalancer] = Field(default=UNSET, alias="loadBalancer")
    load_balancer_security_groups: Optional[list[ManagedSecurityGroup]] = Field(
        default=UNSET, alias="loadBalancerSecurityGroups"
    )
    """The security groups associated with the Application Load Balancer."""

    certificate: Optional[ManagedCertificate] = UNSET
    listener: Optional[ManagedListener] = UNSET
    rule: Optional[ManagedListenerRule] = UNSET
    target_groups: Optional[list[ManagedTargetGroup]] = Field(default=UNSET, alias="targetGroups")
    """The target groups associated with the Application Load Balancer."""


class ManagedIngressPathDict(TypedDict):
    access_type: AccessTypeAmazonEc2ContainerServiceExpressGatewayServiceApiOrStr
    endpoint: str
    load_balancer: NotRequired[ManagedLoadBalancerDict]
    load_balancer_security_groups: NotRequired[list[ManagedSecurityGroupDict]]
    certificate: NotRequired[ManagedCertificateDict]
    listener: NotRequired[ManagedListenerDict]
    rule: NotRequired[ManagedListenerRuleDict]
    target_groups: NotRequired[list[ManagedTargetGroupDict]]
