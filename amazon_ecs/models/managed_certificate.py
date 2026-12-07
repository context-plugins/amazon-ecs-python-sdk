from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_managed_certificate import StatusManagedCertificateOrStr


class ManagedCertificate(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the ACM certificate."""

    status: StatusManagedCertificateOrStr
    """The status of the ACM; certificate."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """Information about why the ACM certificate is in the current status."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The Unix timestamp for when the ACM certificate was last updated"""

    domain_name: str = Field(alias="domainName")
    """The fully qualified domain name (FQDN) that is secured with this ACM certificate."""


class ManagedCertificateDict(TypedDict):
    arn: NotRequired[str]
    status: StatusManagedCertificateOrStr
    status_reason: NotRequired[str]
    updated_at: RFC3339DateTime
    domain_name: str
