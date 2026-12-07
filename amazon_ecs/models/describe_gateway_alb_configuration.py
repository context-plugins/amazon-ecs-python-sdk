from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.http_desync_variant_pkkmuh import HttpDesyncVariantPkkmuhOrStr
from .enums.protocol import ProtocolOrStr
from .enums.scheme_describe_gateway_alb_configuration import SchemeDescribeGatewayAlbConfigurationOrStr
from .gateway_alb_test_traffic_rules import GatewayAlbTestTrafficRules, GatewayAlbTestTrafficRulesDict
from .gateway_elb_access_log_configuration import GatewayElbAccessLogConfiguration, GatewayElbAccessLogConfigurationDict
from .gateway_elb_network_configuration import GatewayElbNetworkConfiguration, GatewayElbNetworkConfigurationDict


class DescribeGatewayAlbConfiguration(SdkBaseModel):
    network_configuration: Optional[GatewayElbNetworkConfiguration] = Field(default=UNSET, alias="networkConfiguration")
    scheme: Optional[SchemeDescribeGatewayAlbConfigurationOrStr] = UNSET
    """Specifies whether the load balancers the gateway manages are internet-facing or internal."""

    access_logs: Optional[GatewayElbAccessLogConfiguration] = Field(default=UNSET, alias="accessLogs")
    web_acl_arn: Optional[str] = Field(default=UNSET, alias="webACLArn")
    """The Amazon Resource Name (ARN) of the WAF web ACL associated with the load balancers that the gateway manages."""

    port: Optional[int] = UNSET
    """The port that the load balancer listener uses is 443. The gateway supports only HTTPS at port 443."""

    protocol: Optional[ProtocolOrStr] = UNSET
    """The protocol for the load balancer listener is HTTPS. No other protocol is supported."""

    max_alb_count: Optional[int] = Field(default=UNSET, alias="maxAlbCount")
    """The maximum number of Application Load Balancers that the gateway manages."""

    current_alb_count: Optional[int] = Field(default=UNSET, alias="currentAlbCount")
    """The current number of Application Load Balancers that the gateway has allocated."""

    http_desync: Optional[HttpDesyncVariantPkkmuhOrStr] = Field(default=UNSET, alias="httpDesync")
    """The desync mitigation mode for the load balancers that the gateway manages."""

    test_traffic_rules: Optional[GatewayAlbTestTrafficRules] = Field(default=UNSET, alias="testTrafficRules")


class DescribeGatewayAlbConfigurationDict(TypedDict):
    network_configuration: NotRequired[GatewayElbNetworkConfigurationDict]
    scheme: NotRequired[SchemeDescribeGatewayAlbConfigurationOrStr]
    access_logs: NotRequired[GatewayElbAccessLogConfigurationDict]
    web_acl_arn: NotRequired[str]
    port: NotRequired[int]
    protocol: NotRequired[ProtocolOrStr]
    max_alb_count: NotRequired[int]
    current_alb_count: NotRequired[int]
    http_desync: NotRequired[HttpDesyncVariantPkkmuhOrStr]
    test_traffic_rules: NotRequired[GatewayAlbTestTrafficRulesDict]
