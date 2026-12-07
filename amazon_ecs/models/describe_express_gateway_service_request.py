from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.include import IncludeOrStr


class DescribeExpressGatewayServiceRequest(SdkBaseModel):
    service_arn: str = Field(alias="serviceArn")
    """The Amazon Resource Name (ARN) of the Express service to describe. The ARN uniquely identifies the service within
    your Amazon Web Services account and region."""

    include: Optional[list[IncludeOrStr]] = UNSET
    """Specifies additional information to include in the response. Valid values are TAGS to include resource tags
    associated with the Express service."""


class DescribeExpressGatewayServiceRequestDict(TypedDict):
    service_arn: str
    include: NotRequired[list[IncludeOrStr]]
