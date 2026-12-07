from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attachment_state_change import AttachmentStateChange, AttachmentStateChangeDict


class SubmitAttachmentStateChangesRequest(SdkBaseModel):
    cluster: Optional[str] = UNSET
    """The short name or full ARN of the cluster that hosts the container instance the attachment belongs to."""

    attachments: list[AttachmentStateChange]
    """Any attachments associated with the state change request."""


class SubmitAttachmentStateChangesRequestDict(TypedDict):
    cluster: NotRequired[str]
    attachments: list[AttachmentStateChangeDict]
