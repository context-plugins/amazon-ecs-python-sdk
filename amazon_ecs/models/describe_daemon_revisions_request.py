from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeDaemonRevisionsRequest(SdkBaseModel):
    daemon_revision_arns: list[str] = Field(alias="daemonRevisionArns")
    """The ARN of the daemon revisions to describe. You can specify up to 20 ARNs."""


class DescribeDaemonRevisionsRequestDict(TypedDict):
    daemon_revision_arns: list[str]
