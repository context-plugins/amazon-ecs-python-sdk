from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute import Attribute, AttributeDict


class PutAttributesResponse(SdkBaseModel):
    attributes: Optional[list[Attribute]] = UNSET
    """The attributes applied to your resource."""


class PutAttributesResponseDict(TypedDict):
    attributes: NotRequired[list[AttributeDict]]
