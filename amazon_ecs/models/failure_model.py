from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FailureModel(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the failed resource."""

    reason: Optional[str] = UNSET
    """The reason for the failure."""

    detail: Optional[str] = UNSET
    """The details of the failure."""


class FailureModelDict(TypedDict):
    arn: NotRequired[str]
    reason: NotRequired[str]
    detail: NotRequired[str]
