from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EphemeralStorage(SdkBaseModel):
    size_in_gi_b: int = Field(alias="sizeInGiB")
    """The total amount, in GiB, of ephemeral storage to set for the task. The minimum supported value is 21 GiB and the
    maximum supported value is 200 GiB."""


class EphemeralStorageDict(TypedDict):
    size_in_gi_b: int
