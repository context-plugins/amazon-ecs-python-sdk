from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceConnectTestTrafficHeaderMatchRules(SdkBaseModel):
    exact: str
    """The exact value that the HTTP header must match for the test traffic routing rule to apply. This provides precise
    control over which requests are routed to the new service revision during blue/green deployments."""


class ServiceConnectTestTrafficHeaderMatchRulesDict(TypedDict):
    exact: str
