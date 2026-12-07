from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cluster import Cluster, ClusterDict


class PutClusterCapacityProvidersResponse(SdkBaseModel):
    cluster: Optional[Cluster] = UNSET


class PutClusterCapacityProvidersResponseDict(TypedDict):
    cluster: NotRequired[ClusterDict]
