from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service import Service, ServiceDict


class DeleteServiceResponse(SdkBaseModel):
    service: Optional[Service] = UNSET


class DeleteServiceResponseDict(TypedDict):
    service: NotRequired[ServiceDict]
