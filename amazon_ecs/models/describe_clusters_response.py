from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cluster import Cluster, ClusterDict
from .failure_model import FailureModel, FailureModelDict


class DescribeClustersResponse(SdkBaseModel):
    clusters: Optional[list[Cluster]] = UNSET
    """The list of clusters."""

    failures: Optional[list[FailureModel]] = UNSET
    """Any failures associated with the call."""


class DescribeClustersResponseDict(TypedDict):
    clusters: NotRequired[list[ClusterDict]]
    failures: NotRequired[list[FailureModelDict]]
