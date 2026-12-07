from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteExpressGatewayServiceRequest(SdkBaseModel):
    service_arn: str = Field(alias="serviceArn")
    """The Amazon Resource Name (ARN) of the Express service to delete. The ARN uniquely identifies the service within
    your Amazon Web Services account and region."""


class DeleteExpressGatewayServiceRequestDict(TypedDict):
    service_arn: str
