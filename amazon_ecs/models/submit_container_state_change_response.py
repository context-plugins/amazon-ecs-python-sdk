from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SubmitContainerStateChangeResponse(SdkBaseModel):
    acknowledgment: Optional[str] = UNSET
    """Acknowledgement of the state change."""


class SubmitContainerStateChangeResponseDict(TypedDict):
    acknowledgment: NotRequired[str]
