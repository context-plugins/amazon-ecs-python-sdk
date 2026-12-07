from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failure_model import FailureModel, FailureModelDict
from .service_revision import ServiceRevision, ServiceRevisionDict


class DescribeServiceRevisionsResponse(SdkBaseModel):
    service_revisions: Optional[list[ServiceRevision]] = Field(default=UNSET, alias="serviceRevisions")
    """The list of service revisions described."""

    failures: Optional[list[FailureModel]] = UNSET
    """Any failures associated with the call."""


class DescribeServiceRevisionsResponseDict(TypedDict):
    service_revisions: NotRequired[list[ServiceRevisionDict]]
    failures: NotRequired[list[FailureModelDict]]
