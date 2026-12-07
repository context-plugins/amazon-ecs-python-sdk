from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeServiceRevisionsRequest(SdkBaseModel):
    service_revision_arns: list[str] = Field(alias="serviceRevisionArns")
    """The ARN of the service revision. You can specify a maximum of 20 ARNs. You can call ListServiceDeployments to get
    the ARNs."""


class DescribeServiceRevisionsRequestDict(TypedDict):
    service_revision_arns: list[str]
