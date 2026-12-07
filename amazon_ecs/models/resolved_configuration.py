from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_revision_load_balancer import ServiceRevisionLoadBalancer, ServiceRevisionLoadBalancerDict
from .service_revision_vpc_lattice_configuration import (
    ServiceRevisionVpcLatticeConfiguration,
    ServiceRevisionVpcLatticeConfigurationDict,
)


class ResolvedConfiguration(SdkBaseModel):
    load_balancers: Optional[list[ServiceRevisionLoadBalancer]] = Field(default=UNSET, alias="loadBalancers")
    """The resolved load balancer configuration for the service revision. This includes information about which target
    groups serve traffic and which listener rules direct traffic to them."""

    vpc_lattice_configurations: Optional[list[ServiceRevisionVpcLatticeConfiguration]] = Field(
        default=UNSET, alias="vpcLatticeConfigurations"
    )
    """The resolved VPC Lattice configuration for the service revision. This includes information about which target
    groups serve traffic and which listener rules direct traffic to them."""


class ResolvedConfigurationDict(TypedDict):
    load_balancers: NotRequired[list[ServiceRevisionLoadBalancerDict]]
    vpc_lattice_configurations: NotRequired[list[ServiceRevisionVpcLatticeConfigurationDict]]
