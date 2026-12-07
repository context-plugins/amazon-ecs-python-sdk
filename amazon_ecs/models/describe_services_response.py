from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failure_model import FailureModel, FailureModelDict
from .service import Service, ServiceDict


class DescribeServicesResponse(SdkBaseModel):
    services: Optional[list[Service]] = UNSET
    """The list of services described."""

    failures: Optional[list[FailureModel]] = UNSET
    """Any failures associated with the call."""


class DescribeServicesResponseDict(TypedDict):
    services: NotRequired[list[ServiceDict]]
    failures: NotRequired[list[FailureModelDict]]
