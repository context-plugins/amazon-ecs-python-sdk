from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute import Attribute, AttributeDict


class DeleteAttributesRequest(SdkBaseModel):
    cluster: Optional[str] = UNSET
    """The short name or full Amazon Resource Name (ARN) of the cluster that contains the resource to delete attributes.
    If you do not specify a cluster, the default cluster is assumed."""

    attributes: list[Attribute]
    """The attributes to delete from your resource. You can specify up to 10 attributes for each request. For custom
    attributes, specify the attribute name and target ID, but don't specify the value. If you specify the target ID
    using the short form, you must also specify the target type."""


class DeleteAttributesRequestDict(TypedDict):
    cluster: NotRequired[str]
    attributes: list[AttributeDict]
