from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_connect_test_traffic_rules import ServiceConnectTestTrafficRules, ServiceConnectTestTrafficRulesDict


class ServiceConnectClientAlias(SdkBaseModel):
    port: int
    """The listening port number for the Service Connect proxy. This port is available inside of all of the tasks within
    the same namespace. To avoid changing your applications in client Amazon ECS services, set this to the same port
    that the client application uses by default. For more information, see Service Connect in the Amazon Elastic
    Container Service Developer Guide."""

    dns_name: Optional[str] = Field(default=UNSET, alias="dnsName")
    """The dnsName is the name that you use in the applications of client tasks to connect to this service. The name
    must be a valid DNS name but doesn't need to be fully-qualified. The name can include up to 127 characters. The name
    can include lowercase letters, numbers, underscores (_), hyphens (-), and periods (.). The name can't start with a
    hyphen. If this parameter isn't specified, the default value of discoveryName.namespace is used. If the
    discoveryName isn't specified, the port mapping name from the task definition is used in portName.namespace. To
    avoid changing your applications in client"""

    test_traffic_rules: Optional[ServiceConnectTestTrafficRules] = Field(default=UNSET, alias="testTrafficRules")


class ServiceConnectClientAliasDict(TypedDict):
    port: int
    dns_name: NotRequired[str]
    test_traffic_rules: NotRequired[ServiceConnectTestTrafficRulesDict]
