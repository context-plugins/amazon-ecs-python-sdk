from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BlockedException(SdkBaseModel):
    message: Optional[str] = UNSET
    """Message that describes the cause of the exception."""


class BlockedExceptionDict(TypedDict):
    message: NotRequired[str]
