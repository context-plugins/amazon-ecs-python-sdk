from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssociateGatewayWithClusterRequest(SdkBaseModel):
    gateway: str
    """The name or Amazon Resource Name (ARN) of the gateway to associate."""

    cluster: str
    """The name or Amazon Resource Name (ARN) of the cluster to associate the gateway with."""


class AssociateGatewayWithClusterRequestDict(TypedDict):
    gateway: str
    cluster: str
