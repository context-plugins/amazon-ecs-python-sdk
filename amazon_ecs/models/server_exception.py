from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServerException(SdkBaseModel):
    message: Optional[str] = UNSET
    """Message that describes the cause of the exception."""


class ServerExceptionDict(TypedDict):
    message: NotRequired[str]
