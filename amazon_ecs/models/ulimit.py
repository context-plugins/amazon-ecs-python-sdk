from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.name_amazon_ec2_container_service_daemon_task_definition_api import (
    NameAmazonEc2ContainerServiceDaemonTaskDefinitionApiOrStr,
)


class Ulimit(SdkBaseModel):
    name: NameAmazonEc2ContainerServiceDaemonTaskDefinitionApiOrStr
    """The type of the ulimit."""

    soft_limit: int = Field(alias="softLimit")
    """The soft limit for the ulimit type. The value can be specified in bytes, seconds, or as a count, depending on the
    type of the ulimit."""

    hard_limit: int = Field(alias="hardLimit")
    """The hard limit for the ulimit type. The value can be specified in bytes, seconds, or as a count, depending on the
    type of the ulimit."""


class UlimitDict(TypedDict):
    name: NameAmazonEc2ContainerServiceDaemonTaskDefinitionApiOrStr
    soft_limit: int
    hard_limit: int
