from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeDaemonRequest(SdkBaseModel):
    daemon_arn: str = Field(alias="daemonArn")
    """The Amazon Resource Name (ARN) of the daemon to describe."""


class DescribeDaemonRequestDict(TypedDict):
    daemon_arn: str
