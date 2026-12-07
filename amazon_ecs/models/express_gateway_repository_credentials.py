from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExpressGatewayRepositoryCredentials(SdkBaseModel):
    credentials_parameter: Optional[str] = Field(default=UNSET, alias="credentialsParameter")
    """The Amazon Resource Name (ARN) of the secret containing the private repository credentials."""


class ExpressGatewayRepositoryCredentialsDict(TypedDict):
    credentials_parameter: NotRequired[str]
