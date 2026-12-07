from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteClusterRequest(SdkBaseModel):
    cluster: str
    """The short name or full Amazon Resource Name (ARN) of the cluster to delete."""


class DeleteClusterRequestDict(TypedDict):
    cluster: str
