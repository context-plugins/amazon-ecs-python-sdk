from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GatewayElbAccessLogS3Destination(SdkBaseModel):
    bucket: str
    """The name of the Amazon S3 bucket where access logs are delivered."""

    prefix: Optional[str] = UNSET
    """The object key prefix for the access logs in the Amazon S3 bucket."""


class GatewayElbAccessLogS3DestinationDict(TypedDict):
    bucket: str
    prefix: NotRequired[str]
