from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .daemon_detail import DaemonDetail, DaemonDetailDict


class DescribeDaemonResponse(SdkBaseModel):
    daemon: Optional[DaemonDetail] = UNSET


class DescribeDaemonResponseDict(TypedDict):
    daemon: NotRequired[DaemonDetailDict]
