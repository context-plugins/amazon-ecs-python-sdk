from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.http_desync_variant_pkkmuh import HttpDesyncVariantPkkmuhOrStr
from .gateway_alb_test_traffic_rules import GatewayAlbTestTrafficRules, GatewayAlbTestTrafficRulesDict
from .gateway_elb_access_log_configuration import GatewayElbAccessLogConfiguration, GatewayElbAccessLogConfigurationDict
from .update_gateway_network_configuration import (
    UpdateGatewayNetworkConfiguration,
    UpdateGatewayNetworkConfigurationDict,
)


class UpdateGatewayAlbConfiguration(SdkBaseModel):
    network_configuration: Optional[UpdateGatewayNetworkConfiguration] = Field(
        default=UNSET, alias="networkConfiguration"
    )
    max_alb_count: Optional[int] = Field(default=UNSET, alias="maxAlbCount")
    """The maximum number of Application Load Balancers that the gateway manages."""

    web_acl_arn: Optional[str] = Field(default=UNSET, alias="webACLArn")
    """The Amazon Resource Name (ARN) of the WAF web ACL to associate with the load balancers that the gateway
    manages."""

    access_logs: Optional[GatewayElbAccessLogConfiguration] = Field(default=UNSET, alias="accessLogs")
    http_desync: Optional[HttpDesyncVariantPkkmuhOrStr] = Field(default=UNSET, alias="httpDesync")
    """The desync mitigation mode for the load balancers that the gateway manages."""

    test_traffic_rules: Optional[GatewayAlbTestTrafficRules] = Field(default=UNSET, alias="testTrafficRules")


class UpdateGatewayAlbConfigurationDict(TypedDict):
    network_configuration: NotRequired[UpdateGatewayNetworkConfigurationDict]
    max_alb_count: NotRequired[int]
    web_acl_arn: NotRequired[str]
    access_logs: NotRequired[GatewayElbAccessLogConfigurationDict]
    http_desync: NotRequired[HttpDesyncVariantPkkmuhOrStr]
    test_traffic_rules: NotRequired[GatewayAlbTestTrafficRulesDict]
