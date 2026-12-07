from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.include import IncludeOrStr


class DescribeServicesRequest(SdkBaseModel):
    cluster: Optional[str] = UNSET
    """The short name or full Amazon Resource Name (ARN)the cluster that hosts the service to describe. If you do not
    specify a cluster, the default cluster is assumed. This parameter is required if the service or services you are
    describing were launched in any cluster other than the default cluster."""

    services: list[str]
    """A list of services to describe. You may specify up to 10 services to describe in a single operation."""

    include: Optional[list[IncludeOrStr]] = UNSET
    """Determines whether you want to see the resource tags for the service. If TAGS is specified, the tags are included
    in the response. If this field is omitted, tags aren't included in the response."""


class DescribeServicesRequestDict(TypedDict):
    cluster: NotRequired[str]
    services: list[str]
    include: NotRequired[list[IncludeOrStr]]
