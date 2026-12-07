from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceConnectTlsCertificateAuthority(SdkBaseModel):
    aws_pca_authority_arn: Optional[str] = Field(default=UNSET, alias="awsPcaAuthorityArn")
    """The ARN of the Amazon Web Services Private Certificate Authority certificate."""


class ServiceConnectTlsCertificateAuthorityDict(TypedDict):
    aws_pca_authority_arn: NotRequired[str]
