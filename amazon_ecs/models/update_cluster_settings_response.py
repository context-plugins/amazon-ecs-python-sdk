from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cluster import Cluster, ClusterDict


class UpdateClusterSettingsResponse(SdkBaseModel):
    cluster: Optional[Cluster] = UNSET


class UpdateClusterSettingsResponseDict(TypedDict):
    cluster: NotRequired[ClusterDict]
