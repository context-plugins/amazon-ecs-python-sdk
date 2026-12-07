from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CreatedAt(SdkBaseModel):
    before: Optional[RFC3339DateTime] = UNSET
    """Include service deployments in the result that were created before this time. The format is yyyy-MM-dd
    HH:mm:ss.SSSSSS."""

    after: Optional[RFC3339DateTime] = UNSET
    """Include service deployments in the result that were created after this time. The format is yyyy-MM-dd
    HH:mm:ss.SSSSSS."""


class CreatedAtDict(TypedDict):
    before: NotRequired[RFC3339DateTime]
    after: NotRequired[RFC3339DateTime]
