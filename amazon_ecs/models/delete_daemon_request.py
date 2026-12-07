from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDaemonRequest(SdkBaseModel):
    daemon_arn: str = Field(alias="daemonArn")
    """The Amazon Resource Name (ARN) of the daemon to delete."""


class DeleteDaemonRequestDict(TypedDict):
    daemon_arn: str
