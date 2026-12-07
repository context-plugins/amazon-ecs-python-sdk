from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FSxWindowsFileServerAuthorizationConfig(SdkBaseModel):
    credentials_parameter: str = Field(alias="credentialsParameter")
    """The authorization credential option to use. The authorization credential options can be provided using either the
    Amazon Resource Name (ARN) of an Secrets Manager secret or SSM Parameter Store parameter. The ARN refers to the
    stored credentials."""

    domain: str
    """A fully qualified domain name hosted by an Directory Service Managed Microsoft AD (Active Directory) or
    self-hosted AD on Amazon EC2."""


class FSxWindowsFileServerAuthorizationConfigDict(TypedDict):
    credentials_parameter: str
    domain: str
