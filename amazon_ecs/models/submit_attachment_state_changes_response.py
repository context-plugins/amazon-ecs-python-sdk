from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SubmitAttachmentStateChangesResponse(SdkBaseModel):
    acknowledgment: Optional[str] = UNSET
    """Acknowledgement of the state change."""


class SubmitAttachmentStateChangesResponseDict(TypedDict):
    acknowledgment: NotRequired[str]
