from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeploymentEphemeralStorage(SdkBaseModel):
    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """Specify an Key Management Service key ID to encrypt the ephemeral storage for deployment."""


class DeploymentEphemeralStorageDict(TypedDict):
    kms_key_id: NotRequired[str]
