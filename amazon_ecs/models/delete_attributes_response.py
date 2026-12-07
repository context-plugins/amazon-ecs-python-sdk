from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute import Attribute, AttributeDict


class DeleteAttributesResponse(SdkBaseModel):
    attributes: Optional[list[Attribute]] = UNSET
    """A list of attribute objects that were successfully deleted from your resource."""


class DeleteAttributesResponseDict(TypedDict):
    attributes: NotRequired[list[AttributeDict]]
