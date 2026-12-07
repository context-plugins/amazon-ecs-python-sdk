from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EnvironmentFile(SdkBaseModel):
    value: str
    """The Amazon Resource Name (ARN) of the Amazon S3 object containing the environment variable file."""

    type_: Literal["s3"] = Field(default="s3", alias="type")
    """The file type to use. Environment files are objects in Amazon S3. The only supported value is s3."""


class EnvironmentFileDict(TypedDict):
    value: str
    type_: Literal["s3"]
