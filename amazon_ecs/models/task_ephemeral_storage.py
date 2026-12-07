from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TaskEphemeralStorage(SdkBaseModel):
    size_in_gi_b: Optional[int] = Field(default=UNSET, alias="sizeInGiB")
    """The total amount, in GiB, of the ephemeral storage to set for the task. The minimum supported value is 20 GiB and
    the maximum supported value is 200 GiB."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """Specify an Key Management Service key ID to encrypt the ephemeral storage for the task."""


class TaskEphemeralStorageDict(TypedDict):
    size_in_gi_b: NotRequired[int]
    kms_key_id: NotRequired[str]
