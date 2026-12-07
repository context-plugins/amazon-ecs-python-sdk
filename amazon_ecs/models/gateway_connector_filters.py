from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.access_type import AccessTypeOrStr


class GatewayConnectorFilters(SdkBaseModel):
    access_types: Optional[list[AccessTypeOrStr]] = Field(default=UNSET, alias="accessTypes")
    """The access types of the gateway ingress paths that the connector applies to. The access type can be one of the
    following values: PUBLIC - The ingress path is publicly accessible. PRIVATE - The ingress path is only accessible
    privately."""


class GatewayConnectorFiltersDict(TypedDict):
    access_types: NotRequired[list[AccessTypeOrStr]]
