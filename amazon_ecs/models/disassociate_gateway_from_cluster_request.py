from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisassociateGatewayFromClusterRequest(SdkBaseModel):
    gateway: str
    """The name or Amazon Resource Name (ARN) of the gateway to disassociate."""

    cluster: str
    """The name or Amazon Resource Name (ARN) of the cluster to disassociate the gateway from."""


class DisassociateGatewayFromClusterRequestDict(TypedDict):
    gateway: str
    cluster: str
