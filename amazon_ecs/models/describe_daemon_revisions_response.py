from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .daemon_revision import DaemonRevision, DaemonRevisionDict
from .failure_model import FailureModel, FailureModelDict


class DescribeDaemonRevisionsResponse(SdkBaseModel):
    daemon_revisions: Optional[list[DaemonRevision]] = Field(default=UNSET, alias="daemonRevisions")
    """The list of daemon revisions."""

    failures: Optional[list[FailureModel]] = UNSET
    """Any failures associated with the call."""


class DescribeDaemonRevisionsResponseDict(TypedDict):
    daemon_revisions: NotRequired[list[DaemonRevisionDict]]
    failures: NotRequired[list[FailureModelDict]]
