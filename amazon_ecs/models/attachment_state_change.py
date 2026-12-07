from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AttachmentStateChange(SdkBaseModel):
    attachment_arn: str = Field(alias="attachmentArn")
    """The Amazon Resource Name (ARN) of the attachment."""

    status: str
    """The status of the attachment."""


class AttachmentStateChangeDict(TypedDict):
    attachment_arn: str
    status: str
