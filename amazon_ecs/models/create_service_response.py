from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service import Service, ServiceDict


class CreateServiceResponse(SdkBaseModel):
    service: Optional[Service] = UNSET


class CreateServiceResponseDict(TypedDict):
    service: NotRequired[ServiceDict]
