from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_connect_tls_certificate_authority import (
    ServiceConnectTlsCertificateAuthority,
    ServiceConnectTlsCertificateAuthorityDict,
)


class ServiceConnectTlsConfiguration(SdkBaseModel):
    issuer_certificate_authority: ServiceConnectTlsCertificateAuthority = Field(alias="issuerCertificateAuthority")
    kms_key: Optional[str] = Field(default=UNSET, alias="kmsKey")
    """The Amazon Web Services Key Management Service key."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role that's associated with the Service Connect TLS."""


class ServiceConnectTlsConfigurationDict(TypedDict):
    issuer_certificate_authority: ServiceConnectTlsCertificateAuthorityDict
    kms_key: NotRequired[str]
    role_arn: NotRequired[str]
