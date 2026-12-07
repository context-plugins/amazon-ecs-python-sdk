from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute import Attribute, AttributeDict


class PutAttributesRequest(SdkBaseModel):
    cluster: Optional[str] = UNSET
    """The short name or full Amazon Resource Name (ARN) of the cluster that contains the resource to apply attributes.
    If you do not specify a cluster, the default cluster is assumed."""

    attributes: list[Attribute]
    """The attributes to apply to your resource. You can specify up to 10 custom attributes for each resource. You can
    specify up to 10 attributes in a single call."""


class PutAttributesRequestDict(TypedDict):
    cluster: NotRequired[str]
    attributes: list[AttributeDict]
