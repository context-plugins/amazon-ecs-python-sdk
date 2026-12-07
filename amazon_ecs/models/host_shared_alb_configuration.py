from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.http_desync import HttpDesyncOrStr
from .enums.protocol import ProtocolOrStr
from .enums.scheme import SchemeOrStr
from .gateway_alb_test_traffic_rules import GatewayAlbTestTrafficRules, GatewayAlbTestTrafficRulesDict
from .gateway_elb_access_log_configuration import GatewayElbAccessLogConfiguration, GatewayElbAccessLogConfigurationDict
from .gateway_elb_network_configuration import GatewayElbNetworkConfiguration, GatewayElbNetworkConfigurationDict


class HostSharedAlbConfiguration(SdkBaseModel):
    network_configuration: Optional[GatewayElbNetworkConfiguration] = Field(default=UNSET, alias="networkConfiguration")
    scheme: Optional[SchemeOrStr] = UNSET
    """Specifies whether the load balancers the gateway manages are internet-facing or internal. The default is
    internet-facing."""

    web_acl_arn: Optional[str] = Field(default=UNSET, alias="webACLArn")
    """The Amazon Resource Name (ARN) of the WAF web ACL to associate with the load balancers that the gateway
    manages."""

    access_logs: Optional[GatewayElbAccessLogConfiguration] = Field(default=UNSET, alias="accessLogs")
    port: Optional[int] = UNSET
    """The port that the load balancer listener uses is 443. The gateway supports only HTTPS at port 443."""

    protocol: Optional[ProtocolOrStr] = UNSET
    """The protocol for the load balancer listener is HTTPS. No other protocol is supported."""

    max_alb_count: Optional[int] = Field(default=UNSET, alias="maxAlbCount")
    """The maximum number of Application Load Balancers that the gateway manages. The default is 10."""

    http_desync: Optional[HttpDesyncOrStr] = Field(default=UNSET, alias="httpDesync")
    """The desync mitigation mode for the load balancers that the gateway manages, which determines how the load
    balancers handle requests that might pose a security risk. The default is defensive."""

    test_traffic_rules: Optional[GatewayAlbTestTrafficRules] = Field(default=UNSET, alias="testTrafficRules")


class HostSharedAlbConfigurationDict(TypedDict):
    network_configuration: NotRequired[GatewayElbNetworkConfigurationDict]
    scheme: NotRequired[SchemeOrStr]
    web_acl_arn: NotRequired[str]
    access_logs: NotRequired[GatewayElbAccessLogConfigurationDict]
    port: NotRequired[int]
    protocol: NotRequired[ProtocolOrStr]
    max_alb_count: NotRequired[int]
    http_desync: NotRequired[HttpDesyncOrStr]
    test_traffic_rules: NotRequired[GatewayAlbTestTrafficRulesDict]
