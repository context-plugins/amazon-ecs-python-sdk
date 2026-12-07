from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RepositoryCredentials(SdkBaseModel):
    credentials_parameter: str = Field(alias="credentialsParameter")
    """The Amazon Resource Name (ARN) of the secret containing the private repository credentials. When you use the
    Amazon ECS API, CLI, or Amazon Web Services SDK, if the secret exists in the same Region as the task that you're
    launching then you can use either the full ARN or the name of the secret. When you use the Amazon Web Services
    Management Console, you must specify the full ARN of the secret."""


class RepositoryCredentialsDict(TypedDict):
    credentials_parameter: str
